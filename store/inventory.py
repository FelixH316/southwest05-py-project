import warnings

class Producto:
    def __init__(self, nombre: str, precio: float, existencias=0):
        self.nombre = nombre
        self.precio = precio
        self.stock = existencias

class Inventario:
    def __init__(self, nombre_tienda):
        self.store = nombre_tienda
        self.existencias_globales = 0
        self.valor_inventario = 0.00
        self.lista_productos = list()
        self.productos_set = set()
    
    def crear_producto(self, nombre: str, precio: float, stock: int):
        if nombre in self.productos_set:
            warnings.warn("El producto a crear ya existe")
            return "STR-305"
        else:
            nuevo_producto = Producto(nombre, precio, stock)
            self.lista_productos.append(nuevo_producto)
            self.productos_set.add(nombre)

    def mostrar_inventario(self):
        print(f"\n\tInventario de la tienda {self.store}")
        print(f"\tExistencias globales: {self.existencias_globales}")
        print(f"\tValor del inventario: {self.valor_inventario}")
        for producto in self.lista_productos:
            print(producto)
    
    def mostrar_bajo_stock(self):
        print(f"\n\tINVENTARIO CON BAJO STOCK")
        print(f"\tInventario de la tienda {self.store}")
        for producto in self.lista_productos:
            if producto.stock < 5:
                print(producto)
    
    def reabastecer_producto(self, nombre_producto: str, unidades: int) -> str:
        if unidades < 0:
            warnings.warn("Las unidades para reabastecer no pueden ser menor a 0")
            return "STR-301"
        else:
            if unidades is float:
                warnings.warn("Las unidades para reabastecer tienen que ser enteros")
                return "STR-302"
            else:
                if producto in self.productos_set:
                    for producto in self.lista_productos:
                        if producto.nombre == nombre_producto:
                            producto.stock += unidades
                    return "STR-000"
                else:
                    warnings.warn("El producto a reabastecer no existe")
                    return "STR-303"
    
    def eliminar_producto(self, nombre_producto: str) -> str:
        del_index = 0
        del_flag = False
        if producto in self.productos_set:
            for index, producto in enumerate(self.lista_productos):
                if nombre_producto == producto.nombre:
                    del_index = index
                    del_flag = True
                    break
            if del_flag == True:
                self.productos_set.remove(nombre_producto)
                self.lista_productos.pop(del_index)
                return "STR-000"
        else:
            warnings.warn("El producto a eliminar no existe")
            return "STR-304"

