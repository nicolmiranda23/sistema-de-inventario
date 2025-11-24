#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema Integral de Gestión de Inventario y Ventas para Tienda de Electrónica
Idioma: Español (mensajes, variables y comentarios en español)
Requisitos: Python 3.8+
"""

from datetime import datetime
from collections import defaultdict
import traceback

# -------------------------
# Almacenamiento de datos (en memoria)
# -------------------------
# productos: dict indexado por id_producto (int) -> info_producto (dict)
# info_producto: {
#   'nombre': str,
#   'marca': str,
#   'categoria': str,
#   'precio_unitario': float,
#   'stock': int,
#   'garantia_meses': int
# }
productos = {}
siguiente_id_producto = 1

# ventas: lista de registros de venta
# registro_venta: {
#   'id_venta': int,
#   'cliente': str,
#   'tipo_cliente': str,
#   'id_producto': int,
#   'nombre_producto': str,
#   'cantidad': int,
#   'precio_unitario': float,
#   'total_bruto': float,
#   'porc_descuento': float,
#   'monto_descuento': float,
#   'total_neto': float,
#   'fecha': datetime
# }
ventas = []
siguiente_id_venta = 1

# -------------------------
# Validadores de entrada
# -------------------------
def entrada_no_vacia(prompt):
    while True:
        valor = input(prompt).strip()
        if valor:
            return valor
        print("La entrada no puede estar vacía. Intenta de nuevo.")

def entrada_entero_positivo(prompt, permitir_cero=False):
    while True:
        val = input(prompt).strip()
        try:
            n = int(val)
            if n > 0 or (permitir_cero and n == 0):
                return n
            if permitir_cero:
                print("Introduce un entero no negativo.")
            else:
                print("Introduce un entero positivo.")
        except ValueError:
            print("Entrada inválida. Debe ser un número entero.")

def entrada_flotante_positiva(prompt, permitir_cero=False):
    while True:
        val = input(prompt).strip()
        try:
            f = float(val)
            if f > 0 or (permitir_cero and f == 0):
                return f
            if permitir_cero:
                print("Introduce un número no negativo.")
            else:
                print("Introduce un número positivo.")
        except ValueError:
            print("Entrada inválida. Debe ser un número (p. ej. 123.45).")

def entrada_fecha(prompt):
    while True:
        txt = input(f"{prompt} [AAAA-MM-DD] (Enter para hoy): ").strip()
        if not txt:
            return datetime.now()
        try:
            return datetime.strptime(txt, "%Y-%m-%d")
        except ValueError:
            print("Formato de fecha inválido. Use AAAA-MM-DD.")

# -------------------------
# Datos precargados (al menos 5 productos)
# -------------------------
def inicializar_productos():
    global siguiente_id_producto
    inicial = [
        {"nombre":"Smartphone X100","marca":"ElectroCorp","categoria":"Teléfonos","precio_unitario":1299.99,"stock":15,"garantia_meses":24},
        {"nombre":"UltraTV 55","marca":"VisionTek","categoria":"Televisores","precio_unitario":899.50,"stock":8,"garantia_meses":36},
        {"nombre":"Laptop Pro 14","marca":"ComputeAll","categoria":"Computadoras","precio_unitario":1499.00,"stock":6,"garantia_meses":12},
        {"nombre":"Auriculares Wireless V2","marca":"SoundMax","categoria":"Audio","precio_unitario":199.99,"stock":25,"garantia_meses":12},
        {"nombre":"Parlante Bluetooth Mini","marca":"SoundMax","categoria":"Audio","precio_unitario":49.99,"stock":40,"garantia_meses":6},
    ]
    for item in inicial:
        pid = siguiente_id_producto
        productos[pid] = {
            "nombre": item["nombre"],
            "marca": item["marca"],
            "categoria": item["categoria"],
            "precio_unitario": item["precio_unitario"],
            "stock": item["stock"],
            "garantia_meses": item["garantia_meses"],
        }
        siguiente_id_producto += 1

# -------------------------
# Gestión de productos (CRUD)
# -------------------------
def listar_productos(mostrar_sin_stock=True):
    if not productos:
        print("No hay productos en el inventario.")
        return
    print("\nProductos actuales:")
    print(f"{'ID':<4} {'Nombre':<30} {'Marca':<15} {'Categoría':<12} {'Precio':>10} {'Stock':>6} {'Garantía(m)':>12}")
    for pid, p in productos.items():
        if not mostrar_sin_stock and p["stock"] == 0:
            continue
        print(f"{pid:<4} {p['nombre'][:30]:<30} {p['marca'][:15]:<15} {p['categoria'][:12]:<12} "
              f"{p['precio_unitario']:>10.2f} {p['stock']:>6} {p['garantia_meses']:>12}")
    print("")

def agregar_producto():
    global siguiente_id_producto
    print("\nAgregar nuevo producto")
    try:
        nombre = entrada_no_vacia("Nombre del producto: ")
        marca = entrada_no_vacia("Marca: ")
        categoria = entrada_no_vacia("Categoría: ")
        precio = entrada_flotante_positiva("Precio unitario: ")
        stock = entrada_entero_positivo("Cantidad en stock: ", permitir_cero=True)
        garantia = entrada_entero_positivo("Garantía (meses): ", permitir_cero=True)

        # Evitar duplicados exactos (mismo nombre + marca + categoría)
        for p in productos.values():
            if p["nombre"].lower() == nombre.lower() and p["marca"].lower() == marca.lower() and p["categoria"].lower() == categoria.lower():
                print("Ya existe un producto similar (mismo nombre, marca y categoría). Operación cancelada.")
                return

        productos[siguiente_id_producto] = {
            "nombre": nombre,
            "marca": marca,
            "categoria": categoria,
            "precio_unitario": precio,
            "stock": stock,
            "garantia_meses": garantia,
        }
        print(f"Producto agregado con ID {siguiente_id_producto}.")
        siguiente_id_producto += 1
    except Exception as e:
        print("Error al agregar producto:", e)
        traceback.print_exc()

def actualizar_producto():
    print("\nActualizar producto")
    try:
        pid = entrada_entero_positivo("Ingrese el ID del producto a actualizar: ")
        if pid not in productos:
            print("ID de producto no encontrado.")
            return
        p = productos[pid]
        print(f"Actualizando producto {pid} - {p['nombre']}. Presiona Enter para mantener el valor actual.")
        nombre = input(f"Nombre [{p['nombre']}]: ").strip()
        marca = input(f"Marca [{p['marca']}]: ").strip()
        categoria = input(f"Categoría [{p['categoria']}]: ").strip()
        precio = input(f"Precio unitario [{p['precio_unitario']}]: ").strip()
        stock = input(f"Stock [{p['stock']}]: ").strip()
        garantia = input(f"Garantía meses [{p['garantia_meses']}]: ").strip()

        if nombre:
            p['nombre'] = nombre
        if marca:
            p['marca'] = marca
        if categoria:
            p['categoria'] = categoria
        if precio:
            p['precio_unitario'] = float(precio)
        if stock:
            p['stock'] = int(stock)
        if garantia:
            p['garantia_meses'] = int(garantia)

        print(f"Producto {pid} actualizado.")
    except ValueError:
        print("Entrada numérica inválida. Actualización abortada.")
    except Exception as e:
        print("Error al actualizar producto:", e)
        traceback.print_exc()

def eliminar_producto():
    print("\nEliminar producto")
    try:
        pid = entrada_entero_positivo("Ingrese el ID del producto a eliminar: ")
        if pid not in productos:
            print("ID de producto no encontrado.")
            return
        confirmar = input(f"¿Seguro que deseas eliminar el producto {pid} '{productos[pid]['nombre']}'? (s/N): ").strip().lower()
        if confirmar == 's':
            del productos[pid]
            print("Producto eliminado.")
        else:
            print("Eliminación cancelada.")
    except Exception as e:
        print("Error al eliminar producto:", e)
        traceback.print_exc()

# -------------------------
# Registro y consulta de ventas
# -------------------------
def registrar_venta():
    global siguiente_id_venta
    print("\nRegistrar una venta")
    try:
        cliente = entrada_no_vacia("Nombre del cliente: ")
        tipo_cliente = entrada_no_vacia("Tipo de cliente (p. ej. Regular, Corporativo, VIP): ")
        pid = entrada_entero_positivo("ID del producto: ")
        if pid not in productos:
            print("ID de producto no encontrado.")
            return
        producto = productos[pid]
        print(f"Producto seleccionado: {producto['nombre']} (stock: {producto['stock']})")
        cantidad = entrada_entero_positivo("Cantidad a vender: ")
        if cantidad > producto['stock']:
            print(f"Stock insuficiente. Disponible: {producto['stock']}. Venta abortada.")
            return

        porc_desc = input("Porcentaje de descuento a aplicar (0-100) [0]: ").strip()
        if porc_desc == "":
            porc_desc = 0.0
        else:
            porc_desc = float(porc_desc)
            if not (0 <= porc_desc <= 100):
                print("El descuento debe estar entre 0 y 100. Venta abortada.")
                return

        fecha_venta = entrada_fecha("Fecha de la venta")
        precio_unit = producto['precio_unitario']
        total_bruto = precio_unit * cantidad
        monto_desc = total_bruto * (porc_desc / 100.0)
        total_neto = total_bruto - monto_desc

        registro = {
            "id_venta": siguiente_id_venta,
            "cliente": cliente,
            "tipo_cliente": tipo_cliente,
            "id_producto": pid,
            "nombre_producto": producto['nombre'],
            "cantidad": cantidad,
            "precio_unitario": precio_unit,
            "total_bruto": round(total_bruto, 2),
            "porc_descuento": round(porc_desc, 2),
            "monto_descuento": round(monto_desc, 2),
            "total_neto": round(total_neto, 2),
            "fecha": fecha_venta,
        }

        # Actualizar stock
        producto['stock'] -= cantidad

        ventas.append(registro)
        siguiente_id_venta += 1
        print(f"Venta registrada (ID {registro['id_venta']}). Total neto: {registro['total_neto']:.2f}")
    except ValueError:
        print("Entrada numérica inválida. Venta abortada.")
    except Exception as e:
        print("Error al registrar venta:", e)
        traceback.print_exc()

def ver_ventas():
    if not ventas:
        print("No hay ventas registradas.")
        return
    print("\nHistorial de ventas:")
    print(f"{'ID':<4} {'Fecha':<12} {'Cliente':<20} {'Producto':<25} {'Cant':>4} {'Bruto':>9} {'Desc%':>6} {'Neto':>9}")
    for s in ventas:
        fecha_str = s['fecha'].strftime("%Y-%m-%d")
        print(f"{s['id_venta']:<4} {fecha_str:<12} {s['cliente'][:20]:<20} {s['nombre_producto'][:25]:<25} "
              f"{s['cantidad']:>4} {s['total_bruto']:>9.2f} {s['porc_descuento']:>6.2f} {s['total_neto']:>9.2f}")
    print("")

# -------------------------
# Reportes
# -------------------------
def top_n_productos(n=3):
    if not ventas:
        print("No hay ventas para analizar top de productos.")
        return []
    totales = {}
    for s in ventas:
        pid = s['id_producto']
        totales[pid] = totales.get(pid, 0) + s['cantidad']
    orden = sorted(totales.items(), key=lambda kv: kv[1], reverse=True)
    top = orden[:n]
    resultado = []
    for pid, qty in top:
        p = productos.get(pid, {"nombre":"(eliminado)"})
        resultado.append((pid, p.get('nombre','(eliminado)'), qty))
    return resultado

def ventas_por_marca():
    if not ventas:
        print("No hay ventas para agrupar por marca.")
        return {}
    totales_marca = defaultdict(lambda: {"cantidad": 0, "bruto": 0.0, "neto": 0.0})
    for s in ventas:
        pid = s['id_producto']
        producto = productos.get(pid)
        marca = producto['marca'] if producto else "(eliminado)"
        totales_marca[marca]["cantidad"] += s['cantidad']
        totales_marca[marca]["bruto"] += s['total_bruto']
        totales_marca[marca]["neto"] += s['total_neto']
    return totales_marca

def calcular_ingresos():
    if not ventas:
        return {"bruto": 0.0, "descuentos": 0.0, "neto": 0.0}
    bruto = sum(map(lambda s: s['total_bruto'], ventas))   # uso de lambda requerido
    descuentos = sum(map(lambda s: s['monto_descuento'], ventas))
    neto = sum(map(lambda s: s['total_neto'], ventas))
    return {"bruto": round(bruto,2), "descuentos": round(descuentos,2), "neto": round(neto,2)}

def informe_rendimiento_inventario():
    vendidos_por_producto = defaultdict(int)
    for s in ventas:
        vendidos_por_producto[s['id_producto']] += s['cantidad']
    rendimiento = []
    for pid, p in productos.items():
        vendidos = vendidos_por_producto.get(pid, 0)
        stock = p['stock']
        manejado_total = vendidos + stock
        porcentaje_venta = (vendidos / manejado_total) * 100 if manejado_total > 0 else 0.0
        rendimiento.append({
            "id_producto": pid,
            "nombre": p['nombre'],
            "marca": p['marca'],
            "vendidos": vendidos,
            "stock": stock,
            "porc_venta": round(porcentaje_venta,2)
        })
    rendimiento.sort(key=lambda x: x['porc_venta'], reverse=True)
    return rendimiento

def menu_reportes():
    print("\nMenú de reportes:")
    print("1. Top 3 productos por cantidad vendida")
    print("2. Ventas agrupadas por marca")
    print("3. Resumen de ingresos (bruto, descuentos, neto)")
    print("4. Reporte de rendimiento de inventario")
    print("5. Mostrar todos los reportes")
    print("0. Volver al menú principal")
    elec = input("Elige una opción: ").strip()
    return elec

def manejar_reportes():
    while True:
        try:
            c = menu_reportes()
            if c == '0':
                return
            elif c == '1':
                top = top_n_productos(3)
                if not top:
                    continue
                print("\nTop 3 productos:")
                for pid, nombre, qty in top:
                    print(f"ID {pid} - {nombre}: {qty} unidades vendidas")
                print("")
            elif c == '2':
                agrupado = ventas_por_marca()
                print("\nVentas por marca:")
                print(f"{'Marca':<20} {'Cant':>6} {'Bruto':>10} {'Neto':>10}")
                for marca, vals in agrupado.items():
                    print(f"{marca[:20]:<20} {vals['cantidad']:>6} {vals['bruto']:>10.2f} {vals['neto']:>10.2f}")
                print("")
            elif c == '3':
                ingresos = calcular_ingresos()
                print("\nResumen de ingresos:")
                print(f"Ingreso bruto: {ingresos['bruto']:.2f}")
                print(f"Total descuentos: {ingresos['descuentos']:.2f}")
                print(f"Ingreso neto: {ingresos['neto']:.2f}\n")
            elif c == '4':
                perf = informe_rendimiento_inventario()
                print("\nRendimiento de inventario (porc_venta = vendidos / (vendidos + stock)):")
                print(f"{'ID':<4} {'Nombre':<30} {'Marca':<15} {'Vend':>6} {'Stock':>6} {'%Venta':>8}")
                for item in perf:
                    print(f"{item['id_producto']:<4} {item['nombre'][:30]:<30} {item['marca'][:15]:<15} "
                          f"{item['vendidos']:>6} {item['stock']:>6} {item['porc_venta']:>8.2f}")
                print("")
            elif c == '5':
                print("\n--- Top 3 ---")
                top = top_n_productos(3)
                for pid, nombre, qty in top:
                    print(f"ID {pid} - {nombre}: {qty} unidades vendidas")
                print("\n--- Ventas por Marca ---")
                agrupado = ventas_por_marca()
                for marca, vals in agrupado.items():
                    print(f"{marca}: Cant={vals['cantidad']}, Bruto={vals['bruto']:.2f}, Neto={vals['neto']:.2f}")
                print("\n--- Resumen Ingresos ---")
                ingresos = calcular_ingresos()
                print(f"Bruto={ingresos['bruto']:.2f}, Descuentos={ingresos['descuentos']:.2f}, Neto={ingresos['neto']:.2f}")
                print("\n--- Rendimiento Inventario ---")
                perf = informe_rendimiento_inventario()
                for item in perf:
                    print(f"{item['id_producto']}: {item['nombre']} - Vendidos {item['vendidos']}, Stock {item['stock']}, %Venta {item['porc_venta']}%")
                print("")
            else:
                print("Opción inválida.")
        except Exception as e:
            print("Error generando reporte:", e)
            traceback.print_exc()

# -------------------------
# Menú principal y bucle
# -------------------------
def imprimir_menu_principal():
    print("\nMenú Principal - Sistema de Inventario y Ventas")
    print("1. Listar productos")
    print("2. Agregar producto")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Registrar una venta")
    print("6. Ver historial de ventas")
    print("7. Reportes")
    print("0. Salir")
    elec = input("Selecciona una opción: ").strip()
    return elec

def bucle_principal():
    print("Bienvenido al Sistema de Inventario y Ventas (Consola)")
    inicializar_productos()
    while True:
        try:
            opcion = imprimir_menu_principal()
            if opcion == '0':
                print("Saliendo del programa. ¡Hasta luego!")
                break
            elif opcion == '1':
                listar_productos()
            elif opcion == '2':
                agregar_producto()
            elif opcion == '3':
                actualizar_producto()
            elif opcion == '4':
                eliminar_producto()
            elif opcion == '5':
                registrar_venta()
            elif opcion == '6':
                ver_ventas()
            elif opcion == '7':
                manejar_reportes()
            else:
                print("Opción desconocida. Elige un elemento válido del menú.")
        except KeyboardInterrupt:
            print("\nSe detectó interrupción por teclado. Saliendo de forma segura.")
            break
        except Exception as e:
            print("Ocurrió un error inesperado:", str(e))
            traceback.print_exc()
            print("Regresando al menú principal.")

if __name__ == "__main__":
    bucle_principal()
