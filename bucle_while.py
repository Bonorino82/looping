#sumar numeros hasta que llegue el usuario indique cero
print("el programa va a sumar los números que vayas introduciendo")
print("PARA TERMINAR, INTRODUCE UN CERO")
suma=0
numero=int(input("introduce aquí un número:"))
while numero != 0:
    suma += numero
    numero=int(input("introduce aquí un número:"))
print(f'la suma total es {suma}')

