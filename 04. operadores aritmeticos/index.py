# * Operadores Aritméticos : *

# Adição +
# Subtração -
# Multiplicação *
# Divisão /
# Potência **
# Divisão Inteira //
# Resto da Divisão %

# * Ordem de Precedência : *

# () 
#  **
# * / // %
# + -

# Exemplo de espaçamento usando o print :
# name = input("Qual é o seu nome? ")
# print("Prazer em te conhecer, {:<20}!".format(name))

# Valor usando variavél , e diretamente na mascára
# n1 = int(input("Um valor: "))
# n2 = int(input("Outro valor: "))
# s = n1 + n2
# m = n1 * n2
# d = n1 / n2
# di = n1 // n2
# e = n1 ** n2
# print("A soma é {}, \n o produto é {}, e \n a divisão é {:3f}".format(s,m,d), end=" >>> ")
# print("Divisão inteira {} e \n potência {}".format(di, e))

# Desafios
# 1
# Crie um programa que peça um número inteiro , mostre o antecessor e o sucessor desse número.
# n = int(input("Digite aqui um número: "))
# print("O antecessor de {} é {}, e seu sucessor é {}".format(n, n-1, n+1))

# 2
# Crie um algoritmo que leia um número e mostrre o seu dobro, triplo e raiz quadrada.
# numero = int(input("Digite um número: "))
# dobro = n*2
# triplo = n*3
# raiz = n**(1/2)
# print("O dobro: {}\nO triplo: {}\nRaiz Quadrada: {}".format(dobro,triplo,raiz))

# 3
# Desenvolva um programa que leia as duas notas de um aluno, calcule e mostre a sua média.
# media1 = int(input("Digite a primeira nota da média: "))
# media2 = int(input("Digite a segunda nota da média: "))
# mediaFinal = (media1+media2) / 2
# print("A média final do aluno é {}".format(mediaFinal))

# 4
# Escreva um programa que leia um valor em metros e exiba ele convertendo-o em centimetros e milimetros.
# metro = int(input("Digite aqui o valor em metros: "))
# centimetro = metro * 100
# milimitro = metro * 1000
# print("O valor {} em :\nCentimetros: {}\nMilímetros: {}".format(metro, centimetro, milimitro))

# 5
# Faça um programa que leia um número inteiro qualquer e mostre na tela a sua tabuada.
# n = int(input("Digite o valor para a tabuada: "))
# print("A tabuada de {} :\n\n{}X1 = {}\n{}X2 = {}\n{}X3 = {}\n{}X4 = {}\n{}X5 = {}\n{}X6 = {}\n{}X7 = {}\n{}X8 = {}\n{}X9 = {}\n{}X10 = {}".format(n,n,(n*1),n,(n*2),n,(n*3),n,(n*4),n,(n*5),n,(n*6),n,(n*7),n,(n*8),n,(n*9),n,(n*10)))

# 6
# Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos Dólares ela pode comprar.
# real = float(input("Quanto de valor em R$ você deseja converter para US$? "))
# dolar = real / 5.65
# print('A conversão de R${} para US$ seria de apróximadamente US${:.2f}'.format(real, dolar))

# 7
# Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinnta necessária para pintá-la, sabendo que cada litroo litro de tinta, pinta uma área de 2m**2
# altura = float(input("Qual é a altura da parede? "))
# largura = float(input("Qual é a largura da parede? "))
# area = altura * largura 
# print("Para pintar sua parede você vai precisar de {} litros de tinta.".format((area/2)*2))

# 8
# Faça um algoritmo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.
# preco = float(input("Qual é o valor do produto que deseja aplicar o desconto? "))
# porcentagem = float(input("Quanto de desconto você quer aplicar sobre o produto? "))
# desconto = (preço * porcentagem / 100)
# print("O valor do produto com desconto de {}% fica R$ {}!".format(porcentagem, preço - desconto))

# 9
# Faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário, com 15% de aumento.
salario = float(input("Quanto é o salário do funcionário? "))
porcentagem = float(input("Em quanto vai aumentar o salário? "))
aumento = salario * porcentagem / 100
print("O salário do funcionario de R$ {}, agora é R$ {:.2f}".format(salario, salario + aumento))