# Simulação de uma fila de suporte
chamados = [
    ("Wi-Fi desconecta", "open"),
    ("Troca de teclado", "closed"),
    ("Impressora sem papel", "open"),
]

abertos = 0
for assunto, status in chamados:
    if status == "open":
        print(assunto)
        abertos += 1

print("Total em aberto", abertos)
