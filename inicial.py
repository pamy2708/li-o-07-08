def inicial(nome):
    return nome[0].upper()
print(inicial("Pamela"))
print(inicial("Yasmim"))

def inicial(nome):
    if nome:
        return nome[0].upper()
    else:
        return("nome invalido")