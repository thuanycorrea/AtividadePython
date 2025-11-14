nota1 = float(input('digite sua primeira nota: '))
nota2 = int(input('digite sua segunda nota: '))

media = (nota1 + nota2) / 2
print('média: ',media)

if media == 9.0 and 10 :
    print('APROVADO')
elif media == 7.5 and 9.0:
    print('APROVADO')
elif media == 6.0 and 7.5:
    print('APROVADO')
elif media == 4.0 and 6.0:
    print('APROVADO')
elif media == 4.0 and 0 :
    print('APROVADO')
else: 
    print("REPROVADO")  


print('Média de Aproveitamento      Conceito')
print('Entre 9.0 e 10.0              A ')
print('Entre 7.5 e 9.0               B')
print('Entre 6.0 e 7.5               C ')
print('Entre 4.0 e 0                 D ')
  