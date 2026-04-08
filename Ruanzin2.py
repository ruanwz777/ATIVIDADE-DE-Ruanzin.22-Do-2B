produto = int(input('qual o preço da mercadoria? '))
desconto = int(input('qual o valor do desconto? '))
valordodesconto = (produto * (desconto/150))
descontoaplicado = produto - valordodesconto
print(f' o valor do desconto foi de {valordodesconto} reais, e o valor do desconto já aplicado foi de {descontoaplicado}reais')