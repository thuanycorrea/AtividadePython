num1 = float(input('Digite o primeiro numero: '))
num2 = float(input('Digite o segundo numero: '))

numeros = [num1, num2]

print("\n--- RESULTADOS ---")

for num in numeros:
    print(f"\nAnálise do número: {num}")
    
    parte_inteira = int(num)
    
    if num == parte_inteira:
        print("Tipo: INTERO")
     
        if num % 2 == 0:
            print("Paridade: PAR")
        else:
            print("Paridade: ÍMPAR")
            
    else:
        print("Tipo: DECIMAL")
       
    if num > 0:
        print("Sinal: Positivo")
    elif num < 0:
        print("Sinal: Negativo")
    else:
        print("Sinal: Zero")