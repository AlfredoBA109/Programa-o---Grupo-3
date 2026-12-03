#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Exercício 23 - Triagem hospitalar (Protocolo de Manchester simplificado)
fc = int(input("Frequência cardíaca (bpm): "))
pas = int(input("Pressão sistólica (mmHg): "))
temp = float(input("Temperatura corporal (°C): "))
spo2 = int(input("Saturação de oxigénio (%): "))
dor = int(input("Nível de dor (0 a 10): "))

if (fc <= 0 or fc > 300 or pas <= 0 or pas > 300 or temp < 25
        or temp > 45 or spo2 < 0 or spo2 > 100 or dor < 0 or dor > 10):
    print("Erro: valores fora dos intervalos fisiologicamente possíveis.")
else:
    # Os critérios mais graves são testados primeiro:
    # qualquer parâmetro crítico sobrepõe os restantes.
    if spo2 < 90 or pas < 80 or fc < 40 or fc > 150 or temp < 32 or temp >= 41:
        print("Classificação: EMERGÊNCIA (Vermelho)")
        print("Atendimento imediato")
    elif (spo2 < 94 or pas < 90 or pas >= 180 or fc < 50 or fc > 130
          or temp < 35 or temp >= 39.5 or dor >= 8):
        print("Classificação: MUITO URGENTE (Laranja)")
        print("Atendimento em até 10 minutos")
    elif (spo2 < 96 or pas < 100 or pas >= 160 or fc < 55 or fc > 110
          or temp >= 38.5 or dor >= 6):
        print("Classificação: URGENTE (Amarelo)")
        print("Atendimento em até 60 minutos")
    elif fc > 100 or pas >= 140 or temp >= 37.5 or dor >= 3:
        print("Classificação: POUCO URGENTE (Verde)")
        print("Atendimento em até 120 minutos")
    else:
        print("Classificação: NÃO URGENTE (Azul)")
        print("Atendimento em até 240 minutos")
