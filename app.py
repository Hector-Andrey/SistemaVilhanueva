|import streamlit as st

st.title("Media")
nome = st.text_input("Nome do aluno")
n1 = st.number_input("Nota 1", 0.0, 10.0)
n2 = st.number_input("Nota 2", 0.0, 10.0)
n3 = st.number_input("Nota 3", 0.0, 10.0)

if st.button("Calcular media"):
    media = (n1 + n2 + n3) / 3
    st.write("Aluno:", nome)
    st.write(f"Media: {media:.2f}")
    if media >= 7:
        st.success("Aprovado")
    elif media >= 4:
        st.warning("Recuperação")
    else:
        st.error("Reprovado")

import streamlit as st

st.title("Minha aplicação")
n = st.text_input("Digite seu nome:")
if n:
    st.write("Olá,", n)

idade = st.number_input("Digite sua idade:", min_value=0, max_value=120)
curso = st.selectbox(
    "Escolha seu curso:",
    ["Info", "Agri", "Adminis"]
)

if st.button("Exibir dados"):
    st.write("Nome:", nome)
    st.write("Idade:", idade)
    st.write("Curso:", curso)
    if idade < 18:
        st.write("Você é menor de idade")
    else:
        st.write("Você é maior de idade")