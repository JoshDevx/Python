
users = []

while True:
    user_input = input("Iniciar Registro? (Y/n) ")
    
    if user_input == "n":
        break
    
    user_name = input("Ingrese su nombre: ")
    user_age = input("Ingrese su edad: ")
    user_email = input("Ingrese su email: ")
    
    user = {}
    user["name"] = user_name
    user["age"] = user_age
    user["email"] = user_email

    users.append(user)

for user in users:
    for key, value in user.items():
        print(f"{key} - {value}")
        print("----")

