import math
#### CALCULAR LITROS TOTAIS NECESSÁRIOS COM FOLGA
metros=float(input("digite o tamanho em metros: "))
litros_base = metros / 6
folga = litros_base * 0.1
quantidadeLitros = litros_base + folga

print("\n--- Resultados de Compra ---\n")

#### calculo das latas de 18
quantidadeLatas = math.ceil (quantidadeLitros / 18)
precoLata = quantidadeLatas * 80

### calculo de 3,6
quantGalao = math.ceil (quantidadeLitros / 3.6)
precoGalo = quantGalao * 25 

### MISTURA
latas_mistura = int(quantidadeLitros / 18) 
custo_latas_mistura = latas_mistura * 80

litros_restantes = quantidadeLitros % 18

# 3. Calculamos os galões necessários para o restante (Arredondamos para cima)
galoes_mistura = math.ceil(litros_restantes / 3.6)
custo_galoes_mistura = galoes_mistura * 25

# 4. Calculamos o preço total da mistura
preco_total_mistura = custo_latas_mistura + custo_galoes_mistura


print(f"comprar apenas latas de 18 litros:{quantidadeLatas:.2f}")
print(f"preço total das latas:{precoLata:.2f} ")
print(f"comprar apenas galoes de 3,6 litros:{quantGalao :.2f}")
print(f"preço total dos Galoes:{precoGalo:.2f} ")


print("\n. Comprar em Mistura :")
print(f"Latas de 18 Litros: {latas_mistura}")
print(f"Galões de 3,6 Litros: {galoes_mistura}")
print(f" Preço Total: R$ {preco_total_mistura:.2f}")
