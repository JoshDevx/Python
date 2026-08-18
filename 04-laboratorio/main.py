#Se pide que usuario ingrese su nombre, edad.
#Se imprime un saludo y su edad en días

user_name = input("Ingresa tu nombre: ")
user_age = int(input("Ingresa tu edad: "))
age_days = user_age * 365

print(f"Hola, {user_name}, tu edad en días es: {age_days}")