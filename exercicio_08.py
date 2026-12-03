#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Exercício 8 - Conversor de escalas termométricas
temperatura = float(input("Temperatura: "))
escala = input("Escala de origem (C/F/K): ").upper()

valida = True
erro = ""

# Validação da escala e do zero absoluto
if escala == "C":
    if temperatura < -273.15:
        valida = False
        erro = "abaixo do zero absoluto (-273,15 °C)"
elif escala == "F":
    if temperatura < -459.67:
        valida = False
        erro = "abaixo do zero absoluto (-459,67 °F)"
elif escala == "K":
    if temperatura < 0:
        valida = False
        erro = "abaixo do zero absoluto (0 K)"
else:
    valida = False
    erro = "escala desconhecida (use C, F ou K)"

if not valida:
    print(f"Erro: temperatura inválida - {erro}.")
else:
    # Passo intermédio: converter tudo para Celsius
    if escala == "C":
        celsius = temperatura
    elif escala == "F":
        celsius = (temperatura - 32) * 5 / 9
    else:
        celsius = temperatura - 273.15

    fahrenheit = celsius * 9 / 5 + 32
    kelvin = celsius + 273.15
    celsius = round(celsius, 2)

    if escala == "C":
        print(f"{fahrenheit:.2f} °F")
        print(f"{kelvin:.2f} K")
    elif escala == "F":
        print(f"{celsius:.2f} °C")
        print(f"{kelvin:.2f} K")
    else:
        print(f"{celsius:.2f} °C")
        print(f"{fahrenheit:.2f} °F")

    # Estado físico da água à pressão normal (1 atm)
    if celsius < 0:
        print("Estado da água: sólido (gelo)")
    elif celsius == 0:
        print("Estado da água: ponto de fusão (sólido/líquido)")
    elif celsius < 100:
        print("Estado da água: líquido")
    elif celsius == 100:
        print("Estado da água: ponto de ebulição (líquido/gasoso)")
    else:
        print("Estado da água: gasoso (vapor)")
