def pode_votar(idade):
    if idade >=16:
        return ("pode votar")
    else:
        return ("não pode votar")
print(pode_votar(18))
print(pode_votar(15))
    