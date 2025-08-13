import pandas as pd
from sqlalchemy import create_engine

def salvar_no_banco(df, nome_tabela="produtos"):
    engine = create_engine('sqlite:///estoque.db')
    df.to_sql(nome_tabela, con=engine, if_exists='replace', index=False)