#dos diccionarios relacionados

prendas = {
'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon',
True],
'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester',
True],
'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon',
True],
'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon',
False],
}

bodega = {
'S001': [7990, 12],
'S002': [19990, 0],
'S003': [29990, 3],
'S004': [24990, 6],
'S005': [17990, 8],
'S006': [14990, 2],
}

def menu():
    print("""========== MENÚ PRINCIPAL ==========
    1. Unidades por categoría
    2. Búsqueda de prendas por rango de precio
    3. Actualizar precio de prenda
    4. Agregar prenda
    5. Eliminar prenda
    6. Salir
    =====================================""")

def validar_prenda(prenda):
    if prenda.strip() == " ":
        return False
    else:
        return True

def leer_opcion():
    while opcion < 1 or opcion > 6:
        opcion = 0
        try:
            opcion = int(input("ingrese una opcion"))
            if opcion < 1 or opcion > 6:
                print("Error: solo se permiten opciones desde 1 al 6.")
        except ValueError:
            print("Error: solo se permiten numeros enteros")
            opcion = 0
    
    while opcion != 6:
        menu()
        opcion = leer_opcion
        if opcion == 1:
            input("Ingrese categoría a consultar: ")

        else:
            print("El total de unidades disponibles es: ")
        try:
            if opcion == 2:
                input("Ingrese precio mínimo:")
            elif 

        except ValueError:

        if opcion == 3:


        elif opcion == 4:

        elif opcion ==5:
