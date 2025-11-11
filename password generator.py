import random

#1️ Todos los caracteres posibles para la contraseña
characters = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

#2️ Pedimos al usuario la longitud de la contraseña
length = int(input("Introduce la longitud de la contraseña: "))

#3️ Variable vacía donde guardaremos la contraseña generada
password = ""

#4️ Usamos un bucle para generar la contraseña
for i in range(length):
    password += random.choice(characters)  # Elegimos un carácter al azar y lo añadimos

#5️ Mostramos la contraseña final
print("Tu contraseña generada es:", password)
