#======================================
# 
#======================================

# Menu visible
#---------------------------------------

def mostrar_menu():
    print("=========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma\n2. Búsqueda de juegos por rango de precio\n3. Actualizar precio de juego")
    print("4. Agregar juego\n5. Eliminar juego\n6. Salir")
    print("=====================================")

# Validadores
#---------------------------------------
def validar_titulo_juego(titulo): return len(titulo) > 0
def validar_plataforma_juego(plataforma): return len(plataforma) > 0 and not " " in plataforma
def validar_genero_juego(genero): return len(genero) > 0 
def validar_stock(stock): return stock >= 0
def validar_clasificacion_juego(clasificacion): return clasificacion == "E" or clasificacion == "T" or clasificacion == "M"
def validar_multiplayer(multiplayer): return multiplayer == "S" or multiplayer == "N"
def validar_codigo(codigo): return len(codigo) > 0
def validar_precio(precio): return precio >0
def validar_nombre_editor(editor): return len(editor) >0
# Leer Opción y buscar juego
#---------------------------------------
def leer_opcion(op): return op >0 and op < 7


# Stock por plataforma
#---------------------------------------
def stock_por_plataforma(juegos):
    plataforma = input("Ingrese su plataforma\nPC/SWITCH/PS5/XBOX\n: ").upper()
    return stock_plataforma(plataforma,juegos)

def stock_plataforma(plataforma,juegos):
        for i in juegos:
            if plataforma == juegos[i][1]:
                print(juegos[i])
            else:
                print("Plataforma inválida")
                return
    
    

# Búsqueda de juegos por rango de precio
#---------------------------------------
def busqueda_juegos_precio(juegos,inventario):
    try:
        precio_minimo = int(input("Ingrese su precio minimo: $"))
        precio_maximo = int(input("Ingrese su precio máximo: $"))
        if precio_minimo <= precio_maximo:
            for i in inventario:
                if inventario[i][0] >= precio_minimo and inventario[i][0] <= precio_maximo:
                    if inventario[i][1] >0:
                        print(juegos[i],inventario[i][0])
                    else:
                        print("UPS! : No quedan stock juegos con estos parametros")
                        return
                else:
                    print("Error!: No hay juegos disponibles con los parametros ingresados")
                    return
        else:
            print("Error!: El precio minimo no puede ser mayor al precio maximo")
    except:
        print("Error!: Porfavor solo usar números enteros")


# Actualizar precio de juego
#---------------------------------------
def buscar_codigo(codigo,inventario):
    if codigo in inventario:
        return True
    else:
        return False

def actualizar_precio(inventario):
    try:
        codigo = input("Ingrese el código del juego a actualizar precio")
        if buscar_codigo(codigo,inventario) == False:
            print("Error!: Código no existente")
            return
        nuevo_precio = int(input("Ingrese el nuevo precio que se desea colocar: $"))
        if nuevo_precio >=0:
            for i in inventario:
                if codigo == inventario[i]:
                    inventario[i][1] = nuevo_precio
        else:
            print("Error!: El precio tiene que ser un número entero")
            return
        print("Precio Actualizado")
    except:
        print("Error!: Porfavor solo usar números enteros")


# Agregar juego
#---------------------------------------

def registrar_juego():
    titulo = input("Ingrese el titulo del juego a agregar: ").strip()
    if not validar_titulo_juego(titulo):
        print("Error!: El titulo no puede quedar vacio")
        return
    plataforma = input("Ingrese plataforma: ").upper()
    if not validar_plataforma_juego(plataforma):
        print("Error!: La plataforma no puede quedar vacia o con espacios")
        return
    genero = input("Ingrese el género del juego: ").strip()
    if not validar_genero_juego(genero):
        print("Error!: El género del juego no puede quedar vacio")
        return
    clasificacion = input("Ingrese la clasificacion del juego E/T/M : ").upper()
    if not validar_clasificacion_juego(clasificacion):
        print("Error!: solo se pueden usar las opciones anteriormente dichas sin espacios (E/T/M)")
        return
    multiplayer = input("El juego contiene multiplayer? S/N").upper()
    if not validar_multiplayer(multiplayer):
        print("Error!: Seleccione una de las opciones anteriormente dadas (S/N)")
        return
    else:
        if multiplayer == "S":
            multiplayer = True
        else:
            multiplayer = False
    editor = input("Ingrese el nombre del editor: ").strip()
    if not validar_nombre_editor(editor):
        try:
            precio = int(input("Ingrese el precio del juego: $"))
            if not validar_precio(precio):
                print("Error!: El precio tiene que ser un numero mayor que 0")
                return
        
            stock = int(input("¿Cuanto stock hay disponible del juego?: "))
            if not validar_stock(stock):
                print("Error!: El stock tiene que ser un numero entero mayor o igual a 0")
                return
        except:
            print("Error!: Tiene que ser un número entero mayor o igual a 0")
            return
    codigo = input("Ingrese el código del juego: ").strip()
    if not validar_codigo(codigo):
        print("Error!: El codigo no puede quedar vacio")
        return
    elif buscar_codigo(codigo) == True:
        print("Error!: El código anteriormente colocado ya esta en uso!")
        return

def agregar_juego(titulo,plataforma,genero,clasificacion,multiplayer,editor,precio,stock,codigo,juegos,inventario):
    juegos[codigo]=[titulo,plataforma,genero,clasificacion,multiplayer,editor]
    inventario[codigo]=[precio,stock]
    print("Juego Agregado!")

# Eliminar juego
#---------------------------------------

def eliminar_juego(inventario,juegos):
    codigo =input("Ingrese código del juego a eliminar: ")
    if codigo in inventario:
        inventario.pop[codigo]
        juegos.pop[juegos]
        print("Juego eliminado correctamente")
    else:
        print("Código no existente")
        return

# Main
#---------------------------------------

def main():
    juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'SWITCH', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'SWITCH', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'XBOX', 'estrategia', 'M', False, 'IronGate'],
    
    }
    inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
    
    }
    while True:
        try:
            mostrar_menu()
            op = int(input(""))
            if not leer_opcion(op):
                print("Error!: El valor ingresado tiene que ser un número dentro del rango")
            else:
                if op == 1: stock_por_plataforma(juegos) 
                elif op == 2: busqueda_juegos_precio(juegos,inventario)
                elif op == 3: actualizar_precio(inventario) 
                elif op == 4: registrar_juego()
                elif op == 5: eliminar_juego(inventario,juegos)
                elif op == 6: 
                    print("Programa finalizado")
                    break
        except:
            print("Error!: El valor ingresado Tiene que ser un número entero ")

main()
