import streamlit as st
import pandas as pd
from questions import questions
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import io

# --------------------------------------------------
# CONFIGURAÇÃO DA PÁGINA
# --------------------------------------------------

st.set_page_config(page_title="COPSOQ II", layout="centered")

# --------------------------------------------------
# ESTILO VISUAL + LABELS MAIS NÍTIDOS
# --------------------------------------------------

st.markdown("""
<style>

label, .stTextInput label {
    font-weight:700 !important;
    color:#111827 !important;
    font-size:18px !important;
}

.stApp {
    background: linear-gradient(135deg,#eef2ff,#f8fafc);
}

.question-card {
    background:white;
    padding:25px;
    border-radius:18px;
    box-shadow:0 4px 15px rgba(0,0,0,0.08);
    margin-bottom:25px;
    border-left:6px solid #6366f1;
}

.stButton button {
    background:#6366f1;
    color:white;
    font-size:18px;
    border-radius:12px;
    padding:12px 30px;
}

.stButton button:hover {
    background:#4f46e5;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# FUNÇÃO DE ENVIO DE EMAIL + RELATÓRIO AUTOMÁTICO
# --------------------------------------------------

def enviar_email_excel(destinatario, nome_paciente, dataframe):

    meu_email = "teologandofacil@gmail.com"
    minha_senha = "akkd wceq xrrv zkpx"

    respostas = dataframe.drop(columns=["Paciente"]).iloc[0].values
    total = len(respostas)

    contagem = {
        1: list(respostas).count(1),
        2: list(respostas).count(2),
        3: list(respostas).count(3),
        4: list(respostas).count(4),
        5: list(respostas).count(5),
    }

    mais_freq = max(contagem, key=contagem.get)

    if mais_freq <= 2:
        conclusao = "Predomínio de respostas de baixa frequência. Indica baixo risco psicossocial global."
    elif mais_freq == 3:
        conclusao = "Predomínio de respostas intermediárias. Sugere risco psicossocial moderado."
    else:
        conclusao = "Predomínio de respostas frequentes/sempre. Indica elevado risco psicossocial e recomenda avaliação clínica aprofundada."

    buffer = io.BytesIO()
    dataframe.to_excel(buffer, index=False, engine="openpyxl")
    buffer.seek(0)

    msg = MIMEMultipart()
    msg['From'] = meu_email
    msg['To'] = destinatario
    msg['Subject'] = f"Relatório COPSOQ II — {nome_paciente}"

    corpo = f"""
RELATÓRIO AUTOMÁTICO — COPSOQ II

Paciente: {nome_paciente}

Foram respondidas {total} questões.

Distribuição das respostas:

1 - Nunca/quase nunca: {contagem[1]}
2 - Raramente: {contagem[2]}
3 - Às vezes: {contagem[3]}
4 - Frequentemente: {contagem[4]}
5 - Sempre: {contagem[5]}

CONCLUSÃO:
{conclusao}

Observação:
Este resultado é quantitativo e não substitui avaliação clínica profissional.
"""

    msg.attach(MIMEText(corpo, 'plain'))

    part = MIMEBase('application', 'octet-stream')
    part.set_payload(buffer.read())
    encoders.encode_base64(part)
    part.add_header(
        'Content-Disposition',
        f'attachment; filename="{nome_paciente}.xlsx"'
    )
    msg.attach(part)

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login(meu_email, minha_senha)
    server.sendmail(meu_email, destinatario, msg.as_string())
    server.quit()

# --------------------------------------------------
# TÍTULO
# --------------------------------------------------

st.title("📋 Questionário COPSOQ II")
st.write("Responda com atenção cada pergunta abaixo.")

nome_paciente = st.text_input("Nome do paciente")
email_destino = st.text_input("Email do psicólogo (destinatário)")

escala = {
    1: "Nunca/quase nunca",
    2: "Raramente",
    3: "Às vezes",
    4: "Frequentemente",
    5: "Sempre"
}

respostas = {}

for i, pergunta in enumerate(questions, start=1):

    st.markdown('<div class="question-card">', unsafe_allow_html=True)

    respostas[f"Q{i}"] = st.radio(
        f"{i}. {pergunta}",
        options=list(escala.keys()),
        format_func=lambda x: f"{x} — {escala[x]}",
        key=i
    )

    st.markdown("</div>", unsafe_allow_html=True)

if st.button("Enviar questionário"):

    if not nome_paciente or not email_destino:
        st.warning("Preencha todos os campos.")
        st.stop()

    if None in respostas.values():
        st.warning("Responda todas as perguntas.")
        st.stop()

    df = pd.DataFrame([respostas])
    df.insert(0, "Paciente", nome_paciente)

    try:
        enviar_email_excel(email_destino, nome_paciente, df)
        st.success("Questionário enviado com sucesso!")
    except Exception as e:
        st.error(f"Erro ao enviar: {e}")