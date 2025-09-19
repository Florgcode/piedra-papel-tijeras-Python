

nombre1 = input ("¿como se llama el jugador 1?:")
nombre2 = input ("¿como se llama el jugador 2?:")

puntos1 = 0
puntos2 = 0

for ronda in range (1, 4):
    print (" \n--- Ronda" + str(ronda )+ "---")

    jugador1 = input (f"Hola {nombre1}, ¿ que eliges? (piedra, papel o tijeras):")
    jugador2 = input (f"Hola {nombre2}, ¿que eliges? (piedra, papel o tijeras):")

    condicion1 = jugador1 ==  "piedra" and jugador2 == "tijeras"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijeras" and jugador2 == "papel"

    if jugador1 == jugador2:
        print (" ¡ha sido empate!")
    elif condicion1 or condicion2 or condicion3:
        print ("Ronda para" + nombre1)
        puntos1 += 1
    else:
        print ("Ronda para"+ nombre2)
        puntos2  += 1

print("\n --- Resultado Final --- " )  
print (nombre1+ ":" + str (puntos1)+"puntos")
print (nombre2+ ":" + str (puntos2)+"puntos")

if puntos1 > puntos2:
    print ("El ganador es: " + nombre1)
elif puntos2 > puntos1:
    print  ("El ganador es: " + nombre2)
else:
    print ("¡ Es un empate¡")


