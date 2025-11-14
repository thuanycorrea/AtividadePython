turno = input('Em que turno voce estuda? ')
turnos = turno.upper()

if  turnos == 'M':
    print("Bom dia!")
elif turnos == 'V':
    print("Boa tarde!")
elif turnos == 'N':
    print("Boa noite!")   
else:
    print('Valor Inválido!')
