# ==============================================================
# Projeto: Limpeza e Transformação de Dados em Python
# Autor: Diana Bica
# Objetivo: Aplicar técnicas básicas de estatística e transformação
#           a um ficheiro CSV utilizando a biblioteca pandas.
# ==============================================================

# Importação das bibliotecas necessárias
import pandas as pd

# ==============================================================
# 1) Importar os dados
# ==============================================================

# Lê o ficheiro CSV com os dados 
df = pd.read_csv("dados_limpeza_transformação.csv")

# Mostra as 5 primeiras linhas para confirmar a leitura correta
print("Pré-visualização dos dados:")
print(df.head())
print("\n=================================================\n")

# ==============================================================
# 2) Estatísticas básicas
# ==============================================================

# Média da coluna Idade
media_idade = df["Idade"].mean()
print(f"Média da Idade: {media_idade:.2f}")

# Mediana da coluna Salario
mediana_salario = df["Salario"].median()
print(f"Mediana do Salário: {mediana_salario:.2f}")

# Moda da coluna Departamento 
moda_departamento = df["Departamento"].mode()[0]
print(f"Departamento mais comum: {moda_departamento}")

# ==============================================================
# 3) Limpeza de Dados
# ==============================================================

# Verificar valores nulos
print("\nValores nulos por coluna:")
print(df.isnull().sum())

# Preencher valores nulos na coluna 'Idade' com a média
df["Idade"].fillna(media_idade, inplace=True)

# Preencher valores nulos na coluna 'Salario' com a mediana
df["Salario"].fillna(mediana_salario, inplace=True)

# Preencher valores nulos na coluna 'Departamento' com a moda
df["Departamento"].fillna(moda_departamento, inplace=True)

print("\nApós preenchimento dos nulos:")
print(df.isnull().sum())

# ==============================================================
# 4) Transformações
# ==============================================================

# Criar uma nova coluna com a idade em faixas etárias
def faixa_etaria(idade):
    if idade < 18:
        return "Menor"
    elif idade < 30:
        return "Jovem Adulto"
    elif idade < 60:
        return "Adulto"
    else:
        return "Idoso"

df["Faixa_Etária"] = df["Idade"].apply(faixa_etaria)

# Normalizar salários (exemplo: salário dividido pelo valor máximo)
df["Salario_Normalizado"] = df["Salario"] / df["Salario"].max()

# ==============================================================
# 5) Agrupamentos e Estatísticas
# ==============================================================

# Salário médio por departamento
salario_departamento = df.groupby("Departamento")["Salario"].mean()
print("\nSalário médio por Departamento:")
print(salario_departamento)

# Idade média por faixa etária
idade_faixa = df.groupby("Faixa_Etária")["Idade"].mean()
print("\nIdade média por Faixa Etária:")
print(idade_faixa)

# ==============================================================
# 6) Exportar resultados
# ==============================================================

# Guardar o dataset limpo e transformado para um novo CSV
df.to_csv("dados_tratados.csv", index=False)
print("\nFicheiro 'dados_tratados.csv' criado com sucesso!")

# ============================================================== 
# FIM DO SCRIPT
# ==============================================================



