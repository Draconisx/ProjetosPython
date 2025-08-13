from datetime import datetime, timedelta

def gerar_sugestao(row, limite_validade, limite_excesso):
    if row['data_validade'] <= limite_validade:
        return "Doar ou colocar em promoção"
    elif row['quantidade'] > limite_excesso:
        return "Reduzir compra ou criar promoção"
    else:
        return "Estoque normal"

def prioridade(row, limite_validade, limite_excesso):
    if row['data_validade'] <= limite_validade:
        return "Alta"
    elif row['quantidade'] > limite_excesso:
        return "Média"
    else:
        return "Baixa"