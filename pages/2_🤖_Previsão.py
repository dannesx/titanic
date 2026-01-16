import streamlit as st
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

st.set_page_config(
  page_title="Previsão de Sobrevivência",
  page_icon="🤖", # WIN + . ->  (Robô)
  layout="wide"
)

st.title("Previsão de Sobrevivência")
st.write("---")

# Carregar e preparar os dados
@st.cache_resource
def train_model():
  df = pd.read_csv("titanic.csv")
  
  le = LabelEncoder()
  df["Sex_encoded"] = le.fit_transform(df["Sex"])
  
  # Features (X)
  X = df[[
    "Pclass",
    "Sex_encoded",
    "Age",
    "Siblings/Spouses Aboard",
    "Parents/Children Aboard",
    "Fare"
  ]]
  
  # Target (y)
  y = df["Survived"]
  
  # Separar Train - Test
  X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.3,
    random_state=42
  )
  
  # Criando o modelo
  model = LogisticRegression(max_iter=1000)
  model.fit(X_train, y_train)
  
  # Calcular a acurácia
  y_pred = model.predict(X_test)
  acc = accuracy_score(y_test, y_pred)
  
  return model, acc, X_train, X_test

model, acc, X_train, X_test = train_model()

# Mostrar acurácia do modelo
st.subheader("Desempenho do Modelo")
col1, col2, col3 = st.columns(3)

with col1:
  st.metric("Acurácia", f"{acc:.1%}")
with col2:
  st.metric("Treino", f"{len(X_train)} amostras")
with col3:
  st.metric("Teste", f"{len(X_test)} amostras")
  
st.write("---")

# Formulário de Previsão
st.subheader("Preencha seus dados")

col1, col2 = st.columns(2)

with col1:
  genero = st.selectbox("Gênero", ["M", "F"])
  idade = st.slider("Idade", 0, 100, 20)
  classe = st.selectbox("Classe do Bilhete", [1, 2, 3])
  
with col2:
  irmaos = st.number_input("Irmãos a bordo", 0, 8, 0)
  pais_filhos = st.number_input("Pais/Filhos a bordo", 0, 8, 0)
  tarifa = st.slider("Valor da Passagem", 50, 500, 100)
  
st.write("---")

if st.button("Prever", use_container_width=True):
  sex_encoded = 1 if genero == "M" else 0
  
  dados = [[
    classe,
    sex_encoded,
    idade,
    irmaos,
    pais_filhos,
    tarifa
  ]]
  
  # Fazer previsão
  previsao = model.predict(dados)[0]
  proba = model.predict_proba(dados)[0]
  
  if previsao == 1:
    st.success(f"Você sobreviveria! Taxa: {proba[1]:.1%}")
  else:
    st.error(f"Você não sobreviveria! Taxa: {proba[1]:.1%}")