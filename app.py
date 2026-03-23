import streamlit as st
import qrcode
import io
from datetime import datetime

def main():
    st.set_page_config(
        page_title="Gerador de QR Code", 
        page_icon=":qrcode:", 
        layout="centered"
    )

    st.title("Gerador de QR Code com Streamlit")

    # Pega valor da query string para inicializar o session state, caso não exista
    if "qr_valor" not in st.session_state:
        st.session_state["qr_valor"] = st.query_params.get("valor", "https://google.com")

    # Input do usuário com session_state gerenciando o valor (key)
    valor = st.text_input("Insira URL ou texto", key="qr_valor")

    # Atualiza a URL da aplicação com o valor atual
    if valor:
        st.query_params["valor"] = valor
    elif "valor" in st.query_params:
        del st.query_params["valor"]

    if valor:
        # Gerar QR Code
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(valor)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")

        # Criar colunas para centralizar
        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:
            # Plotar imagem
            st.image(img.get_image(), width="stretch")

            # Download
            buf = io.BytesIO()
            img.save(buf, format="PNG")
            date = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            st.download_button(
                "Baixar QR Code", 
                buf.getvalue(), 
                f"qrcode_{date}.png", 
                "image/png", 
                icon=":material/download:",
                width="stretch"
            )

    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center;'>
            Desenvolvido por <a href='https://betoschneider.com' target='_blank'>betoschneider.com</a> | 
            Disponível no <a href='https://github.com/betoschneider/qr-code-streamlit' target='_blank'>GitHub</a>
        </div>
        """, 
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()
    