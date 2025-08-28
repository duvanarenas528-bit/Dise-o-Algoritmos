TipoCarta = ["Tréboles", "Corazones", "Picas", "Diamantes"]
valores = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]

ab_tipo = {
    "Tréboles": "T",   # Trebols
    "Corazones": "C",  # Corazones
    "Picas": "P",      # Picas
    "Diamantes": "D"   # Diamantes
}


baraja = []
for palo in TipoCarta:                     
    for valor in valores:                  
        baraja.append([palo, valor])  


def valor_carta(carta):
    palo, valor = carta
    return (TipoCarta.index(palo), valores.index(valor))


def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        print("Iteración externa =", i)
        for j in range(0, n - i - 1):
            print("Comparando:", lista[j], "con", lista[j+1])
            if valor_carta(lista[j]) > valor_carta(lista[j+1]):
                lista[j], lista[j+1] = lista[j+1], lista[j]
                print(" Intercambio realizado:", lista)
    return lista

baraja_ordenada = bubble_sort(baraja)


print("Baraja Organizada en lista abreviada")
lista_abreviada = []
for carta in baraja_ordenada:
    palo, valor = carta
    lista_abreviada.append(f"{valor}{ab_tipo[palo]}")

print(lista_abreviada)
