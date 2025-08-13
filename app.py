import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from utils import gerar_sugestao, prioridade
from db import salvar_no_banco
from email_alert import enviar_alerta
from visualizations import grafico_sugestoes, grafico_prioridade

st.set_page_config(page_title="Monitor de Desperdício", layout="wide")
st.title("🛒 Monitor de Desperdício Alimentar")

uploaded_file = st.file_uploader("📤 Carregue o arquivo de estoque (.csv)", type="csv")
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    df['data_validade'] = pd.to_datetime(df['data_validade'])

    hoje = datetime.today()
    limite_validade = hoje + timedelta(days=5)
    limite_excesso = st.slider("🔧 Limite de excesso de estoque", 50, 500, 100)

    df['sugestao'] = df.apply(lambda row: gerar_sugestao(row, limite_validade, limite_excesso), axis=1)
    df['prioridade'] = df.apply(lambda row: prioridade(row, limite_validade, limite_excesso), axis=1)

    st.subheader("📋 Relatório de Produtos")
    st.dataframe(df[['produto', 'categoria', 'quantidade', 'data_validade', 'sugestao', 'prioridade']])

    st.subheader("📊 Visualizações")
    grafico_sugestoes(df)
    grafico_prioridade(df)

    if st.button("💾 Salvar no Banco de Dados"):
        salvar_no_banco(df)
        st.success("Dados salvos com sucesso!")

    with st.expander("📧 Enviar Alerta por E-mail"):
        email_remetente = st.text_input("Seu e-mail")
        senha = st.text_input("Senha do e-mail", type="password")
        destinatario = st.text_input("Destinatário")
        if st.button("Enviar Alerta"):
            enviar_alerta(df, destinatario, email_remetente, senha)
            st.success("Alerta enviado com sucesso!")