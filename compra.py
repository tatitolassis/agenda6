# Entrada de dados
valor = float(input("Digite o valor da compra: "))

# Verificação das condições
if valor <= 100:
    print("Pagamento em 1 vez (à vista).")
    p = valor
elif valor <= 200:
    print("Pagamento em 2 vezes.")
    p = valor/2
else:
    print("Pagamento em 3 vezes.")
    p = valor/3
# Exibição do valor de cada parcela
print("O valor de cada parcela é: R$ ", p)
