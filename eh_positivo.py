def eh_positivo(numero):
    if numero > 0:
        return "positivo"
    elif numero < 0:
        return "negativo"
    else:
        return "zero"
print(eh_positivo(10))
print(eh_positivo(-5))
print(eh_positivo(0))

