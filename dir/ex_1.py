
### Repaso
### Maximo de un numero
def max(a, b):
    if (a > b):
        return a
    else:
        return b

print(max(2, 4))

#Maximo de 3 numeros
def max_de_tres(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print(max_de_tres(8, 2, 1))

"""Definir una función que calcule la longitud de una lista o una cadena dada. (Es cierto que python
tiene la función len() incorporada, pero escribirla por nosotros mismos resulta un muy buen
ejercicio."""

def longitud(text):
    count = 0
    for char in text: 
        count += 1
        print(f"{char} = {count}")  
    return count

# Usar la función
total = longitud("Hola Mundo")
print("Longitud total:", total)

"""Escribir una función que tome un carácter y devuelva True si es una vocal, de lo contrario
devuelve False."""

def vocal(vocal):
    if vocal in "aeiou":
        return True
    else:
        return False

print(vocal("a"))

"""Escribir una funcion sum() y una función multip() que sumen y multipliquen respectivamente
todos los números de una lista. Por ejemplo: sum([1,2,3,4]) debería devolver 10 y multip([1,2,3,4])
debería devolver 24."""

def sum(suma):
    acum = 0
    #Iterar sobre una lista
    for i in suma:
        acum += i
    return acum

def multip(multi):
    acum = 1
    #Iterar sobre una lista
    for i in multi:
        acum *= i
    return acum

suma = sum(([1, 2, 3, 4]))
multiplicacíon = (multip([1, 2, 3, 4]))

print("Suma total:", suma)
print("Multiplicacíon total:", multiplicacíon)

"""Definir una función inversa() que calcule la inversión de una cadena. Por ejemplo la cadena
"estoy probando" debería devolver la cadena "odnaborp yotse"""


def inversa(text):
    reverse = ""
    for char in text:
        reverse = char + reverse # antepone cada caracter
    return reverse

text = inversa("estoy probando")
print("La cadena al reverse es:", text)

"""Definir una función es_palindromo() que reconoce palíndromos (es decir, palabras que tienen el
mismo aspecto escritas invertidas), ejemplo: es_palindromo ("radar") tendría que devolver True."""

def es_palindromo(text):
    reverse = ""
    for char in text:
        reverse = char + reverse
        if text == reverse:
            return True
    return False

print(es_palindromo("reconocer"))

"""Definir una función superposicion() que tome dos listas y devuelva True si tienen al menos 1
miembro en común o devuelva False de lo contrario. Escribir la función usando el bucle for
anidado."""

def superposicion(list1, list2):
    for i in list1:
        for j in list2:
            if i == j:
                return True
    return False

print(superposicion([1, 2, 3], [4, 2, 7]))

"""Definir una función generar_n_caracteres() que tome un entero n y devuelva el caracter
multiplicado por n. Por ejemplo: generar_n_caracteres(5, "x") debería devolver "xxxxx"."""

def generar_n_caracteres(num, caracter):
    result = num * caracter
    return result

print(generar_n_caracteres(5, "x"))

"""Definir un histograma procedimiento() que tome una lista de números enteros e imprima un
histograma en la pantalla. Ejemplo: procedimiento([4, 9, 7]) debería imprimir lo siguiente:"""

def procedimiento(list):
    for numero in list:
        print('*' * numero)
        
procedimiento([4, 9, 7])

"""Exercises"""
