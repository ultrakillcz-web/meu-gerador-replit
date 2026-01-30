import streamlit as st
import random

# --- 1. CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(
    page_title="Replit Agent Master",
    layout="centered",
    page_icon="⚡"
)

# --- 2. ESTILO VISUAL (VIBE CODING / DARK MODE) ---
st.markdown("""
    <style>
    /* Força o tema escuro base */
    .stApp {
        background-color: #0e1117;
        color: #ffffff;
    }
    
    /* Título Gradient (50% menor que o padrão) */
    h1 {
        text-align: center;
        font-size: 1.8rem !important;
        font-weight: 700;
        background: -webkit-linear-gradient(45deg, #00C4CC, #7D5FFF); /* Cores Replit (Cyan/Roxo) */
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1.5rem;
        padding-top: 1rem;
    }

    /* Caixa de Explicação (Azul/Roxo) */
    .info-box {
        background-color: #1c1f26;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #7D5FFF;
        margin-bottom: 15px;
        font-size: 0.95rem;
    }

    /* Caixa de Ideias (Amarelo/Laranja) */
    .idea-box {
        background-color: #26231c;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #F2C94C;
        margin-bottom: 15px;
        font-size: 0.95rem;
    }

    /* Centralização */
    .centered-text { text-align: center; color: #666; font-size: 0.8rem; }
    
    /* Ajuste de Padding */
    .block-container { padding-top: 2rem; }
    </style>
""", unsafe_allow_html=True)

# --- 3. DADOS DO ECOSSISTEMA REPLIT (Sua Lógica) ---
REPLIT_MODES = {
    "Replit Agent (Builder) 🤖": {
        "desc": "Cria apps completos conversando com o Agente. O foco é especificar a stack para evitar alucinações.",
        "instruction": "Atue como Replit Agent Expert. Use 'Natural Language Programming'. Especifique a stack completa. DICA: Peça para configurar 'replit.nix' se usar pacotes de sistema.",
        "tools_list": [
            "Stack Padrão (React + Node.js + Replit DB)",
            "Python Data App (Streamlit + Pandas)",
            "Modern Web (Next.js + Tailwind + Shadcn)",
            "Backend API (FastAPI + PostgreSQL)",
            "Simple Static (HTML/JS - sem backend)"
        ],
        "examples": [
            "Crie um Clone do Trello com login de usuário e persistência no Replit DB.",
            "Desenvolva um SaaS de finanças que importa CSV e gera gráficos com Plotly.",
            "Crie um app de Chat em Tempo Real usando Socket.io e Node.js.",
            "Gere uma Landing Page moderna com animações CSS e formulário de contato."
        ]
    },
    "Replit Mobile (Expo/React Native) 📱": {
        "desc": "Cria apps nativos para iOS/Android. O preview é feito via QR Code no app 'Expo Go'.",
        "instruction": "Atue como Mobile Developer (Expo). OBRIGATÓRIO: Use a estrutura 'Expo Router'. Evite bibliotecas que exijam 'eject'.",
        "tools_list": [
            "App de Produtividade (To-Do / Notas)",
            "App Social (Feed + Perfil + Câmera)",
            "App de E-commerce (Lista + Carrinho)",
            "App Utilitário (Calculadora / Conversor)",
            "Game 2D Simples (React Native Skia)"
        ],
        "examples": [
            "Crie um app de Lista de Compras que salva os dados no celular (AsyncStorage).",
            "App de Rede Social onde posso postar fotos da câmera (use Expo Camera).",
            "App de Academia para rastrear treinos com cronômetro integrado.",
            "Clone do Instagram simples com feed infinito."
        ]
    },
    "Backend & Database (Postgres) 🗄️": {
        "desc": "Foco em Banco de Dados (Neon/Postgres) e APIs. Ideal para sistemas robustos e persistência.",
        "instruction": "Atue como Backend Architect. Use a variável de ambiente 'DATABASE_URL'. Use SQLAlchemy (Python) ou Prisma (Node.js).",
        "tools_list": [
            "FastAPI + SQLAlchemy + Postgres",
            "Express.js + Prisma + Postgres",
            "Django (Full Battery) + Postgres",
            "Flask Minimal API",
            "Go (Golang) API Server"
        ],
        "examples": [
            "API REST para gerenciamento de usuários e permissões (JWT Auth).",
            "Backend para um E-commerce com tabelas de Produtos, Pedidos e Clientes.",
            "Sistema de Agendamento com verificação de conflito de horários no banco.",
            "Bot que salva logs de conversas no banco de dados estruturado."
        ]
    },
    "Deploy & Autoscale ☁️": {
        "desc": "Prepara o app para produção. Configura escala automática, domínios e infraestrutura.",
        "instruction": "Atue como DevOps Engineer. Configure o arquivo '.replit' com o comando 'run'. Explique como usar 'Deployments' > 'Autoscale'.",
        "tools_list": [
            "Autoscale (Web Apps / APIs)",
            "Static Deployment (Sites HTML simples)",
            "Reserved VM (Bots que nunca dormem)",
            "Scheduled Jobs (Cron / Tarefas agendadas)",
            "Custom Domain (Configuração DNS)"
        ],
        "examples": [
            "Prepare este app Next.js para aguentar 10.000 acessos (Autoscale).",
            "Configure um Bot de Discord para rodar 24/7 sem cair (Reserved VM).",
            "Deploy de um site estático de portfólio (Static Site).",
            "Script que roda todo dia às 8h da manhã para enviar email (Scheduled)."
        ]
    },
    "Bots & Automation 🦾": {
        "desc": "Bots de Discord, Telegram, WhatsApp e Scraping. Automação pura.",
        "instruction": "Atue como Automation Specialist. OBRIGATÓRIO: Use 'Replit Secrets' para tokens (NUNCA hardcode). Configure 'Keep-Alive'.",
        "tools_list": [
            "Discord Bot (discord.py / discord.js)",
            "Telegram Bot (python-telegram-bot)",
            "Web Scraper (Selenium/Playwright)",
            "Slack App Integration",
            "Twitter/X Auto-poster"
        ],
        "examples": [
            "Bot de Discord que toca música e modera chat.",
            "Bot de Telegram que consulta o preço do Dólar e avisa se mudar.",
            "Scraper que entra no site da Amazon e monitora preço de iPhone.",
            "Automação que lê emails e salva anexos no Google Drive."
        ]
    }
}

# --- 4. LÓGICA DE ESTADO ---
if 'last_mode' not in st.session_state:
    st.session_state.last_mode = None
if 'current_idea' not in st.session_state:
    st.session_state.current_idea = ""

# --- 5. INTERFACE DO USUÁRIO ---

# Cabeçalho
st.markdown("<h1>Replit Agent Master<br><span style='font-size: 0.9rem; color: #888; font-weight: 400;'>VIBE CODING EDITION v1.0</span></h1>", unsafe_allow_html=True)

# Seleção do Modo
selected_mode_key = st.selectbox(
    "Selecione o Modo de Criação:",
    options=list(REPLIT_MODES.keys())
)
mode_data = REPLIT_MODES[selected_mode_key]

# Lógica de Atualização Automática da Ideia ao trocar de modo
if st.session_state.last_mode != selected_mode_key:
    st.session_state.current_idea = random.choice(mode_data['examples'])
    st.session_state.last_mode = selected_mode_key

# Caixa de Informação (👉🏻)
st.markdown(f"""
    <div class="info-box">
        <strong>👉🏻 Sobre este modo:</strong><br>
        {mode_data['desc']}
    </div>
""", unsafe_allow_html=True)

# Seleção da Stack Técnica
selected_stack = st.selectbox("Escolha a Stack / Tecnologia:", mode_data['tools_list'])

# Área de Ideias (💡) e Botão
col1, col2 = st.columns([0.75, 0.25])
with col1:
     st.markdown(f"""
        <div class="idea-box">
            <strong>💡 Exemplo de Prompt:</strong><br>
            {st.session_state.current_idea}
        </div>
    """, unsafe_allow_html=True)
with col2:
    st.write("") # Espaçamento
    if st.button("Sortear\nIdeia", use_container_width=True):
        st.session_state.current_idea = random.choice(mode_data['examples'])
        st.rerun()

# Entrada de Contexto do Usuário
user_context = st.text_area(
    "Descreva sua ideia ou cole o exemplo acima:", 
    value=st.session_state.current_idea,
    height=100
)

# Nível de Detalhe
complexity = st.radio("Nível de Engenharia:", ["Vibe Coding (Rápido)", "Deep Specification (Técnico)"], horizontal=True)

# --- 6. GERAÇÃO DO PROMPT ---
if st.button("⚡ GERAR PROMPT REPLIT", type="primary", use_container_width=True):
    
    thinking_add_on = ""
    if complexity == "Deep Specification (Técnico)":
        thinking_add_on = "\n- Planeje explicitamente a estrutura de arquivos e dependências (replit.nix e pyproject.toml/package.json) antes de codar."

    final_prompt = f"""### CONTEXTO: REPLIT {selected_mode_key.upper()}
Atue como um Especialista Sênior nesta tecnologia.

### OBJETIVO
Criar a seguinte aplicação:
"{user_context}"

### STACK DEFINIDA
{selected_stack}

### REGRAS DE OURO (REPLIT ENVIRONMENT)
1. Use 'Replit Secrets' para qualquer credencial ou API Key.
2. Se for web, garanta que o servidor ouça na porta 0.0.0.0.
3. Utilize o 'Replit DB' ou Postgres gerenciado se precisar de persistência.{thinking_add_on}

### PERFIL DO AGENTE
{mode_data['instruction']}

### AÇÃO IMEDIATA
Comece o desenvolvimento agora.
"""

    st.markdown("### 🧬 Prompt Gerado (Copie e Cole no Agent):")
    st.code(final_prompt, language="markdown")
    st.caption("Dica: No Replit Agent, cole isso e aperte 'Create'. Se ele parar, diga 'Continue'.")

st.markdown("---")
st.markdown("<div class='centered-text'>GLM-4.7 • Replit Edition • 2026</div>", unsafe_allow_html=True)

