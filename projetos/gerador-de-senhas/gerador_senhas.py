import random
import string

# Junta letras, numeros e simbolos num conjunto so de caracteres
caracteres = string.ascii_letters + string.digits + string.punctuation

# Pergunta o tamanho da senha. O input recebe texto,
# o int converte esse texto em numero
tamanho = int(input("Quantos caracteres? "))

# Monta a senha sorteando um caractere por vez
senha = ""
for i in range(tamanho):
    senha = senha + random.choice(caracteres)

print(senha)
