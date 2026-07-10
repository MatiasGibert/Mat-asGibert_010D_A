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
def validar_nombre(nombre): return len(nombre) > 0
def validar_cantidad(cantidad): return cantidad > 0

# Leer Opción y buscar juego
#---------------------------------------
def leer_opcion(op): return op >0 and op < 7
def buscar_juego_plataforma(plataforma,juegos):
    for i in juegos:
        if plataforma == juegos[i][1]:
            return True
        else:
            return False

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
                    print(juegos[i],inventario[i][0])
        else:
            print("El precio minimo no puede ser mayor al precio maximo")
    except:
        print("Porfavor solo usar números enteros")


# Actualizar precio de juego
#---------------------------------------

# Agregar juego
#---------------------------------------

# Eliminar juego
#---------------------------------------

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
                elif op == 3: break
                elif op == 4: break
                elif op == 5: break
                elif op == 6: 
                    print("Programa finalizado")
                    break
        except:
            print("Error!: El valor ingresado Tiene que ser un número entero ")

main()
