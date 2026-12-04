import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")
print(df.to_string())

X = len("Bianca-Ana-Maria")  # 16 (numarul de litere din prenume, inclusiv cratime)
Y = len("Mihart")            # 6  (numarul de litere din numele de familie)

# Graficul 1: Toate valorile pentru coloanele Durata, Puls, MaxPuls, Calorii
cols_g1 = ["Durata", "Puls", "MaxPuls", "Calorii"]
plt.figure(figsize=(10, 5))
for col in cols_g1:
    if col in df.columns:
        plt.plot(df.index, df[col], label=col)

plt.title("Graficul 1 - Toate Valorile")
plt.xlabel("Index")
plt.ylabel("Valoare")
plt.legend()
plt.grid(True)
plt.show()

# Graficul 2: Primele X=16 valori pentru coloanele Durata, Puls, Calorii
cols_g2 = ["Durata", "Puls", "Calorii"]
df_primele_X = df[cols_g2].head(X)
plt.figure(figsize=(10, 5))
for col in df_primele_X.columns:
    plt.plot(df_primele_X.index, df_primele_X[col], label=col)

plt.title(f"Graficul 2 - Primele {X} Valori")
plt.xlabel("Index")
plt.ylabel("Valoare")
plt.legend()
plt.grid(True)
plt.show()

# Graficul 3: Ultimele Y=6 valori pentru Durata si Puls
# Deoarece X = 16 => X % 6 == 4 => culori: oranj si albastru, marker: punct ('.')
df_ultimele_Y = df[["Durata", "Puls"]].tail(Y)
plt.figure(figsize=(10, 5))
plt.plot(
    df_ultimele_Y.index,
    df_ultimele_Y["Durata"],
    color="orange",
    marker=".",
    label="Durata",
)
plt.plot(
    df_ultimele_Y.index,
    df_ultimele_Y["Puls"],
    color="blue",
    marker=".",
    label="Puls",
)

plt.title(f"Graficul 3 - Ultimele {Y} Valori")
plt.xlabel("Index")
plt.ylabel("Valoare")
plt.legend()
plt.grid(True)
plt.show()
