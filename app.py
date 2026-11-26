import streamlit as st
import banco

st.title("HotFrut")
st.write("cadastro de produtos")

with st.form("cadastro", clear_on_submit=True):
    nome = st.text_input("Nome do produto")
    categoria = st.selectbox("Categoria", ["Frutas", "Verduras", "Legumes"])
    preco = st.number_input("Preço R$", min_value=0.0, step=0.50)
    enviar = st.form_submit_button("Cadastrar")

    ## VERIFICAÇÃO DE ERRO
    if enviar:
        if nome == "":
            st.warning("O nome do produto é obrigatório")
        else:
            banco.cadastrar(nome, categoria, preco)
            st.success(f"Produto {nome} cadastrado com sucesso!")