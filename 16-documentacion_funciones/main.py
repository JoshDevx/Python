""" PEP 257 """

def ejemplo_sin_docstring():
    return "Hola, mundo"

def ejemplo_con_docstring():
    """
    Esta funcion devuelve un saludo.
    
    returns:
        str: un saludo en español
    """
    return "Hola, mundo"

print(ejemplo_con_docstring.__doc__)
help(ejemplo_con_docstring)