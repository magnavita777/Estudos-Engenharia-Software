import random
import string

# letras + numeros + simbolos
caracteres = string.ascii_letters + string.digits + string.punctuation

tamanho = int(input("Quantos caracteres? "))

senha = ""
for i in range(tamanho):
    senha = senha + random.choice(caracteres)

print(senha)
