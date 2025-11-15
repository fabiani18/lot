
"""1 + 2"""
welcome = "!Hello world¡"
print(welcome)

"""3"""
name = input("Write your name: ")
print(f'!Hola {name}')

"""4 - Arithmetic operation"""
#operation = (3 + 2 / (2 * 5))^2
#print(f'The result of the operation is: {operation}')

"""5 -- Escribir un programa que pregunte al usuario por el número de horas trabajadas y 
el coste por hora. Después debe mostrar por pantalla la paga que le corresponde."""

PRICE = 8

def salary():
    count_hour = float(input("Numbers of hour worked: "))
    result = count_hour * PRICE
    return result

total = salary()
print(f'El salario es el siguiente {total}')

"""6 -- Escribir un programa que lea un entero positivo, , introducido por el usuario y 
después muestre en pantalla la suma de todos los enteros desde 1 hasta . La suma de los  
primeros enteros positivos puede ser calculada de la siguiente forma:"""

n = int(input("Ingresa un numero: "))
suma = n * (n + 1) / 2
print(f'La suma de los primeros números enteros desde 1 hasta {n} es {suma}')

"""7 --Escribir un programa que pida al usuario su peso (en kg) y estatura (en metros), 
calcule el índice de masa corporal y lo almacene en una variable, y muestre por pantalla la 
frase Tu índice de masa corporal es <imc> donde <imc> es el índice de masa corporal calculado 
redondeado con dos decimales."""

weight = float(input("Enter your weight: "))
height = float(input("Enter your height: "))

imc = (weight / (height ** 2))
print(f'Tu índice de mas corpotal es: {round(imc, 6)}')

###### CADENAS###

"""Escribir un programa que pregunte el nombre del usuario en la consola y 
un número entero e imprima por pantalla en líneas distintas el nombre del usuario tantas 
veces como el número introducido."""

name = input("What is your name: ")
num = int(input("Enter a number: "))

for i in range(num):
    result = name * i
    print(f'{result}')

