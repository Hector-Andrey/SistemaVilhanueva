import streamlit as st

# 1. Título alterado conforme solicitado
st.title("Meu Site Pessoal")
st.write("Bem-vindo à minha primeira página Web!")

# Seção Sobre mim (personalize com seus dados)
st.header("Sobre mim")
st.write("Meu nome é Hector.")
st.write("Sou estudante de Informática.")
st.write("Gosto de tecnologia e programação.")

# 2 e 3. Nova seção "Meus Hobbies" com três atividades
st.header("Meus Hobbies")
st.write("- Ver vifeos no youtube")
st.write("- Jogar videogame")
st.write("- ler manhwa")

# Seção Minha imagem (lembre-se de ter o arquivo foto.png na mesma pasta)
st.header("Minha imagem")
st.image("cs.jpg", width=250)

# Seção Interatividade
st.header("Interatividade")
nome = st.text_input("Qual é o seu nome?")
if nome:
    st.write("Olá,", nome)

# 4 e 5. Campo de idade e botão de verificação
idade = st.number_input("Digite sua idade:", min_value=0, max_value=120)
if st.button("Verificar idade"):
    if idade >= 18:
        st.success("Você é maior de idade!")
    else:
        st.warning("Você é menor de idade!")

# Seção Entre em contato
st.header("Entre em contato")
mensagem = st.text_area("Digite sua mensagem:")
if st.button("Enviar mensagem"):
    if mensagem:
        st.success("Mensagem registrada na página!")
        st.write("Mensagem:", mensagem)
    else:
        st.warning("Digite uma mensagem antes de enviar.")