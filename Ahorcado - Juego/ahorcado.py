import random
from dibujos import dibujos_ahorcado, logo
from diccionario import palabras

def juego_del_ahorcado():
    MAX_VIDAS = 6
    vidas = MAX_VIDAS
    palabra = random.choice(palabras)
    longitud = len(palabra)
    letras_adivinadas = set() 
    juego_terminado = False

    print(logo)

    # Inicio de bucle para adivinar la palabra
    while not juego_terminado:
        
        # 1. ¡Nuevo Flujo! Reconstruir 'mostrar' con el estado actual del conjunto
        mostrar = "".join([letra if letra in letras_adivinadas else "_" for letra in palabra])
        
        # Lógica de juego ganado (se comprueba al inicio del turno)
        if "_" not in mostrar:
            juego_terminado = True
            print(mostrar)
            print("\n********** ¡Felicidades, haz ganado! 🥳 ************")
            break
        
        print(f"\n*************** {vidas} VIDAS RESTANTES ***************")
        print(dibujos_ahorcado[vidas]) 
        print(mostrar) # Muestra el estado actual
        
        adivinar = input("Adivina una letra: ").lower()
        
        if len(adivinar) != 1 or not adivinar.isalpha():
            print("Error: Ingresa exactamente una letra (a-z) válida para jugar.")
            continue
        
        # 2. Control de duplicados y flujo con 'continue'
        if adivinar in letras_adivinadas:
            print(f"Ya habías adivinado la letra: '{adivinar}'. Intenta con otra.")
            # La palabra ya está impresa arriba, el continue salta el resto del turno.
            continue 
            
        # 3. Si es nueva, la agregamos al conjunto.
        letras_adivinadas.add(adivinar)
        
        # 4. Lógica de vida perdida
        if adivinar not in palabra:
            vidas -= 1
            print(f"¡Oops! La letra '{adivinar}' no forma parte de la palabra secreta.")
            
            if vidas == 0:
                juego_terminado = True
                print(f"\n********** HAZ PERDIDO 🙁 - LA PALABRA CORRECTA ERA: {palabra.upper()} ************")
                
if __name__ == "__main__":
    juego_del_ahorcado()