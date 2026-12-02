import numpy as np
from resolucao import df_transacoes

dados = np.array([12, 15, 17, 20, 22, 25, 28, 30, 35, 40])

# Calcular quartis com np.percentile():​

q1 = np.percentile(dados, 25)   # 1º quartil (25% dos dados) -> 17.75​

q2 = np.percentile(dados, 50)   # 2º quartil (Mediana - 50%) -> 23.5​

q3 = np.percentile(dados, 75)   # 3º quartil (75% dos dados) -> 29.5​

print(f"Q1: {q1} | Mediana (Q2): {q2} | Q3: {q3}")

q1_preco = df_transacoes['preco'].quqntile(0.25)

print("o preço de Q1 é:(q1_preco)")
print("o preço de Q2 é:(q2_preco:.2f)")
print("o preço de Q2 é:(q3_preco:.2f)")

print(df_transacoes.describe()) # Exibe por padrão contagem , máx, min, média
print(df_transacoes.query("id_participantes == 101"))
