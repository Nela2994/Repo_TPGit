# #Ejercicio 1— “Caja del Kiosco”..
nombre = input("Ingrese el nombre del cliente: ")
while not nombre.isalpha() or nombre == "":
    nombre = input("Error. El nombre debe contener solo letras y no estar vacío: ")

cant_str = input("Cantidad de productos a comprar: ")
while not cant_str.isdigit() or int(cant_str) == 0:
    cant_str = input("Error. Ingrese un número entero mayor a 0: ")

cantidad = int(cant_str)

total_sin_descuento = 0.0
total_con_descuento = 0.0

for i in range(1, cantidad + 1):
    print(f"\n--- Producto {i} ---")
    
    precio_str = input(f"Ingrese el precio del producto {i}: ")
    while not precio_str.isdigit():
        precio_str = input("Error. Ingrese un número válido para el precio: ")
    
    precio = int(precio_str)
    
    tiene_descuento = input("¿Tiene descuento? (S/N): ").lower()
    while tiene_descuento != "s" and tiene_descuento != "n":
        tiene_descuento = input("Error. Ingrese 'S' para sí o 'N' para no: ").lower()
    

    total_sin_descuento += precio
    
    if tiene_descuento == "s":
        precio_final = precio * 0.90
    else:
        precio_final = precio
        
    total_con_descuento += precio_final

ahorro_total = total_sin_descuento - total_con_descuento
promedio_por_producto = total_con_descuento / cantidad

print("\n" + "="*30)
print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento}")
print(f"Ahorro total: ${ahorro_total}")
print(f"Promedio por producto: ${promedio_por_producto:.2f}")
print("="*30)

# #-------------------------------------------------------------------------------------------------------------------
# # Ejercicio 2 — “Acceso al Campus y Menú Seguro”

user_real = "alumno"
pass_real = "python123"

intentos = 1
acceso = False

while intentos <= 3:
    print("Intento", intentos, "/ 3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")
    
    if usuario == user_real and clave == pass_real:
        print("Acceso concedido.")
        acceso = True
        break 
    else:
        print("Error: credenciales inválidas.")
        intentos = intentos + 1

if acceso == False:
    print("Cuenta bloqueada")
else:
    opcion = "0"
    while opcion != "4":
        print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
        opcion = input("Opción: ")
        if opcion.isdigit() == False:
            print("Error: ingrese un número válido.")
        elif int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción fuera de rango.")
        else:
            if opcion == "1":
                print("Estado: Inscripto")   
            elif opcion == "2":
                nueva = input("Nueva clave (mínimo 6 letras): ")
                if len(nueva) < 6:
                    print("Error: clave muy corta.")
                else:
                    confirma = input("Repita la clave: ")
                    if nueva == confirma:
                        pass_real = nueva
                        print("Clave cambiada.")
                    else:
                        print("Error: no coinciden.")             
            elif opcion == "3":
                print("Mensaje: ¡No te rindas, vas por buen camino!")                
    print("Has salido del sistema.")
    
#-------------------------------------------------------------------------------------------------------------------
#Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)”

lunes1 ="Marianela "
lunes2 ="Lucia"
lunes3 ="Juan Cruz"
lunes4 ="Lorenzo "

martes1 ="Ana Maria"
martes2 ="Jorge"
martes3 ="Martin"

op = 0

while op != 5:
    print("\n--- MENÚ ---")
    print("1- Reservar turno")
    print("2- Cancelar turno")
    print("3- Ver agenda del día")
    print("4- Ver resumen")
    print("5- Salir")

    op = int(input("Elegí una opción: "))

    if op == 1:
        dia = input("Elegí el día (1=Lunes, 2=Martes): ")
        nombre = input("Nombre del paciente: ")

        if dia == "1":
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Ese paciente ya tiene un turno asignado 😊")
            else:
                if lunes1 == "":
                    lunes1 = nombre
                elif lunes2 == "":
                    lunes2 = nombre
                elif lunes3 == "":
                    lunes3 = nombre
                elif lunes4 == "":
                    lunes4 = nombre
                else:
                    print("Lo siento, no quedan turnos disponibles para el lunes")

        elif dia == "2":
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Ese paciente ya tiene un turno asignado 😊")
            else:
                if martes1 == "":
                    martes1 = nombre
                elif martes2 == "":
                    martes2 = nombre
                elif martes3 == "":
                    martes3 = nombre
                else:
                    print("Lo siento, no quedan turnos disponibles para el martes")

    elif op == 2:
        dia = input("Elegí el día (1=Lunes, 2=Martes): ")
        nombre = input("Nombre del paciente a cancelar: ")

        if dia == "1":
            if lunes1 == nombre:
                lunes1 = ""
                print("Turno cancelado correctamente 👍")
            elif lunes2 == nombre:
                lunes2 = ""
                print("Turno cancelado correctamente 👍")
            elif lunes3 == nombre:
                lunes3 = ""
                print("Turno cancelado correctamente 👍")
            elif lunes4 == nombre:
                lunes4 = ""
                print("Turno cancelado correctamente 👍")
            else:
                print("No encontramos ese turno")

        elif dia == "2":
            if martes1 == nombre:
                martes1 = ""
                print("Turno cancelado correctamente 👍")
            elif martes2 == nombre:
                martes2 = ""
                print("Turno cancelado correctamente 👍")
            elif martes3 == nombre:
                martes3 = ""
                print("Turno cancelado correctamente 👍")
            else:
                print("No encontramos ese turno")

    elif op == 3:
        dia = input("Elegí el día (1=Lunes, 2=Martes): ")

        if dia == "1":
            print("\nAgenda del lunes:")
            print("1:", lunes1 if lunes1 != "" else "libre")
            print("2:", lunes2 if lunes2 != "" else "libre")
            print("3:", lunes3 if lunes3 != "" else "libre")
            print("4:", lunes4 if lunes4 != "" else "libre")

        elif dia == "2":
            print("\nAgenda del martes:")
            print("1:", martes1 if martes1 != "" else "libre")
            print("2:", martes2 if martes2 != "" else "libre")
            print("3:", martes3 if martes3 != "" else "libre")

    elif op == 4:
        l = 0
        m = 0

        if lunes1 != "": l += 1
        if lunes2 != "": l += 1
        if lunes3 != "": l += 1
        if lunes4 != "": l += 1

        if martes1 != "": m += 1
        if martes2 != "": m += 1
        if martes3 != "": m += 1

        print("\nResumen:")
        print("Lunes:", l, "turnos ocupados")
        print("Martes:", m, "turnos ocupados")

        if l > m:
            print("El día con más turnos es Lunes")
        elif m > l:
            print("El día con más turnos es Martes")
        else:
            print("Ambos días tienen la misma cantidad de turnos")

print("Gracias por usar el sistema 😊")

#-------------------------------------------------------------------------------------------------------------------
#Ejercicio 4 — “Escape Room: La Bóveda”

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
contador_forzar_seguido = 0

nombre_agente = input("Ingrese el nombre del agente: ")
while nombre_agente.isalpha() == False:
    print("Nombre inválido. Use solo letras.")
    nombre_agente = input("Ingrese el nombre del agente: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    
    if alarma == True and tiempo <= 3:
        print("\n--- BLOQUEO DEL SISTEMA ---")
        print("La alarma y el poco tiempo bloquearon la bóveda. Perdiste.")
        break 

    print("\n-------------------------------------------")
    print(f"AGENTE: {nombre_agente}")
    print(f"ENERGÍA: {energia} | TIEMPO: {tiempo} | CERRADURAS: {cerraduras_abiertas}/3")
    if alarma == True:
        print("ESTADO: 🚨 ALARMA ACTIVADA 🚨")
    else:
        print("ESTADO: Silencioso")
    print("-------------------------------------------")

    print("1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía, -1 tiempo)")
    
    opcion = input("Seleccione una opción: ")
    while opcion.isdigit() == False or (opcion != "1" and opcion != "2" and opcion != "3"):
        print("Opción no válida. Intente de nuevo.")
        opcion = input("Seleccione una opción (1, 2 o 3): ")

    if opcion == "1":
        contador_forzar_seguido = contador_forzar_seguido + 1
        energia = energia - 20
        tiempo = tiempo - 2

        if contador_forzar_seguido == 3:
            print("¡La cerradura se trabó! Se activó la alarma por forzar 3 veces seguidas.")
            alarma = True
        else:
            if energia < 40:
                print("¡CUIDADO! Tenés poca energía. Hay riesgo de que suene la alarma.")
                n_alarma = input("Elegí un número del 1 al 3: ")
                while n_alarma.isdigit() == False or (n_alarma != "1" and n_alarma != "2" and n_alarma != "3"):
                    n_alarma = input("Número inválido. Elegí 1, 2 o 3: ")
                
                if n_alarma == "3":
                    alarma = True
                    print("🚨 ¡ACTIVASTE LA ALARMA POR UN ERROR DE MOVIMIENTO!")

            if alarma == False:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("¡Éxito! Abriste una cerradura forzándola.")

    elif opcion == "2":
        contador_forzar_seguido = 0
        energia = energia - 10
        tiempo = tiempo - 3
        
        print("Iniciando proceso de hackeo...")
        for paso in range(1, 5):
            codigo_parcial = codigo_parcial + "A"
            print(f"Procesando... Código parcial actual: {codigo_parcial}")
        
        if len(codigo_parcial) >= 8:
            if cerraduras_abiertas < 3:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("¡HACKEO COMPLETADO! El sistema cedió y abrió una cerradura.")
                codigo_parcial = "" 

    elif opcion == "3":
        contador_forzar_seguido = 0 
        tiempo = tiempo - 1
        
        if alarma == True:
            print("El ruido de la alarma no te deja descansar bien. Perdés 10 de energía extra.")
            energia = energia - 10
        
        energia = energia + 15
        if energia > 100:
            energia = 100
        print(f"Descanso finalizado. Energía actual: {energia}")

if cerraduras_abiertas == 3:
    print(f"\n¡VICTORIA! El Agente {nombre_agente} logró abrir la bóveda.")
elif energia <= 0:
    print("\nDERROTA: Te quedaste sin energía y te desmayaste.")
elif tiempo <= 0:
    print("\nDERROTA: Se te acabó el tiempo y llegó la policía.")
else:
    print("\nEl juego ha terminado.")
    
# #-------------------------------------------------------------------------------------------------------------------
#Ejercicio 5 — “Escape Room:"La Arena del Gladiador" 

nombre_gladiador = input("Nombre del Gladiador: ")
while nombre_gladiador.isalpha() == False:
    print("Error: Solo se permiten letras.")
    nombre_gladiador = input("Nombre del Gladiador: ")

vida_gladiador = 100      
vida_enemigo = 100          
pociones = 3                
ataque_pesado = 15          
ataque_enemigo = 12         
juego_activo = True        

print("\n=== INICIO DEL COMBATE ===")

while vida_gladiador > 0 and vida_enemigo > 0:
    
    print("\n-------------------------------------------")
    print(f"{nombre_gladiador} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo})")
    print(f"Pociones restantes: {pociones}")
    print("-------------------------------------------")
    
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz (Usa for)")
    print("3. Curar")

    opcion = input("Elija su acción: ")
    while opcion.isdigit() == False or (opcion != "1" and opcion != "2" and opcion != "3"):
        print("Error: Ingrese 1, 2 o 3.")
        opcion = input("Elija su acción: ")

    
    if opcion == "1":
        danio_final = float(ataque_pesado) 
        
        if vida_enemigo < 20:
            danio_final = danio_final * 1.5
            print("¡GOLPE CRÍTICO! El enemigo está débil.")
            
        vida_enemigo = vida_enemigo - int(danio_final)
        print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")

    elif opcion == "2":
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            vida_enemigo = vida_enemigo - 5
            print(" > Golpe conectado por 5 de daño")

    elif opcion == "3":
        if pociones > 0:
            vida_gladiador = vida_gladiador + 30
            pociones = pociones - 1
            print(f"Usaste una poción. Vida actual: {vida_gladiador}")
        else:
            print("¡No quedan pociones! Perdiste el turno buscando en tu mochila.")

    if vida_enemigo > 0:
        vida_gladiador = vida_gladiador - ataque_enemigo
        print(f"¡El enemigo te atacó por {ataque_enemigo} puntos de daño!")


print("\n===========================")
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre_gladiador} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
print("===========================")