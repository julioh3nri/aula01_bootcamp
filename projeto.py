CONSTANTE_BONUS = 1000

usuario_nome = input("Digite o seu nome: ")

usuario_salario = float(input("Digite o seu salario: "))

usuario_bonus = float(input("Digite o seu bonus: "))

valor_do_bonus = CONSTANTE_BONUS + usuario_salario * usuario_bonus

print(f"O usuario {usuario_nome} possui o bonus de Julk{valor_do_bonus}")