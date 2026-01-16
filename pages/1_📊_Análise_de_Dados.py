import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("📊 Análise de Dados")
st.write("---")

# Carregar dados
@st.cache_data
def load_data():
    df = pd.read_csv("titanic.csv")
    return df

df = load_data()

# Informações gerais
st.subheader("Visão Geral")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total de Passageiros", len(df))
with col2:
    st.metric("Sobreviventes", df["Survived"].sum())
with col3:
    st.metric("Não sobreviventes", len(df) - df["Survived"].sum())
with col4:
    st.metric("Taxa de Sobrevivência", f"{df["Survived"].mean():.1%}")

st.write("---")

# Amostra dos Dados
st.subheader("Amostra dos Dados")
st.dataframe(df.head(10), hide_index=True)

st.write("---")

# Gráficos
st.subheader("Visualizações")

col1, col2 = st.columns(2)

sns.set_theme()

with col1:
    st.write("Sobrevivência por Gênero")
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.countplot(df,
                  x="Sex",
                  hue="Survived",
                  ax=ax,
                  palette="Set1")
    ax.set_xlabel("Gênero")
    ax.set_ylabel("Quantidade")
    ax.legend(title="Sobreviveu?",
              labels=["Não", "Sim"])
    st.pyplot(fig)
    
with col2:
    st.write("Sobrevivência por Classe")
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.countplot(df,
                  x="Pclass",
                  hue="Survived",
                  ax=ax,
                  palette="Set1")
    ax.set_xlabel("Classe")
    ax.set_ylabel("Quantidade")
    ax.legend(title="Sobreviveu?",
              labels=["Não", "Sim"])
    st.pyplot(fig)