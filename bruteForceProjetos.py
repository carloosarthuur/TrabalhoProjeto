import random
import string

def gerar_string(tamanho):
    caracteres = string.ascii_letters.lower()
    return ''.join(random.choices(caracteres, k=tamanho))

def forca_bruta(texto, padrao):
    n = len(texto)
    m = len(padrao)
    ocorrencias = []

    if m > n or m == 0:
        return ocorrencias

    for i in range(n - m + 1):
        j = 0
        while j < m and texto[i + j] == padrao[j]:
            j += 1
        
        if j == m:
            ocorrencias.append(i)
    return ocorrencias

tamanhos = [500, 1000, 1500, 2000, 3000]

print("=== Buscador Força Bruta ===")
print("Escolha o tamanho do texto para a busca:")

for i, tam in enumerate(tamanhos):
        print(f"[{i+1}] {tam} caracteres")

try:
    opcao = int(input("\nOpção (1-5): ")) - 1
    if opcao < 0 or opcao >= len(tamanhos):
        print("Opção inválida.")
        exit()
        
    tamanho_escolhido = tamanhos[opcao]
except ValueError:
    print("Entrada inválida. Digite um número.")
    exit()
    
print(f"\nGerando texto de {tamanho_escolhido} caracteres.")
texto = gerar_string(tamanho_escolhido)

print("\n--- Amostra do Texto Gerado ---")
print(texto[:150] + "...\n" + "-"*31)

padrao = input("Digite o padrão que deseja buscar no texto: ")

resultados = forca_bruta(texto, padrao)

if resultados:
    print(f"O padrão '{padrao}' foi encontrado em {len(resultados)} posição(ões).")
    print(f"Índices exatos: {resultados}")
else:
    print(f"O padrão '{padrao}' não ocorreu no texto gerado.")