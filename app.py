import streamlit as st

st.set_page_config(
    page_title="Titanic ML App",
    page_icon="🚢",
    layout="wide"
)

st.title("Titanic ML App")
st.write("---")

st.write("""
## Bem-vindo ao projeto final do Ctrl+Pro!

Este aplicativo utiliza dados reais dos passageiros do Titanic para:

1. **Análise de Dados** - Visualizações sobre os sobreviventes
2. **Previsão de Sobrevivência** - Descubra se você sobreviveria
3. **Gerador de Passageiros** - Teste com pessoas fictícias

### Navegue pelo menu lateral para explorar!
""")

st.write("---")
st.caption("Desenvolvido por Daniel Antunes | Ctrl+Pro")
