# Análisis del Negocio y Proceso - Club Campestre Erandeni

## 1. Investigación del Negocio
*   **Nombre del Negocio:** Club Campestre Erandeni
*   **Giro Comercial:** Restaurante y Servicios de Club Social/Deportivo.
*   **Productos/Servicios:** Desayunos, tortas, burritos, bebidas preparadas, coctelería y servicio de restaurante familiar.

## 2. Descripción del Problema
Actualmente, el registro de pedidos se realiza de forma manual en comandas de papel. Esto conlleva los siguientes problemas:
*   **Errores en el cobro:** Pérdida de tickets o errores en la suma manual de los totales.
*   **Dificultad en el reporte:** Generar un reporte de ventas diarias requiere sumar manualmente todas las comandas al final del día.
*   **Falta de control de inventario:** No hay un registro digital inmediato de qué productos se consumen más.
*   **Localización de datos:** Los datos solo existen físicamente en el local, lo que impide una supervisión remota.

## 3. Proceso Actual
1.  El mesero toma el pedido en una comanda de papel.
2.  La comanda se entrega a cocina/barra.
3.  Al finalizar el consumo, el cajero suma los precios de la comanda (a veces consultando el menú físico).
4.  Se recibe el pago y se archiva el ticket.

## 4. Algoritmo de la Solución (Pseudocódigo)
```
Inicio
  Conectar a Base de Datos (Firebase)
  Cargar Menú de Productos
  Mientras la aplicación esté abierta:
    Mostrar Menú Principal
    Si Opción = 1: CRUD de Productos (Gestionar catálogo)
    Si Opción = 2: Tomar Pedido (Seleccionar mesa e items)
    Si Opción = 3: Gestionar Pedidos Activos (Marcar como pagado)
    Si Opción = 4: Ver Historial de Ventas
    Si Opción = 5: Exportar Reportes (Excel/CSV)
    Si Opción = 6: Salir
Fin
```

## 5. Propuesta de Solución
Desarrollar una aplicación en Python con integración a **Firebase Firestore**. Los pedidos se registran digitalmente, el sistema calcula los totales automáticamente y las ventas se sincronizan en la nube, permitiendo la generación de reportes instantáneos.

## 6. Beneficios de la Automatización
*   **Precisión:** Eliminación de errores de cálculo humano.
*   **Centralización:** Datos seguros en la nube accesibles desde cualquier terminal autorizada.
*   **Agilidad:** Generación de reportes de ventas en segundos.
*   **Escalabilidad:** Facilidad para agregar nuevos productos o modificar precios en tiempo real.
