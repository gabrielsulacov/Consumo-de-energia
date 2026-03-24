# === Calculadora de Consumo Elétrico Inteligente ===

# Exibe título do programa
print("=== Calculadora de Consumo Elétrico ===")

# Solicita o nome do aparelho ao usuário
nome_aparelho = input("Digite o nome do aparelho: ")

try:
    # Solicita a potência do aparelho em watts (W)
    potencia = float(input("Digite a potência do aparelho (em watts): "))
    
    # Solicita o tempo médio de uso diário em horas
    horas_dia = float(input("Digite o tempo médio de uso diário (em horas): "))
    
    # Solicita o custo do kWh (valor da energia elétrica)
    custo_kwh = float(input("Digite o custo do kWh (ex: 0.75): "))
    
except ValueError:
    # Caso o usuário digite algo que não seja número
    print("Erro: Digite apenas números válidos.")
    exit()  # Encerra o programa

# Verifica se os valores são válidos (maiores que zero)
if potencia <= 0 or horas_dia <= 0 or custo_kwh <= 0:
    print("Erro: Os valores devem ser maiores que zero.")
    exit()  # Encerra o programa

# Calcula o consumo mensal em kWh
# Fórmula: (potência * horas por dia * 30 dias) / 1000
consumo_mensal = (potencia * horas_dia * 30) / 1000

# Calcula o custo estimado com base no valor do kWh
custo_estimado = consumo_mensal * custo_kwh

# Exibe os resultados para o usuário
print("\n=== Resultados ===")
print(f"Aparelho: {nome_aparelho}")
print(f"Consumo estimado: {consumo_mensal:.2f} kWh/mês")
print(f"Custo estimado: R$ {custo_estimado:.2f}/mês")