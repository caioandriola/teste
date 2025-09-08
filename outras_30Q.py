#1
n=int(input(""))
if n>10:
    print("Numero maior que 10")
else: 
    print("Numero menor que 10.")
#2
n=input("")
n_int=int(n)
if n_int<0:
    print("Numero menor que zero.")
else:
    print("Numero maior que zero.")
#3
n=input("")
n_int=int(n)
if n_int%2==0:
    print("par")
else :
    print("impar")
#4
n=input("Digite sua idade: ")
n_int=int(n)
if n_int>=18:
    print("Maior de idade.")
else:
    print("Menor de idade.")
#5
senha=input("Digite a senha: ")
senha_c=1234
if senha==senha_c:
    print("Senha correta.")
else:
    print("Senha incorreta.")
#6
n1=input("")
n1_int=int(n)
n2=input("")
n2_int=int(n)
if n1_int>n2_int:
    print("Primeiro numero maior que o segundo.")
elif n2_int>n1_int:
    print("Segundo numero maior que o primeiro.")
else:
    print("Numeros iguais.")
#7
n1=input("")
n1_int=int(n)
n2=input("")
n2_int=int(n)
n3=input("")
n3_int=int(n3)
if n1>n2:
    maior=n1
    if n3>maior:
        print("O terceiro numero e maior.")
    else:
        print("O maior numero e o primeiro.")
else:
    maior=n2
    if n3>maior:
        print("O terceiro e o maior numero.")
    else:
        print("O segundo e o maior numero.")
#8
nota=float(input())
print(f"A nota do aluno e: {nota}")
#9
idade=int(input())
if idade<=19:
    print("Jovem")
elif idade<59:
    print("Adulto")
elif idade>60:
    print("Idoso")
#10
temp=float(input("Digite a temperatura atual: "))
print(f'Hoje esta fazendo {temp} graus celsius.')
#11
turno=input("Qual o seu turno: \n manha\n tarde\n noite").lower()
if turno=="manha":
    print("turno da manha,show")
elif turno == "tarde":
    print("turno da tarde,show")
elif turno == "noite":
    print("turno da noite, show")
#12
metros=float(input("Quantos metros voce correu?: "))
segundos=float(input("Em Quantos segundos?: "))
velo=metros/segundos
print(f'Uau, voce alcancou a velocidade de {velo:.2f} m/s')
#13
num=int(input("Digite um numero entre 1 e 100: "))
if 1<=num<=100:
    print(f'O numero {num} e interessante. ')
else:
    print("Um numero entre 1 e 100, por favor.")
#14
n1=input("")
n1_int=int(n)
n2=input("")
n2_int=int(n)
if n1==n2:
    print("Numeros iguais!")
else:
    print("Numeros diferentes!")
#15
letra=input("Digite uma letra: ")
if (letra=="a" or letra=="e" or letra=="i" or letra == "o" or letra == "u"):
    print("Essa letra e uma vogal.")
else:
    print("Essa letra e uma consoante.")
#16
n1=input("")
n1_int=int(n)
n2=input("")
n2_int=int(n)
if n1_int<n2_int:
    print(f"O menor numero e: {n1}")
else:
    print(f"O menor numero e: {n2}")
#17
a,b,c=map(int,input("Me diga os valores de cada lado desse triangulo: ")).split()
if a==b and b==c:
    print("Isso e um triangulo equilatero")
elif a!=b and b!=c:
    print("Isso e um triangulo escaleno")
else:
    print("Isso e um triangulo isosceles")
#18
ope=input("Qual operacao voce quer usar?: + - / *")
v1=int(input("Primeiro valor: "))
v2=int(input("Segundo valor: "))
if ope =="+":
    print(v1+v2)
elif ope=="-":
    print(v1-v2)
elif ope==("/"):
    print(v1/v2)
elif ope==("*"):
    print(v1*v2)
else:
    print("Escolha apenas um dos operadores.")
#19
ano=int(input("Digite um ano qualquer: "))
if (ano%4==0 and ano % 100 != 0) or (ano%400 == 0):
    print(f"{ano} e um ano bissexto.")
else:
    print(f"{ano} nao e um ano bissexto.")
#20
num=int(input("Digite um numero: "))
if num % 5 == 0:
    print("Esse numero e multiplo de 5.")
elif num %3 == 0:
    print("Esse numero e multiplo de 3.")
else:
    print("Esse numero nao e multiplo nem de 3 e nem de 5.")
#21
preco=float(input("Digite o valor do produto: "))
desconto= preco*0.1
print(f"Parabens!!! Voce ganhou um desconto de 10%, agora voce so paga {desconto:.2f}R$.")
#22
salario=float(input("Digite seu salario: "))
if salario<=1518:
    print("Voce recebe ate 1 salario minimo.")
else:
    print("Voce recebe mais que 1 salario minimo.")
#23
idade=int(input("Digite sua idade: "))
if idade>=18:
    print("Voce pode dirigir.")
else:
    print("Voce nao pode dirigir.")
#24
n1=input("Digite a primeira nota")
n1_float=float(n)
n2=input("")
n2_float=float(n)
media = n1_float+n2_float/2
print(f"A media entre {n1} e {n2}: {media}")
#25
hora=int(input("Digite a hora atual: "))
if hora<12:
    print("ola, bom dia!")
elif hora<18:
    print("ola, boa tarde!")
elif hora<24:
    print("ola, boa noite")
#26
idade=int(input("Digite sua idade: "))
if idade>=16:
    print("Parabens! Voce tem direito ao voto.")
else:
    print("Infelizmente, voce nao pode votar.")
#27
n=int(input("Digite um numero: "))
if n%2==0:
    print("Esse numero e divisivel por 2")
elif n%3==0:
    print("Esse numero e divisivel por 3 ")
#28
peso=float(input("Digite seu peso: "))
altura=float(input("Digite sua altura: "))
IMC=peso/(altura**2)
print(f"Seu IMC atual e: {IMC}")
#29
n1=int(input("Digite um numero: "))
if n1>1 and all(n1%i!=0 for i in range(2,num)):
    print(f"{num} e primo")
else: 
    print(f"Esse numero nao e primo")
#30
nome=input("Digite seu nome: ")
nota=float(input("Digite sua nota: "))
if nota>=7:
    print(f"Parabens, {nome}, voce passou!")
else: 
    print("Infelizmente voce nao passou...")