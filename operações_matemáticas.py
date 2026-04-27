a = input("Escolham um número de 1 a 6.\n")
a = int(a)

match a:
	case 1: 
		a = input("Parabéns, você selecionou a operação da Soma!\nAgora escolhe um número\n")
		a = int(a)
		b = input("Escolhe outro\n")
		b = int(b)
		c = a + b
		print("O seu resultado foi", c, "!")
	case 2:
		a = input("Parabéns, você selecionou a operação da Subtração!\nAgora escolhe um número.\n")
		a = int(a)
		b = input("Escolhe outro\n")
		b = int(b)
		c = a - b
		print("O seu resultado foi", c, "!")
	case 3:
		a = input("Parabéns, você selecionou a operação da Multiplicação!\nAgora escolhe um número\n")
		a = int(a)
		b = input("Escolhe outro\n")
		b = int(b)
		c = a * b
		print("O seu resultado foi", c, "!")
	case 4:
		a = input("Parabéns, você selecionou a operação da Divisão!\nAgora escolhe um número\n")
		a = int(a)
		b = input("Escolhe outro\n")
		b = int(b)
		c = a / b
		print("Acho que seu resultado foi", c, ".")
	case 5:
		a = input("Parabéns, você selecionou a operação da Potenciação!\nAgora escolhe um número\n")
		a = int(a)
		b = input("Escolhe outro\n")
		b = int(b)
		c = a ** b
		print("O seu resultado foi", c, "!")
	case 6:
		a = input("Parabéns, você selecionou a operação da Radiciação!11!\nAgora escolhe um número\n")
		a = int(a)
		b = input("Escolhe outro\n")
		b = int(b)
		c = a ** (1/b)
		print("O seu resultado foi", c, "!")
	case _:
		print("ERRO")

input()
