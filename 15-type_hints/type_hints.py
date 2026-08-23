"""Typing con python"""

variable = 42 #int

print(f"Variable: {variable}, del tipo: {type(variable)}")

variable = "Hola"

print(f"Variable: {variable}, del tipo: {type(variable)}")


otra_variable: int = 44
print(f"Variable: {otra_variable}, del tipo: {type(otra_variable)}")

user_id: int | None = None

# variable = valor
# variable: tipo = valor


"""
task_id: int = 1
title: str = "Buy groceries"
completed: bool = False
due_date: str | None = "2023-12-31" # Usando sintaxis moderna (Python 3.10+)
metadata: dict[str, str] = {"priority": "high"} # Sintaxis moderna (Python 3.9+)
tags: list[str] = ["shopping", "important"] # Sintaxis moderna (Python 3.9+)
"""


def suma_clara(a: int, b: int) -> int:
    return a + b

suma_clara()

articles: list[dict] = [
    {"title": "example"},
    {"title": "example"}
]