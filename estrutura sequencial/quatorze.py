peso=float(input('quantidade de peso: '))
limite = 50
multa = 4.00
if peso > limite:
    excesso = peso - limite
    multa = excesso - multa

    print(f'peso por peixe {peso:.2f}kg')
    print(f'excesso de peixe {excesso:.2f}kg')
    print(f'multa por peixe {multa:.2f}Rs')
 
