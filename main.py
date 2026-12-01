import random
import streamlit as st

st.set_page_config(
    page_title="Jokenpô • Arena Dinâmica",
    page_icon="🎮",
    layout="centered",
)

OPCOES = ["Pedra", "Papel", "Tesoura"]
EMOJIS = {"Pedra": "🪨", "Papel": "📄", "Tesoura": "✂️"}
CORES_OPCAO = {
    "Pedra": ("#38bdf8", "rgba(56, 189, 248, 0.14)"),
    "Papel": ("#a855f7", "rgba(168, 85, 247, 0.14)"),
    "Tesoura": ("#f97316", "rgba(249, 115, 22, 0.14)"),
}
VENCE = {"Pedra": "Tesoura", "Papel": "Pedra", "Tesoura": "Papel"}
VITORIAS_PARA_GANHAR = 3  # melhor de 5

# Estilos CSS personalizados para visual moderno e colorido
st.markdown(
    """
    <style>
        .hero-box {
            background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 50%, #311042 100%);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 18px;
            padding: 22px 24px;
            margin-bottom: 18px;
            color: #f8fafc;
            box-shadow: 0 12px 28px rgba(15, 23, 42, 0.22);
        }
        .hero-badge {
            display: inline-block;
            background: linear-gradient(90deg, #06b6d4, #8b5cf6, #ec4899);
            color: #ffffff;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            padding: 4px 12px;
            border-radius: 999px;
            margin-bottom: 8px;
        }
        .hero-title {
            font-size: 2.1rem;
            font-weight: 800;
            margin: 0 0 6px 0;
            line-height: 1.15;
        }
        .hero-sub {
            color: #cbd5e1;
            margin: 0;
            font-size: 0.98rem;
        }
        .duel-card {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 16px;
            text-align: center;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
        }
        .duel-label {
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #64748b;
            margin-bottom: 6px;
        }
        .duel-emoji {
            font-size: 2.6rem;
            line-height: 1.2;
            margin: 4px 0;
        }
        .duel-choice {
            font-size: 1.05rem;
            font-weight: 700;
            color: #0f172a;
        }
        .banner-vitoria {
            background: linear-gradient(90deg, #10b981, #059669);
            color: #ffffff;
            padding: 14px 18px;
            border-radius: 14px;
            font-weight: 700;
            font-size: 1.05rem;
            margin: 12px 0;
            box-shadow: 0 6px 18px rgba(16, 185, 129, 0.28);
        }
        .banner-derrota {
            background: linear-gradient(90deg, #f43f5e, #e11d48);
            color: #ffffff;
            padding: 14px 18px;
            border-radius: 14px;
            font-weight: 700;
            font-size: 1.05rem;
            margin: 12px 0;
            box-shadow: 0 6px 18px rgba(244, 63, 94, 0.28);
        }
        .banner-empate {
            background: linear-gradient(90deg, #f59e0b, #d97706);
            color: #ffffff;
            padding: 14px 18px;
            border-radius: 14px;
            font-weight: 700;
            font-size: 1.05rem;
            margin: 12px 0;
            box-shadow: 0 6px 18px rgba(245, 158, 11, 0.28);
        }
        .rule-card {
            border-radius: 14px;
            padding: 14px 16px;
            margin-bottom: 10px;
            border-left: 5px solid;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def inicializar_estado():
    if "placar_jogador" not in st.session_state:
        st.session_state.placar_jogador = 0
    if "placar_pc" not in st.session_state:
        st.session_state.placar_pc = 0
    if "empates" not in st.session_state:
        st.session_state.empates = 0
    if "sequencia_vitorias" not in st.session_state:
        st.session_state.sequencia_vitorias = 0
    if "historico" not in st.session_state:
        st.session_state.historico = []
    if "ultima_rodada" not in st.session_state:
        st.session_state.ultima_rodada = None
    if "campeao_anunciado" not in st.session_state:
        st.session_state.campeao_anunciado = False


def reiniciar_partida():
    st.session_state.placar_jogador = 0
    st.session_state.placar_pc = 0
    st.session_state.empates = 0
    st.session_state.sequencia_vitorias = 0
    st.session_state.historico = []
    st.session_state.ultima_rodada = None
    st.session_state.campeao_anunciado = False


def avaliar_rodada(escolha_jogador: str, escolha_pc: str):
    if escolha_jogador == escolha_pc:
        st.session_state.empates += 1
        st.session_state.sequencia_vitorias = 0
        return (
            "Empate",
            f"⚡ Empate! Ambos jogaram {EMOJIS[escolha_jogador]} {escolha_jogador}.",
        )
    if VENCE[escolha_jogador] == escolha_pc:
        st.session_state.placar_jogador += 1
        st.session_state.sequencia_vitorias += 1
        extra = (
            f" 🔥 Sequência de {st.session_state.sequencia_vitorias} vitórias!"
            if st.session_state.sequencia_vitorias >= 2
            else ""
        )
        return (
            "Vitória",
            f"🎉 Você venceu a rodada! {EMOJIS[escolha_jogador]} {escolha_jogador} "
            f"vence {EMOJIS[escolha_pc]} {escolha_pc}.{extra}",
        )

    st.session_state.placar_pc += 1
    st.session_state.sequencia_vitorias = 0
    return (
        "Derrota",
        f"🤖 O computador levou essa! {EMOJIS[escolha_pc]} {escolha_pc} "
        f"vence {EMOJIS[escolha_jogador]} {escolha_jogador}.",
    )


inicializar_estado()

st.markdown(
    f"""
    <div class="hero-box">
        <div class="hero-badge">⚡ Melhor de 5 • Meta: {VITORIAS_PARA_GANHAR} vitórias</div>
        <h1 class="hero-title">🪨 📄 ✂️ Jokenpô Arena</h1>
        <p class="hero-sub">Escolha a sua jogada, acompanhe o placar em tempo real e conquiste a vitória.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

aba_jogo, aba_regras, aba_resultados = st.tabs(
    ["🎮 Iniciar jogo",
