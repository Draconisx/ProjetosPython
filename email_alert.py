import yagmail

def enviar_alerta(df, destinatario, email_remetente, senha):
    yag = yagmail.SMTP(email_remetente, senha)
    mensagem = df[df['sugestao'] != "Estoque normal"].to_string()
    yag.send(to=destinatario, subject="Alerta de Desperdício", contents=mensagem)