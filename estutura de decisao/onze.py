salario = float(input('Digite seu salario: '))

if salario <= 280 :
    percentual_aumento = 0.20
    reajuste = salario * percentual_aumento
    percentual= '20%'
elif salario > 280 < 700 :
     percentual_aumento = 0.15
     reajuste = salario * percentual_aumento
     percentual= '15%'
elif salario > 700 < 1500:
     percentual_aumento = 0.10
     reajuste = salario * percentual_aumento
     percentual= '10%'   
else:
      percentual_aumento = 0.05
      percentual= '5%'
      reajuste = salario * percentual_aumento

novo_salario = salario + reajuste

print(f'Salário antes do reajuste: R$ {salario:.2f}')
print(f'Percentual aplicado: {percentual}')
print(f'Valor do aumento: R$ {reajuste:.2f}')
print(f'Novo salário: R$ {novo_salario:.2f}')



