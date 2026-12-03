#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Exercício 18 - Precificação dinâmica de voos
tarifa_base = float(input("Tarifa base (u.m.): "))
antecedencia = int(input("Antecedência da compra (dias): "))
ocupacao = float(input("Ocupação do avião (%): "))
classe = input("Classe (E/B): ").upper()
vip = input("Passageiro VIP (S/N): ").upper()

if tarifa_base <= 0 or antecedencia < 0 or ocupacao < 0 or ocupacao > 100:
    print("Erro: valores numéricos inválidos.")
elif classe != "E" and classe != "B":
    print("Erro: classe inválida (use E ou B).")
elif vip != "S" and vip != "N":
    print("Erro: indique S ou N para o estatuto VIP.")
else:
    multiplicador = 1.0

    # 1) Efeito da antecedência
    if antecedencia <= 2:
        multiplicador = multiplicador + 0.60
    elif antecedencia <= 7:
        multiplicador = multiplicador + 0.35
    elif antecedencia <= 14:
        multiplicador = multiplicador + 0.15
    elif antecedencia <= 30:
        multiplicador = multiplicador + 0
    elif antecedencia <= 60:
        multiplicador = multiplicador - 0.10
    else:
        multiplicador = multiplicador - 0.15

    # 2) Efeito da ocupação
    if ocupacao >= 90:
        multiplicador = multiplicador + 0.50
    elif ocupacao >= 75:
        multiplicador = multiplicador + 0.30
    elif ocupacao >= 50:
        multiplicador = multiplicador + 0.10
    elif ocupacao < 30:
        multiplicador = multiplicador - 0.10

    # 3) Efeito da classe
    if classe == "B":
        multiplicador = multiplicador + 0.20

    # 4) Tetos: agravamento máximo de 100% e piso de 0,80
    if multiplicador > 2.0:
        multiplicador = 2.0
    if multiplicador < 0.80:
        multiplicador = 0.80

    # 5) Desconto VIP (só com voo pouco cheio e compra antecipada)
    desconto_vip = 0
    if vip == "S":
        if ocupacao >= 75 or antecedencia < 15:
            desconto_vip = 0
        elif classe == "E":
            desconto_vip = 0.10
        else:
            desconto_vip = 0.05

    multiplicador = multiplicador - desconto_vip
    if multiplicador < 0.70:
        multiplicador = 0.70

    preco_final = tarifa_base * multiplicador

    print(f"Multiplicador final: {multiplicador:.2f}")
    print(f"Desconto VIP aplicado: {desconto_vip * 100:.0f}%")
    print(f"Preço final: {preco_final:.2f}")
