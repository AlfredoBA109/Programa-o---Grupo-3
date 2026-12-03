#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Exercício 13 - Calculadora científica
# Operações: +  -  *  /  (binárias) | pot (binária) | raiz (unária)
operacao = input("Operação (+, -, *, /, pot, raiz): ").lower()

if operacao == "raiz":
    n = float(input("Número: "))
    if n < 0:
        print("Erro: não existe raiz quadrada real de número negativo.")
    else:
        print(f"raiz({n}) = {n ** 0.5}")

elif operacao == "+" or operacao == "-" or operacao == "*" \
        or operacao == "/":
    a = float(input("Primeiro número: "))
    b = float(input("Segundo número: "))
    if operacao == "+":
        print(f"{a} + {b} = {a + b}")
    elif operacao == "-":
        print(f"{a} - {b} = {a - b}")
    elif operacao == "*":
        print(f"{a} * {b} = {a * b}")
    else:
        if b == 0:
            print("Erro: divisão por zero.")
        else:
            print(f"{a} / {b} = {a / b}")

elif operacao == "pot":
    base = float(input("Base: "))
    expoente = float(input("Expoente: "))
    if base == 0 and expoente < 0:
        print("Erro: zero elevado a expoente negativo (divisão por zero).")
    elif base < 0 and expoente != int(expoente):
        print("Erro: base negativa com expoente fracionário não é real.")
    else:
        print(f"{base} ^ {expoente} = {base ** expoente}")

else:
    print("Erro: operação inválida.")
