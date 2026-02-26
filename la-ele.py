# meu TCC aí ó (me esforcei pra caramba pra fazer)

a = input("\nSalve galerinha do youtubeeeeeee! Hoje eu vim fazer uma interação incrível com vocês:\nSOLICITAR OPERAÇÕES MATEMÁTICAS MISTERIOSAS!!11\n\nEscolham um número de 1 a 6 aí1\n")
a = int(a)

match a:
	case 1: 
		a = input("Parabéns, você selecionou a operação da Soma!11!\nAgora escolhe um número\n")
		a = int(a)
		b = input("Escolhe outro\n")
		b = int(b)
		c = a + b
		print("UAU! O seu resultado foi", c, "!")
	case 2:
		a = input("Parabéns, você selecionou a operação da Subtração!11! Seus professores devem usar bastante essa operação ein HAHAHAHAAH.\nAgora escolhe um número.\n")
		a = int(a)
		b = input("Escolhe outro\n")
		b = int(b)
		c = a - b
		print("CARAMBOLAS!! O seu resultado foi", c, "!")
	case 3:
		a = input("Parabéns, você selecionou a operação da Multiplicação!11! Essa operação é muito boa pra descobrir quantas vezes você vai se ferrar na vida ein.\nAgora escolhe um número\n")
		a = int(a)
		b = input("Escolhe outro\n")
		b = int(b)
		c = a * b
		print("MEU DEUS DO CÉU!!! O seu resultado foi", c, "!")
	case 4:
		a = input("Parabéns, você selecionou a operação da Divisão!11! Provavelmente a operação que eu mais odeio, não aguento mais dividir meus doces com minha irmã, NAMORAL VEI.\nEnfim, escolhe um número\n")
		a = int(a)
		b = input("Escolhe outro\n")
		b = int(b)
		c = a / b
		print("É... Acho que seu resultado foi", c, ".")
	case 5:
		a = input("Parabéns, você selecionou a operação da Potenciação!11! Essa operação é potente ein, cuidado.\nAgora escolhe um número\n")
		a = int(a)
		b = input("Escolhe outro\n")
		b = int(b)
		c = a ** b
		print("CATAPIMBAS! O seu resultado foi", c, "!")
	case 6:
		a = input("Parabéns, você selecionou a operação da Radiciação!11! Essa operação é uma das mais radicais, é a minha favorita.\nAgora escolhe um número\n")
		a = int(a)
		b = input("Escolhe outro\n")
		b = int(b)
		c = a ** (1/b)
		print("CACILDIMIS DO MANILDÔNCIO! O seu resultado foi", c, "!")
	case _:
		print("PANE NO SISTEMA, ALGUÉM ME DESCONFIGUROU\n(parabéns, você CRASHOU o sistema. Agora você tem que fechar o CMD e abrir de novo, boa mlk.)")

input()