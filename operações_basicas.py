def operações_basicas(a,b):
   soma = a + b 
   subtração = a - b
   multiplicação = a * b 

   if b != 0:
      divisão = a / b
   else:
      divisão = "divisão por zero não é permitido"

   return soma, subtração, multiplicação, divisão

resultado = operações_basicas(10,6)
print(resultado)

resultado = operações_basicas(3, 2)
print(resultado)

