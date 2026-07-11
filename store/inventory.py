import warnings
import json

class Producto:
    def __init__(self, nombre: str, precio: float, existencias=0):
        self.nombre = nombre
        self.precio = precio
        self.unidades = existencias

class Inventario:
    def __init__(self):
        self.store = "MI NEGOCIO"
        self.existencias_globales = 0
        self.valor_inventario = 0.00
        self.lista_productos = list()
        self.productos_set = set()
        self.stock_minimo = 5

    def set_store_name(self, store_name:str):
        self.store = store_name

    def guardar_inventario(self):
        inventario_json = {
            "store": self.store,
            "products": []
        }
        for producto in self.lista_productos:
            producto_json = {
                "name": producto.nombre,
                "price": producto.precio,
                "stock": producto.unidades
            }
            inventario_json["productos"].append(producto_json)
        with open("data/inventory.json", "w", encoding="utf-8") as file:
            json.dump(inventario_json, file, indent=4, ensure_ascii=False)
        print("\n\tInventario persistido")
    
    def cargar_inventario(self):
        self.productos_set.clear()
        self.lista_productos.clear()
        try:
            with open("data/inventory.json", "r", encoding="utf-8") as file:
                inventario_json = json.load(file)
            self.store = inventario_json["store"]
            productos_json = inventario_json["products"]
            for product_js in productos_json:
                product_object = Producto(product_js["name"],
                                        product_js["price"],
                                        product_js["stock"])
                self.productos_set.add(product_object.nombre)
                self.lista_productos.append(product_object)
            self.actualizar_valores_globales()
            print("\tInventario cargado")
            self.mostrar_inventario()
            return "STR-000"
        except Exception as e:
            warnings.warn(f"No se pudo cargar la información previa, debido a: {e}")

    def set_inventario_name(self, nombre_tienda: str):
        self.store = nombre_tienda
        return "STR-000"

    def crear_producto(self, nombre: str, precio: float, unidades: int):
        if nombre in self.productos_set:
            warnings.warn("El producto a crear ya existe")
            return "STR-305"
        else:
            nuevo_producto = Producto(nombre, precio, unidades)
            self.lista_productos.append(nuevo_producto)
            self.productos_set.add(nombre)
            self.actualizar_valores_globales()
            self.mostrar_inventario()
            return "STR-000"

    def mostrar_inventario(self, low_stock=False):
        if low_stock:
            title = f"\n\tInventario con bajo stock de {self.store}"
        else:
            title = f"\n\tInventario de {self.store}"
        div = "\t=" + ("=" * (len(title) - 1))
        print(title)
        print(div)
        print("\tID\tPRODUCTO\tPRECIO\tCANTIDAD")
        for i, producto in enumerate(self.lista_productos):
            producto_2_show = producto.nombre
            if len(producto_2_show) < 8:
                producto_2_show += (" " * (8 - len(producto_2_show)))
            if low_stock:
                if producto.unidades < self.stock_minimo:
                    print(f"\t{i+1}\t{producto_2_show}\t{producto.precio}\t{producto.unidades}")
                else:
                    continue
            else:
                print(f"\t{i+1}\t{producto_2_show}\t{producto.precio}\t{producto.unidades}")
        if not low_stock:
            print(f"\n\tExistencias globales: {self.existencias_globales}")
            print(f"\tValor del inventario: {self.valor_inventario}")
        

    def reabastecer_producto(self, nombre_producto: str, unidades: int) -> str:
        if unidades < 0:
            warnings.warn("Las unidades para reabastecer no pueden ser menor a 0")
            return "STR-301"
        else:
            if unidades is float:
                warnings.warn("Las unidades para reabastecer tienen que ser enteros")
                return "STR-302"
            else:
                if nombre_producto in self.productos_set:
                    for producto in self.lista_productos:
                        if producto.nombre == nombre_producto:
                            producto.unidades += unidades
                    self.actualizar_valores_globales()
                    self.mostrar_inventario()
                    return "STR-000"
                else:
                    warnings.warn("El producto a reabastecer no existe")
                    return "STR-303"
    
    def eliminar_producto(self, nombre_producto: str) -> str:
        del_index = 0
        del_flag = False
        if nombre_producto in self.productos_set:
            for index, producto in enumerate(self.lista_productos):
                if nombre_producto == producto.nombre:
                    del_index = index
                    del_flag = True
                    break
            if del_flag == True:
                self.productos_set.remove(nombre_producto)
                self.lista_productos.pop(del_index)
                self.actualizar_valores_globales()
                print(f'\tProducto "{nombre_producto}" eliminado')
                self.mostrar_inventario()
                return "STR-000"
        else:
            warnings.warn("El producto a eliminar no existe")
            return "STR-304"
        
    def actualizar_valores_globales(self):
        unidades_globales = 0
        inventory_value = 0
        for producto in self.lista_productos:
            unidades_globales += producto.unidades
            full_product_value = producto.precio * producto.unidades
            inventory_value += full_product_value
        self.existencias_globales = unidades_globales
        self.valor_inventario = inventory_value
        print("\n\tValores globales actualizados")
