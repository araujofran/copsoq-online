<div align="center">

# 🧠 COPSOQ II — Plataforma Digital de Avaliação Psicossocial

### Sistema interativo para aplicação online de questionário psicométrico com envio automático de relatório

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-red)
![Status](https://img.shields.io/badge/status-production_ready-success)
![License](https://img.shields.io/badge/license-Educational-lightgrey)

</div>

---

## 📌 Visão Geral

Aplicação web desenvolvida em **Python + Streamlit** para digitalização do questionário psicossocial **COPSOQ II**, permitindo aplicação remota com geração automática de análise estatística e envio direto ao profissional responsável.

Este projeto demonstra a construção de uma solução real que integra:

* interface interativa
* processamento de dados
* análise automática
* geração de relatórios
* automação de envio

---

## 🎯 Problema Resolvido

Avaliações psicossociais tradicionais exigem:

* aplicação manual
* tabulação manual
* cálculo manual
* interpretação manual

Este sistema automatiza todo o fluxo.

---

## 🚀 Funcionalidades

✔ Interface amigável para pacientes
✔ Validação automática de respostas
✔ Escala padronizada psicométrica
✔ Cálculo estatístico automático
✔ Classificação de risco psicossocial
✔ Geração de relatório textual automático
✔ Exportação Excel estruturado
✔ Envio automático por email

---

## 🧠 Motor Analítico

O sistema calcula:

* total de questões respondidas
* distribuição de frequência de respostas
* predominância estatística
* classificação automática

### Classificação

| Padrão dominante | Interpretação |
| ---------------- | ------------- |
| 1–2              | Baixo risco   |
| 3                | Moderado      |
| 4–5              | Elevado       |

---

## 🖥️ Preview de Execução

```bash
streamlit run relatorio1.py
```

Interface abre automaticamente no navegador.

---

## 🧰 Stack Tecnológica

| Camada        | Tecnologia |
| ------------- | ---------- |
| Interface     | Streamlit  |
| Processamento | Pandas     |
| Relatórios    | OpenPyXL   |
| Envio         | SMTP       |
| Linguagem     | Python     |

---

## 📦 Instalação

```bash
git clone https://github.com/seuusuario/seurepo.git
cd seurepo
pip install -r requirements.txt
streamlit run relatorio1.py
```

---

## 📁 Estrutura do Projeto

```
project/
│
├── relatorio1.py     → aplicação principal
├── questions.py      → banco de perguntas
└── requirements.txt  → dependências
```

---

## 🔐 Segurança

* respostas não são armazenadas localmente
* envio direto ao profissional
* sem persistência de dados sensíveis
* fluxo compatível com boas práticas de privacidade

---

## 🧠 Arquitetura Lógica

```
Paciente → Interface → Processamento → Análise → Relatório → Email → Psicólogo
```

---

## 📊 Caso de Uso Real

Este sistema pode ser utilizado em:

* psicologia organizacional
* avaliação ocupacional
* pesquisa acadêmica
* triagem psicossocial
* monitoramento de bem-estar

---

## 📈 Roadmap

Planejadas evoluções:

* painel profissional
* histórico longitudinal
* login seguro
* banco de dados
* dashboard analítico
* API

---

## 👨‍💻 Autor

**Francisco Ferreira**

Desenvolvedor focado em soluções analíticas, automação e sistemas inteligentes aplicados a dados e avaliação comportamental.

---

## ⭐ Diferenciais Técnicos Demonstrados

Este projeto evidencia domínio em:

* design de aplicações interativas
* automação de processos
* manipulação de dados
* arquitetura modular
* integração de serviços externos
* lógica analítica

---

## 📜 Licença

Uso educacional e profissional permitido mediante atribuição.

---

<div align="center">

**Projeto desenvolvido para modernizar digitalmente avaliações psicossociais.**

</div>
