saque = int (input("Valor do saque"))

if saque >= 10 and saque <= 600 :
    print("saque válido")
else:
    print ('saque inválido')
 


qtd_100 = saque // 100
resto = saque % 100

qtd_50 = resto // 50
resto = resto  % 10

qtd_10 = resto // 10
resto = resto % 10

qtd_5 = resto // 5
resto = resto % 5

qtd_1 = resto // 1
resto = resto % 1

print(f"R$ 100: {qtd_100} notas")
print(f"R$ 50: {qtd_50} notas")
print(f"R$ 10: {qtd_10} notas")
print(f"R$ 5: {qtd_5} notas")
print(f"R$ 1: {qtd_1} notas")