import time

print("Bienvenido al Diccionario de Memes Python!")
print("Escribe una palabra en MAYÚSCULAS para conocer su significado.")
print("Podrás preguntar hasta 5 palabras. ¡Empecemos!")

meme_dict = {
    "CRINGE": "Algo excepcionalmente raro o embarazoso.",
    "LOL": "Una respuesta común a algo gracioso.",
    "BRB": "Significa 'Be Right Back', o sea 'Vuelvo enseguida'.",
    "IDK": "Significa 'I don't know', o sea 'No lo sé'.",
    "OMG": "Expresión de sorpresa: ¡Oh, Dios mío!",
    "SUS": "Abreviatura de 'suspicious', o sea 'sospechoso'.",
    "SMH": "Significa 'shaking my head', usado cuando algo decepciona."
}

# Bucle para 5 intentos
contador = 1
while contador <= 5:
    print("")
    print("Intento número " + str(contador))
    word = input("Escribe una palabra que no entiendas: ")
    word = word.upper()

    if word in meme_dict.keys():
        print("Significado: " + meme_dict[word])
    else:
        print("Esa palabra no está en el diccionario. ¡Intenta otra!")
    
    time.sleep(1)
    contador = contador + 1

print("")
print("Gracias por usar el Diccionario de Memes!")
