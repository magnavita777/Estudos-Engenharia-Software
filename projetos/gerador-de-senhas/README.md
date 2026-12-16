# Gerador de Senhas

Programa em Python que gera senhas aleatorias com o tamanho que o usuario escolher, misturando letras maiusculas e minusculas, numeros e simbolos.

## Como funciona

1. O modulo `string` fornece as listas prontas de caracteres: `ascii_letters` (letras), `digits` (numeros) e `punctuation` (simbolos).
2. As tres listas sao juntadas num conjunto so com o operador `+`, que em texto significa concatenar.
3. O programa pergunta quantos caracteres a senha deve ter. O `input` recebe a resposta como texto e o `int` converte para numero.
4. Um laco `for` repete o sorteio a quantidade de vezes escolhida. A cada volta, `random.choice` sorteia um caractere do conjunto e ele e colado no final da senha.

## Como rodar

```bash
python gerador_senhas.py
```

Exemplo:

```
Quantos caracteres? 16
xK9#mQ2$vL8pZw!4
```

## O que pratiquei

- Modulos `random` e `string`
- Concatenacao de strings
- Laco `for` com `range`
- Entrada do usuario com `input` e conversao com `int`
