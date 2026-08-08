import matplotlib.pyplot as plt

mes = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago"]

vendas = [300, 320, 310, 150, 140, 145, 400, 420]

clientes = [50, 52, 49, 20, 18, 19, 70, 75]

plt.plot(mes, vendas, marker="o", label="Vendas")
plt.plot(mes, clientes, marker="s", label="Clientes")

plt.title("AnáliseTechNova : Clientes vs Vendas")
plt.xlabel("Meses")
plt.ylabel("Valores")

plt.legend()
plt.grid(True)
plt.savefig('AnáliseTechNova.png')
plt.show()