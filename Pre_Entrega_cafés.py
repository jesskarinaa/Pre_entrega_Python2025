##Mi lista de Cafés
#Cafés-> [nombre, tamaño, precio]


cafe_1 = ['Latte','Mediano', 3000]
cafe_2 = ['Café con leche', 'Pequeño', 2000]
cafe_3 = ['Capuccino','Grande', 2500]

#Listado de cafés
cafes = [ 
            cafe_1, 
            cafe_2, 
            cafe_3,
            ['Mocca', 'Mediano', 3500]
        ]
#cafes = [] #lista vacia

menu = """
    ** Menú de Cafetería **
    1. Agregar un nuevo producto
    2. Mostrar cafés disponibles
    3. Buscar en el menú
    4. Eliminar producto
    5. Salir
    ************************
    """

#PRINCIPAL
print("\nBienvenidos al sistema de gestión de caféteria.")
while True:
    print(menu)
    opcion = input("Seleccione una opcion (1-5): ")
    match opcion:
        case '1':
            #Codigo para agregar un nuevo producto
            print("\nAgregando un nuevo producto...")
            nombre = input("Ingrese el nombre: ").title().strip()
            #Validación
            while not nombre:
                print("Este campo es obligatorio. Intente nuevamente")
                nombre = input("Ingrese nombre: ").title().strip()

            #Tamaños
            print("\nTamaños disponibles: Pequeño, Mediano, Grande")
            tamaño = input("Ingrese el tamaño: ").title().strip()
            #Validación
            while tamaño not in ['Pequeño', 'Mediano', 'Grande']:
                print("Tamaño no válido. Seleccione: Pequeño, Mediano o Grande")
                tamaño = input("Ingrese tamaño: ").title().strip()

            #Validación 
            precio_valido = False
            while not precio_valido:
                precio_input = input("Ingrese el precio:$ ").strip()
                if precio_input and precio_input.isdigit():
                    precio = int(precio_input)
                    if precio > 0:
                        precio_valido = True
                    else:
                        print("El precio debe ser mayor a 0. Intente nuevamente")
                else:
                    print("Error. Intente nuevamente")

            #Creando un nuevo producto, en este caso, mi cafeteria solo vende cafés por el momento.
            nuevo_cafe = [nombre, tamaño, precio]

            #Agregando a la lista de cafés
            cafes.append(nuevo_cafe)
            print(f"El café '{nombre}' ({tamaño}) ha sido agregado exitosamente!.")
        
        case '2':
            #Ver todos los cafés
            print(f"\nCafés en el menú ({len(cafes)}):")
            if not cafes:
                print("No hay cafés registrados")
            else:
                for indice in range(len(cafes)):
                    print(f"{indice+1} - Café: {cafes[indice][0]}, Tamaño: {cafes[indice][1]}, Precio: ${cafes[indice][2]}")
        
        case '3':
            #Para buscar por nombre
            print("\nBuscando producto...")
            if not cafes:
                print("No existe el producto registrado")
            else:
                buscar_nombre = input('Ingrese el nombre del producto a buscar: ').strip()
                cafes_encontrados = []
                
                for cafe in cafes:
                    if buscar_nombre.lower() in cafe[0].lower():
                        cafes_encontrados.append(cafe)
                
                if cafes_encontrados:
                    print(f"Se encontraron {len(cafes_encontrados)} café(s):")
                    for i, cafe in enumerate(cafes_encontrados, 1):
                        print(f"{i} - Café: {cafe[0]}, Tamaño: {cafe[1]}, Precio: ${cafe[2]}")
                else:
                    print("No se encontraron coincidencias con el nombre ingresado.")
        
        case '4':
            # Para eliminar un producto
            print("\nEliminando un producto...")
            if not cafes:
                print("No existen productos registrados.")
            else:
                print("Productos disponibles:")
                for indice in range(len(cafes)):
                    print(f"{indice+1} - {cafes[indice][0]} - {cafes[indice][1]} - ${cafes[indice][2]}")
                
                
                indice_input = input("Ingrese el número del producto a eliminar: ").strip()
                if indice_input.isdigit():
                    indice_eliminar = int(indice_input)
                    if 1 <= indice_eliminar <= len(cafes):
                        cafe_eliminado = cafes.pop(indice_eliminar - 1)
                        print(f"Café '{cafe_eliminado[0]}' ha sido eliminado exitosamente")
                    else:
                        print("Número inválido. Ingrese un número de la lista")
                else:
                    print("Entrada invalida. Debe ingresar un número correspondiente al producto")
        
        case '5':
            #SALIR
            print("\nSaliendo del sistema de cafetería...")
            break
        
        case _: #Si ingresa cualquier otra cosa
            print("\nOpción incorrecta, intente nuevamente.")

print("\nGracias por usar el sistema de gestión de caféteria. Saludos!")
