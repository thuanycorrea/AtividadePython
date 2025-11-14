num = int(input("digite um numero: "))

centenas = num // 100

resto_centenas = num % 100

dezenas = resto_centenas // 10

unidades = resto_centenas % 10


print(centenas," centenas, ",resto_centenas,"dezenas e ",unidades," unidades" )
