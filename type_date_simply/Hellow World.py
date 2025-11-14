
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
