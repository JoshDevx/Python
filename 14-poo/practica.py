class User:
    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def mostrar_info(self):
        print(f"{self.name} - {self.age} - {self.email}")
    
    def es_mayor_de_edad(self):
        return self.age >= 18
    
    @classmethod
    def from_dic(cls, data):
        return cls(data["name"], int(data["age"]), data["email"])
    
    @staticmethod
    def email_valido(email):
        return "@" in email and "." in email


users = [
    {"name": "Ana", "age": "15", "email": "ana@mail.com"},
    {"name": "Luis", "age": "17", "email": "luis@mail.com"},
    {"name": "Carla", "age": "35", "email": "carla@mail.com"},
]

user_one = User(**users[0])
user_one.mostrar_info()


user_dos = User.from_dic(users[1])
user_dos.mostrar_info()

print(User.email_valido("Josh@gmail.com"))
print(User.email_valido("Josh.com"))