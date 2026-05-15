# Manual de Usuario - Sistema POS Erandeni

## 1. Objetivo de la Aplicación
Proporcionar una herramienta eficiente para el registro de ventas, control de pedidos y gestión de inventario del menú para el restaurante del Club Campestre Erandeni.

## 2. Requerimientos
*   Python 3.8 o superior.
*   Conexión a Internet (para sincronización con Firebase).
*   Librería: `firebase-admin`.

## 3. Instalación Portátil

### En Windows (Terminal de VS Code / PowerShell):
Es común que el comando `pip` no sea reconocido directamente. Use cualquiera de estos comandos en la terminal:
```powershell
python -m pip install firebase-admin
```
o
```powershell
py -m pip install firebase-admin
```

### En Linux / macOS:
```bash
pip install firebase-admin
```

**Nota:** Si no tiene Python instalado, se recomienda descargarlo desde la **Microsoft Store** (buscando "Python") para que se configure automáticamente.

## 4. Funciones del Sistema

### 1. Gestionar Menú
Permite dar de alta nuevos productos, modificar precios o descripciones, y eliminar productos obsoletos. Los cambios se reflejan en tiempo real para todos los usuarios.

### 2. Tomar Pedido
Al seleccionar esta opción:
1.  Ingrese el número de mesa.
2.  Seleccione los productos ingresando los primeros caracteres de su ID (ej. los primeros 5 dígitos).
3.  Indique la cantidad.
4.  Escriba 'f' para finalizar el pedido de la mesa.

### 3. Ver Pedidos Activos
Muestra las mesas que tienen una cuenta abierta. Al seleccionar una mesa, se muestra el detalle de lo consumido y se permite marcar el pedido como "Pagado", lo que moverá el registro al historial de ventas.

### 4. Historial de Ventas
Permite consultar el total acumulado del día y los detalles de cada mesa cobrada.

### 5. Exportar Reportes
Genera archivos en formato `.csv`. Estos archivos son **totalmente compatibles con Excel**; simplemente abra el archivo directamente en Excel para ver las tablas de ventas o productos. El sistema usa codificación UTF-8 para asegurar que los acentos se vean correctamente.

## 5. Ejemplos de Uso
*   **Para cobrar a la Mesa 5:** Ir a "Ver Pedidos Activos", buscar la Mesa 5, revisar el total y confirmar el pago.
*   **Para cambiar el precio de los Chilaquiles:** Ir a "Gestionar Menú" -> "Modificar Producto", buscar Chilaquiles e ingresar el nuevo precio.

## 6. Ejemplos de Uso
Resumen: La implementación de un sistema de pedidos optimizado centraliza la administración de activos y flujos de caja en el restaurante Erandeni. Esta eficiencia operativa facilita una gestión integral de productos y finanzas, permitiendo la gobernanza de datos sin requerir presencia física en el sitio.