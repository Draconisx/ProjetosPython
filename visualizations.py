import plotly.express as px
import streamlit as st

def grafico_sugestoes(df):
    fig = px.histogram(df, x="sugestao", color="categoria", title="Sugestões por Categoria")
    st.plotly_chart(fig)

def grafico_prioridade(df):
    fig = px.pie(df, names="prioridade", title="Distribuição de Prioridades")
    st.plotly_chart(fig)