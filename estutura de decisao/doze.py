valorH = float(input('Quanto voce ganha por hora? '))
quantH = float(input('Total de horas que voce trabalhou: '))

salarioBruto = (valorH) * (quantH)
percentual_ir = 0
desconto_ir = 0
percentual_inss = 10
desconto_inss = salarioBruto * (percentual_inss / 100)
percentual_fgts = 11
valor_fgts = salarioBruto * (percentual_fgts / 100)
percentual_sindicato = 3                        
desconto_sindicato = 0

if salarioBruto <= 900 :
    percentual_ir = 0
elif salarioBruto <= 1500 :
    percentual_ir = 5
elif salarioBruto <= 2500 :
    percentual_ir = 10
else:
    percentual_ir = 20

desconto_ir = salarioBruto * (percentual_ir / 100)
total_descontos = desconto_ir + desconto_inss
salario_liquido = salarioBruto - total_descontos




print(f'Salário Bruto:({valorH:.2f} * {quantH:.0f})       : R${salarioBruto:10.2f}')
print(f"(-) IR ({percentual_ir:2d}%)                    : R$ {desconto_ir:10.2f}")
print(f"(-) INSS ({percentual_inss:2d}%)                  : R$ {desconto_inss:10.2f}")
print(f"FGTS ({percentual_fgts:2d}%)                      : R$ {valor_fgts:10.2f}")
print(f"Total de descontos              : R$ {total_descontos:10.2f}")
print(f"Salário Líquido                 : R$ {salario_liquido:10.2f}")
