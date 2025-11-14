produto1=float(input("digite o primeiro produto: "))
produto2=float(input("digite o segundo produto: "))
produto3=float(input("digite o terceiro produto: "))

if produto1 < produto2 and produto1 < produto3 :
   print('voce devera comprar o primeiro produto:R$ ',produto1)
elif produto2 < produto1 and produto2 < produto3 :
   print('voce devera comprar o segundo produto:R$ ',produto2)
else:
   print('voce devera comprar o terceiro produto:R$ ',produto3)   


 