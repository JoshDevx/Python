name = input("Ingresa tu nombre: ")

print(f"Hello {name}")

num_one = int(input("Ingrese el primer numero: ")) 

num_two = int(input("Ingrese el segundo numero: "))
suma = num_one + num_two
div = num_one/num_two

print(f"La suma de los numeros {num_one} y {num_two} es: {suma}")
print(f"Resultado de la division: {div:.2f}") #:.2f formatear a dos decimales
