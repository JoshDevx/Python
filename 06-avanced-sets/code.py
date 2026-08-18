locales = {"Joshua", "Jayden", "Mer", "Maximo", "Janelly"}
extranjero = {"Joshua", "Jayden", "Mer", "Janelly"}

locales_names = locales.difference(extranjero)
print(locales_names)


locales_names = extranjero.difference(locales)
print(locales_names)