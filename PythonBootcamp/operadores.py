"""# Operadores básicos
print(1 + 1)  # Soma
print(1 - 1)  # Subtração
print(2 * 2)  # Multiplicação
print(4 / 2)  # Divisão
print(5 // 2)  # Divisão inteira
print(5 % 2)  # Resto da divisão
print(2 ** 3)  # Potência
print(2 + 3 * 5)  # Ordem de precedência
print((2 + 3) * 5)  # Alterando a ordem de precedência
print(1 + 2 == 3)  # Igualdade
print(1 + 2 != 3)  # Diferença
print(2 > 1)  # Maior que
print(1 < 2)  # Menor que
print(2 >= 2)  # Maior ou igual a
print(2 <= 1)  # Menor ou igual a
print(True and False)  # E
print(True or False)  # Ou
print(not True)  # Negação
print(not False)  # Negação
print(1 < 2 and 2 < 3)  # E com expressões
print(1 < 2 or 2 > 3)  # Ou com expressões
print(not (1 < 2))  # Negação com expressões
print(1 + 2 * 3 == 7 and not (1 > 2))  # Combinação de operadores
print(1 + 2 * 3 == 9 or not (1 > 2))  # Combinação de operadores
print(1 + 2 * 3 == 9 or not (1 < 2))  # Combinação de operadores
print(1 + 2 * 3 == 7 and not (1 < 2))  # Combinação de operadores
print(1 + 2 * 3 == 7 or not (1 < 2))  # Combinação de operadores"""

# Entrada de dados
saldo = float(input("Digite seu saldo: "))
senha = input("Digite a senha da conta: ")

# Verifica se o saldo é positivo
print(saldo >= 0)

# Subtrai 10 do saldo
i = 10
saldo -= i

# Verifica a senha antes de mostrar o saldo final
if senha == "102030":
    print(f"Saldo final: {saldo}")
else:
    print("Senha incorreta. Não é possível mostrar o saldo final.")
