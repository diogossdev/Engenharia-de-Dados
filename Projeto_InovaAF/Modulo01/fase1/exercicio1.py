# Criando a função
def normalizar_nome_sql(nome_arquivo: str) -> str:
    nome_arquivo = nome_arquivo.strip().casefold().removesuffix(".sql").replace("-", "_")
    return nome_arquivo

# Código principal

entradas = [" Script_Vendas.sql ", "Relatorio-Mensal.SQL", "clientes.sql.bak"]
# Saída esperada: "script_vendas", "relatorio_mensal", "clientes.sql.bak"

for arquivo in entradas:
    print(normalizar_nome_sql(arquivo))
