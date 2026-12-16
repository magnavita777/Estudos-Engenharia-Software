# Gerador de Senhas

Programa em Python que gera senhas aleatórias com o tamanho que o usuário escolher, misturando letras maiúsculas e minúsculas, números e símbolos.

## Como funciona

1. O módulo `string` fornece as listas prontas de caracteres: `ascii_letters` (letras), `digits` (números) e `punctuation` (símbolos).
2. As três listas são juntadas num conjunto só com o operador `+`, que em texto significa concatenar.
3. O programa pergunta quantos caracteres a senha deve ter. O `input` recebe a resposta como texto e o `int` converte para número.
4. Um laço `for` repete o sorteio a quantidade de vezes escolhida. A cada volta, `random.choice` sorteia um caractere do conjunto e ele é colado no final da senha.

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

- Módulos `random` e `string`
- Concatenação de strings
- Laço `for` com `range`
- Entrada do usuário com `input` e conversão com `int`
