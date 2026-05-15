# main.py
import os
from database import db, get_all, add_document, update_document, delete_document, get_document, seed_menu
from menu_data import MENU_DATA
from reports import export_to_csv
from datetime import datetime

# ANSI Color Codes (Portable alternative to Colorama)
class Colors:
    CYAN = '\033[96m'
    YELLOW = '\033[93m'
    GREEN = '\033[92m'
    RED = '\033[91m'
    MAGENTA = '\033[95m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_header(title):
    print(f"{Colors.CYAN}{Colors.BOLD}\n--- {title} ---{Colors.RESET}")
    print(f"{Colors.CYAN}" + "-" * (len(title) + 8) + f"{Colors.RESET}")

def menu_principal():
    print(f"{Colors.CYAN}{Colors.BOLD}")
    print("    =========================================")
    print("    |     CLUB CAMPESTRE ERANDENI - POS     |")
    print("    =========================================")
    print(f"{Colors.RESET}")
    print(f"{Colors.YELLOW}1.  Gestionar Menú (Productos)")
    print(f"2.  Tomar Pedido")
    print(f"3.  Ver Pedidos Activos")
    print(f"4.  Historial de Ventas")
    print(f"5.  Exportar Reportes")
    print(f"6.  Salir{Colors.RESET}")
    print(f"{Colors.CYAN}========================================={Colors.RESET}")

# --- PRODUCT MANAGEMENT (CRUD) ---

def gestionar_menu():
    while True:
        clear_screen()
        show_header("GESTIÓN DE MENÚ")
        print("1. Ver Catálogo")
        print("2. Agregar Producto")
        print("3. Modificar Producto")
        print("4. Eliminar Producto")
        print("5. Volver")
        
        opc = input("\nOpción:> ")
        
        if opc == '1':
            listar_productos()
            input("\nPresione Enter para continuar...")
        elif opc == '2':
            agregar_producto()
        elif opc == '3':
            modificar_producto()
        elif opc == '4':
            eliminar_producto()
        elif opc == '5':
            break

def listar_productos():
    productos = get_all('products')
    if not productos:
        print(f"{Colors.RED}No hay productos en el menú.{Colors.RESET}")
        return
    
    # Sort by category
    productos.sort(key=lambda x: x.get('category', ''))
    
    current_cat = ""
    for p in productos:
        if p.get('category') != current_cat:
            current_cat = p.get('category')
            print(f"{Colors.MAGENTA}\n[{current_cat}]{Colors.RESET}")
        
        print(f"ID: {p['id'][:5]} | {p['name']:<30} | ${p['price']:>6.2f}")

def agregar_producto():
    show_header("AGREGAR PRODUCTO")
    nombre = input("Nombre: ")
    categoria = input("Categoría: ")
    try:
        precio = float(input("Precio: "))
        detalles = input("Detalles/Acompañamientos: ")
        
        nuevo_p = {
            "name": nombre,
            "category": categoria,
            "price": precio,
            "details": detalles
        }
        add_document('products', nuevo_p)
        print(f"{Colors.GREEN}Producto agregado con éxito.{Colors.RESET}")
    except ValueError:
        print(f"{Colors.RED}Error: El precio debe ser un número.{Colors.RESET}")
    input("\nPresione Enter para continuar...")

def modificar_producto():
    listar_productos()
    id_p = input("\nIngrese los primeros 5 caracteres del ID del producto a modificar: ")
    productos = get_all('products')
    target = next((p for p in productos if p['id'].startswith(id_p)), None)
    
    if target:
        print(f"Modificando: {target['name']} (${target['price']})")
        nombre = input(f"Nuevo nombre [{target['name']}]: ") or target['name']
        categoria = input(f"Nueva categoría [{target['category']}]: ") or target['category']
        precio_str = input(f"Nuevo precio [{target['price']}]: ")
        precio = float(precio_str) if precio_str else target['price']
        detalles = input(f"Nuevos detalles [{target['details']}]: ") or target['details']
        
        update_data = {
            "name": nombre,
            "category": categoria,
            "price": precio,
            "details": detalles
        }
        update_document('products', target['id'], update_data)
        print(f"{Colors.GREEN}Producto actualizado.{Colors.RESET}")
    else:
        print(f"{Colors.RED}Producto no encontrado.{Colors.RESET}")
    input("\nPresione Enter para continuar...")

def eliminar_producto():
    listar_productos()
    id_p = input("\nIngrese los primeros 5 caracteres del ID a eliminar: ")
    productos = get_all('products')
    target = next((p for p in productos if p['id'].startswith(id_p)), None)
    
    if target:
        confirm = input(f"¿Seguro que desea eliminar {target['name']}? (s/n): ")
        if confirm.lower() == 's':
            delete_document('products', target['id'])
            print(f"{Colors.GREEN}Producto eliminado.{Colors.RESET}")
    else:
        print(f"{Colors.RED}Producto no encontrado.{Colors.RESET}")
    input("\nPresione Enter para continuar...")

# --- ORDER MANAGEMENT ---

def tomar_pedido():
    clear_screen()
    show_header("NUEVO PEDIDO")
    try:
        mesa = int(input("Número de Mesa: "))
    except ValueError:
        print(f"{Colors.RED}Mesa inválida.{Colors.RESET}")
        input()
        return

    pedido_items = []
    productos = get_all('products')
    productos.sort(key=lambda x: x.get('category', ''))

    while True:
        clear_screen()
        show_header(f"MESA {mesa} - AGREGANDO ITEMS")
        listar_productos()
        
        id_p = input("\nID del producto (o 'f' para finalizar): ")
        if id_p.lower() == 'f':
            break
            
        target = next((p for p in productos if p['id'].startswith(id_p)), None)
        if target:
            try:
                cant = int(input(f"Cantidad de {target['name']}: "))
                if cant > 0:
                    pedido_items.append({
                        "id": target['id'],
                        "name": target['name'],
                        "price": target['price'],
                        "quantity": cant,
                        "subtotal": target['price'] * cant
                    })
                    print(f"{Colors.GREEN}Agregado: {cant} x {target['name']}{Colors.RESET}")
            except ValueError:
                print(f"{Colors.RED}Cantidad inválida.{Colors.RESET}")
        else:
            print(f"{Colors.RED}Producto no encontrado.{Colors.RESET}")
        input("Presione Enter...")

    if pedido_items:
        total = sum(item['subtotal'] for item in pedido_items)
        nuevo_pedido = {
            "table": mesa,
            "items": str([f"{i['quantity']}x {i['name']}" for i in pedido_items]), # Simplified for CSV export
            "total": total,
            "status": "Pendiente",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        # We save raw items for app logic, but for CSV we'll need a flat structure
        # Let's save both or just simplify the dict for Firestore
        full_data = {
            "table": mesa,
            "items": pedido_items, 
            "total": total,
            "status": "Pendiente",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        add_document('orders', full_data)
        print(f"{Colors.GREEN}\nPedido registrado. Total: ${total:.2f}{Colors.RESET}")
    else:
        print(f"{Colors.YELLOW}Pedido vacío, no se registró.{Colors.RESET}")
    input("\nPresione Enter para continuar...")

def ver_pedidos_activos():
    while True:
        clear_screen()
        show_header("PEDIDOS ACTIVOS")
        pedidos = get_all('orders')
        activos = [p for p in pedidos if p['status'] == 'Pendiente']
        
        if not activos:
            print(f"{Colors.YELLOW}No hay pedidos pendientes.{Colors.RESET}")
            input("\nPresione Enter...")
            break
            
        for p in activos:
            print(f"Mesa {p['table']} | ID: {p['id'][:5]} | Total: ${p['total']:.2f} | Hora: {p['timestamp']}")
            
        id_o = input("\nIngrese ID para Pagar/Cerrar (o 's' para salir): ")
        if id_o.lower() == 's':
            break
            
        target = next((p for p in activos if p['id'].startswith(id_o)), None)
        if target:
            show_header(f"DETALLE MESA {target['table']}")
            for item in target['items']:
                print(f"- {item['quantity']} x {item['name']} (${item['subtotal']:.2f})")
            print(f"{Colors.CYAN}TOTAL A PAGAR: ${target['total']:.2f}{Colors.RESET}")
            
            confirm = input("\n¿Confirmar pago y cerrar pedido? (s/n): ")
            if confirm.lower() == 's':
                update_document('orders', target['id'], {"status": "Pagado"})
                # Record as a sale
                venta = {
                    "order_id": target['id'],
                    "table": target['table'],
                    "total": target['total'],
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "items": ", ".join([f"{i['quantity']}x {i['name']}" for i in target['items']])
                }
                add_document('sales', venta)
                print(f"{Colors.GREEN}Pedido cerrado y venta registrada.{Colors.RESET}")
                input("\nPresione Enter...")
        else:
            print(f"{Colors.RED}Pedido no encontrado.{Colors.RESET}")
            input("\nPresione Enter...")

def historial_ventas():
    clear_screen()
    show_header("HISTORIAL DE VENTAS")
    ventas = get_all('sales')
    if not ventas:
        print(f"{Colors.YELLOW}No hay ventas registradas.{Colors.RESET}")
    else:
        total_acumulado = 0
        for v in ventas:
            print(f"Fecha: {v['timestamp']} | Mesa: {v['table']} | Total: ${v['total']:.2f}")
            total_acumulado += v['total']
        print(f"{Colors.GREEN}\nTOTAL ACUMULADO: ${total_acumulado:.2f}{Colors.RESET}")
    input("\nPresione Enter para continuar...")

# --- REPORTS ---

def exportar_reportes():
    clear_screen()
    show_header("EXPORTAR REPORTES")
    print("1. Menú de Productos (Compatible con Excel)")
    print("2. Historial de Ventas (Compatible con Excel)")
    print("3. Volver")
    
    opc = input("\nOpción:> ")
    
    if opc == '1':
        data = get_all('products')
        if data:
            # Clean data for CSV (remove IDs or keep them)
            export_to_csv(data, "Menu_Erandeni.csv", ["category", "name", "price", "details"])
    elif opc == '2':
        data = get_all('sales')
        if data:
            export_to_csv(data, "Ventas_Erandeni.csv", ["timestamp", "table", "items", "total"])
    
    input("\nPresione Enter para continuar...")

# --- MAIN LOOP ---

def main():
    # Initial setup
    try:
        seed_menu(MENU_DATA)
    except Exception as e:
        print(f"{Colors.RED}Error al conectar con Firebase: {e}{Colors.RESET}")
        print("Asegúrate de tener conexión a internet y las credenciales correctas.")
        input("Presione Enter para intentar entrar al menú...")
    
    while True:
        clear_screen()
        menu_principal()
        try:
            opc = input("Opción:> ")
            if opc == '1':
                gestionar_menu()
            elif opc == '2':
                tomar_pedido()
            elif opc == '3':
                ver_pedidos_activos()
            elif opc == '4':
                historial_ventas()
            elif opc == '5':
                exportar_reportes()
            elif opc == '6':
                print(f"{Colors.CYAN}\nGracias por usar el sistema de Club Campestre Erandeni.{Colors.RESET}")
                break
            else:
                print(f"{Colors.RED}Opción inválida.{Colors.RESET}")
                input()
        except Exception as e:
            print(f"{Colors.RED}\nOcurrió un error: {e}{Colors.RESET}")
            input("Presione Enter para continuar...")

if __name__ == "__main__":
    main()
