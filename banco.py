import datetime

def parse_valor(txt: str) -> float:
    t = txt.strip().replace('R$', '').replace(' ', '')
    if ',' in t and '.' in t:
        t = t.replace('.', '').replace(',', '.')
    else:
        t = t.replace(',', '.')
    return float(t)

def brl(valor: float) -> str:
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def resetar_contadores(transacoes_dia):
    hoje = datetime.date.today()
    if transacoes_dia['data'] != hoje:
        transacoes_dia['data'] = hoje
        transacoes_dia['saques'] = 0
        transacoes_dia['depositos'] = 0

def saque(valor, saldo, limite_valor, historico, transacoes_dia):
    resetar_contadores(transacoes_dia)
    if transacoes_dia['saques'] >= 10:
        return "Limite diário de 10 saques atingido.", saldo
    if valor <= 0:
        return "Valor de saque deve ser positivo.", saldo
    if valor > saldo:
        return "Saldo insuficiente.", saldo
    if valor > limite_valor:
        return f"Valor do saque excede o limite permitido ({brl(limite_valor)}).", saldo

    saldo -= valor
    transacoes_dia['saques'] += 1
    agora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    historico.append(f"Saque de {brl(valor)} em {agora}. Saldo: {brl(saldo)}")
    return f"Saque realizado com sucesso. Saldo restante: {brl(saldo)}. Saques hoje: {transacoes_dia['saques']}/10", saldo

def deposito(valor, saldo, historico, transacoes_dia):
    resetar_contadores(transacoes_dia)
    if transacoes_dia['depositos'] >= 10:
        return "Limite diário de 10 depósitos atingido.", saldo
    if valor <= 0:
        return "Valor de depósito deve ser positivo.", saldo

    saldo += valor
    transacoes_dia['depositos'] += 1
    agora = datetime.datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    historico.append(f"Depósito de {brl(valor)} em {agora}. Saldo: {brl(saldo)}")
    return f"Depósito realizado com sucesso. Saldo atual: {brl(saldo)}. Depósitos hoje: {transacoes_dia['depositos']}/10", saldo

def extrato(saldo, historico):
    historico_str = "\n".join(historico) if historico else "Nenhuma transação realizada."
    return f"Saldo atual: {brl(saldo)}\nHistórico de transações:\n{historico_str}"

# --- Estado inicial ---
saldo = 1800.00
limite_valor = 500.00
historico = []
transacoes_dia = {"data": datetime.date.today(), "saques": 0, "depositos": 0}

while True:
    print("\nMenu:")
    print("1. Saque")
    print("2. Depósito")
    print("3. Extrato")
    print("4. Sair")
    
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        texto = input("Digite o valor do saque: ").strip()
        try:
            valor_saque = parse_valor(texto)
        except ValueError:
            print("Valor inválido. Tente novamente (ex.: 356,02).")
            continue

        msg, saldo = saque(valor_saque, saldo, limite_valor, historico, transacoes_dia)
        print(msg)

    elif opcao == "2":
        texto = input("Digite o valor do depósito: ").strip()
        try:
            valor_deposito = parse_valor(texto)
        except ValueError:
            print("Valor inválido. Tente novamente (ex.: 356,02).")
            continue

        msg, saldo = deposito(valor_deposito, saldo, historico, transacoes_dia)
        print(msg)

    elif opcao == "3":
        print("\n" + extrato(saldo, historico))

    elif opcao == "4":
        print("Saindo...")
        break

    else:
        print("Opção inválida. Tente novamente.")
