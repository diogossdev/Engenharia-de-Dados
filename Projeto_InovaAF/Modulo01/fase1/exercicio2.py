def gerar_resumo_execucao(etapas: list[str]) -> dict[str, str | int]:
    """Função responsável por resumir logs de um pipelina de dados."""
    total_etapas = len(etapas)
    contagem_status = {"OK": 0, "ERRO": 0}
    log_formatado = []

    for etapa in etapas:
        if "ok" in etapa.casefold():
            contagem_status["OK"] += 1
        else:
            contagem_status["ERRO"] += 1

        log_formatado.append(etapa)

    dicionario_formatado = {
        "total_etapas": total_etapas, 
        "contagem_status": contagem_status, 
        "log_formatado": "\n".join(log_formatado)
    }

    return dicionario_formatado

def main() -> None:
    etapas = [
        " extracao_pg | ok | 450 ",
        "transformacao_arrow | ERRO | 120",
        "carga_s3 | Ok | 300",
    ]

    resumo = gerar_resumo_execucao(etapas)
    print(resumo["log_formatado"])

if __name__ == "__main__":
    main()

##você parou na explicação do código refatorado e boas práticas antes do exercício 3.