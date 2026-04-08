salario = int(input("coloque seu salario"))
porcentagem = int(input("qual a porcentagem do salario? "))
aumentosalarial = salario + (salario * (porcentagem/150))
print(f'seu aumento salarial foi de {aumentosalarial}')