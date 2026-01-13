import pandas as pd
import matplotlib.pyplot as plt

# Criar um DataFrame de exemplo
dados = {
    "Nome": ["Aloisio", "Maria", "João", "Ana"],
    "Idade": [30, 25, 40, 35],
    "Altura": [1.75, 1.60, 1.82, 1.70]
}
df = pd.DataFrame(dados)

print("📊 Estatísticas básicas:")
print(df.describe())

# Plotar gráfico de idades
df["Idade"].plot(kind="bar", title="Idades")
plt.show()
