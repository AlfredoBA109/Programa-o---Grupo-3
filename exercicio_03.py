#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Exercício 3 - Imposto progressivo por escalões
rendimento = float(input("Rendimento anual bruto (u.m.): "))
dependentes = int(input("Número de dependentes: "))

if rendimento < 0 or dependentes < 0:
    print("Erro: rendimento e dependentes não podem ser negativos.")
else:
    # Limite máximo de 4 dependentes para dedução
    if dependentes > 4:
        dependentes = 4

    deducao = dependentes * 1000
    base = rendimento - deducao
    if base < 0:
        base = 0

    # Limites dos escalões
    X = 7000
    Y = 20000
    Z = 40000

    if base <= X:
        imposto = 0
    elif base <= Y:
        imposto = (base - X) * 0.10
    elif base <= Z:
        imposto = (Y - X) * 0.10 + (base - Y) * 0.18
    else:
        imposto = (Y - X) * 0.10 + (Z - Y) * 0.18 + (base - Z) * 0.25

    if rendimento > 0:
        taxa_media = imposto / rendimento * 100
    else:
        taxa_media = 0

    print(f"Dedução por dependentes: {deducao:.2f}")
    print(f"Rendimento coletável: {base:.2f}")
    print(f"Imposto efetivo: {imposto:.2f}")
    print(f"Taxa média real: {taxa_media:.2f}%")
