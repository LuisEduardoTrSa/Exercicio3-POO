menor_valor = 99999999
maior_valor = -99999999
print ("Digite [0] para sair da repeticao")
while True:
    valor = int(input("Digite um valor: "))
    if valor == 0:
        break
    if valor < menor_valor:
        menor_valor = valor
    if valor > maior_valor:
        maior_valor = valor
print (f"Menor valor: {menor_valor:.2f}")
print (f"Maior valor: {maior_valor:.2f}")