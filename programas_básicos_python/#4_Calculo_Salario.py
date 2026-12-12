"""Programa: Cálculo del salario neto.
Calcula el salario neto de un empleado a partir de su salario bruto, porcentaje
de impuestos y deducciones.
"""

#Solicitar datos.
salario_bruto = float(input("Ingresa el salario:"))
porcentaje_impuestos = float(input("Ingresa el procentaje de impuestos:"))
deducciones = float(input ("Ingresa las deducciones adicionales:"))

#Calcular el impuesto
impuesto = salario_bruto * (porcentaje_impuestos / 100)

#Calcular y mostrar salario neto
print (f"El salario neto es: ${salario_bruto - impuesto - deducciones:.2f}")