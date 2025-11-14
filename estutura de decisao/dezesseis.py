import math


a = float(input("Digite o valor A :"))
b = float(input("Digite o valor B:"))
c = float(input("Digite o valor C:"))

delta = b ** 2 - 4 * a * c

if delta  < 0 : 
    print('A equação não possui raízes.Programa Encerrado')   
elif delta == 0 :
   print('A equação possui apenas uma raiz real')  
   raiz = -b / (2 * a)   
   print(f'a raiz é {raiz}')
elif delta > 0 :
   print('A equaçaõ possui duas raízes')    
   x1 =(-b + math.sqrt(delta)) / (2 * a)
   x2 =(-b - math.sqrt(delta)) / (2 * a)
   print(f'As raízes são x1 = {x1} e x2 = {x2}')    

