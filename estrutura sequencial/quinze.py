ganhoH = float(input('digite seu ganho por hora: '))
HorasT = float(input('digite suas horas trabalhadas: '))

salarioBruto = ganhoH * HorasT


inss = salarioBruto * 0.08

ir = salarioBruto * 0.01

sindicato = salarioBruto * 0.05

liquido = salarioBruto - inss - ir - sindicato 

print(f'Salário Bruto: R${salarioBruto:.2f}')
print(f'IR(11%): R${ir:.2f}')
print(f'INSS (8%): R${inss:.2f}')
print(f'Sindicato ( 5%): R${sindicato:.2f}')
print(f'Salário Liquido : R${liquido:.2f}')

