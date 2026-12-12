"""Programa: Cálculo del IMC
Calcula el índice de Masa Corporal de una persona a partir de su peso 
en kilogramos y su altura.
"""

# Solicitar datos
peso = float(input("Ingresa tu peso en kilogramos:"))
altura = float(input("Ingresa tu altura en metros:"))

#Calcular y mostrar IMC
print(f"Tu IMC es: {peso / (altura * altura):.2f}")