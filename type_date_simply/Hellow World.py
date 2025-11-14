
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


