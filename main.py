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
VITORIAS_PARA_GANHAR = 3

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
            border-radius: 16px;
            padding: 16px;
            text-align: center;
            border: 2px solid;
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
        }
        .banner-vitoria {
            background: linear-gradient(90deg, #10b981, #059669);
            color: #ffffff;
            padding: 14px 18px;
            border-radius: 14px;
            font-weight: 700;
            font-size: 1.05rem;
            margin: 12px 0;
        }
        .banner-derrota {
            background: linear-gradient(90deg, #f43f5e, #e11d48);
            color: #ffffff;
            padding: 14px 18px;
            border-radius: 14px;
            font-weight: 700;
            font-size: 1.05rem;
            margin: 12px 0;
        }
        .banner-empate {
            background: linear-gradient(90deg, #f59e0b, #d97706);
            color: #ffffff;
            padding: 14px 18px;
            border-radius: 14px;
            font-weight: 700;
            font-size: 1.05rem;
            margin: 12px 0;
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
    ["🎮 Iniciar jogo", "📜 Consultar regras", "📊 Consultar resultados"]
)

with aba_jogo:
    partida_encerrada = (
        st.session_state.placar_jogador >= VITORIAS_PARA_GANHAR
        or st.session_state.placar_pc >= VITORIAS_PARA_GANHAR
    )

    if partida_encerrada:
        if st.session_state.placar_jogador >= VITORIAS_PARA_GANHAR:
            st.markdown(
                """
                <div class="banner-vitoria">
                    🏆 CAMPEÃO! Você atingiu 3 vitórias e venceu a partida!
                </div>
                """,
                unsafe_allow_html=True,
            )
            if not st.session_state.campeao_anunciado:
                st.balloons()
                st.session_state.campeao_anunciado = True
        else:
            st.markdown(
                """
                <div class="banner-derrota">
                    💻 FIM DE JOGO! O computador alcançou 3 vitórias primeiro.
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.caption("Clique em **Reiniciar partida** abaixo para jogar uma nova melhor de 5.")
    else:
        st.markdown("### Faça a sua jogada")

    col_pedra, col_papel, col_tesoura = st.columns(3, gap="medium")
    escolha_clicada = None

    with col_pedra:
        if st.button(
            "🪨 Pedra",
            use_container_width=True,
            type="primary",
            disabled=partida_encerrada,
        ):
            escolha_clicada = "Pedra"
    with col_papel:
        if st.button(
            "📄 Papel",
            use_container_width=True,
            disabled=partida_encerrada,
        ):
            escolha_clicada = "Papel"
    with col_tesoura:
        if st.button(
            "✂️ Tesoura",
            use_container_width=True,
            disabled=partida_encerrada,
        ):
            escolha_clicada = "Tesoura"

    if escolha_clicada and not partida_encerrada:
        escolha_pc = random.choice(OPCOES)
        resultado, mensagem = avaliar_rodada(escolha_clicada, escolha_pc)
        st.session_state.ultima_rodada = {
            "jogador": escolha_clicada,
            "pc": escolha_pc,
            "resultado": resultado,
            "mensagem": mensagem,
        }
        st.session_state.historico.append(
            {
                "Rodada": len(st.session_state.historico) + 1,
                "Você": f"{EMOJIS[escolha_clicada]} {escolha_clicada}",
                "Computador": f"{EMOJIS[escolha_pc]} {escolha_pc}",
                "Resultado": resultado,
            }
        )
        st.rerun()

    st.markdown("---")

    if st.session_state.ultima_rodada:
        ultima = st.session_state.ultima_rodada
        jog = ultima["jogador"]
        pc = ultima["pc"]
        res = ultima["resultado"]

        cor_jog, bg_jog = CORES_OPCAO[jog]
        cor_pc, bg_pc = CORES_OPCAO[pc]

        c_esq, c_meio, c_dir = st.columns([5, 2, 5])
        with c_esq:
            st.markdown(
                f"""
                <div class="duel-card" style="border-color: {cor_jog}; background: {bg_jog};">
                    <div class="duel-label">Sua escolha</div>
                    <div class="duel-emoji">{EMOJIS[jog]}</div>
                    <div class="duel-choice">{jog}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c_meio:
            st.markdown(
                """
                <div style="text-align:center; padding-top: 42px; font-weight: 800; font-size: 1.2rem; color: #64748b;">
                    VS
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c_dir:
            st.markdown(
                f"""
                <div class="duel-card" style="border-color: {cor_pc}; background: {bg_pc};">
                    <div class="duel-label">Computador</div>
                    <div class="duel-emoji">{EMOJIS[pc]}</div>
                    <div class="duel-choice">{pc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        classe_banner = {
            "Vitória": "banner-vitoria",
            "Derrota": "banner-derrota",
            "Empate": "banner-empate",
        }[res]
        st.markdown(
            f'<div class="{classe_banner}">{ultima["mensagem"]}</div>',
            unsafe_allow_html=True,
        )

    st.markdown("### Placar da partida")
    p1, p2 = st.columns(2)
    with p1:
        st.metric("🧑 Você", f"{st.session_state.placar_jogador} / {VITORIAS_PARA_GANHAR}")
        st.progress(min(st.session_state.placar_jogador / VITORIAS_PARA_GANHAR, 1.0))
    with p2:
        st.metric("💻 Computador", f"{st.session_state.placar_pc} / {VITORIAS_PARA_GANHAR}")
        st.progress(min(st.session_state.placar_pc / VITORIAS_PARA_GANHAR, 1.0))

    st.write("")
    if st.button("🔄 Reiniciar partida", use_container_width=False):
        reiniciar_partida()
        st.rerun()

with aba_regras:
    st.markdown("### Como funciona o Jokenpô")
    regras_cards = [
        ("🪨 Pedra esmaga ✂️ Tesoura", "A Pedra vence a Tesoura.", CORES_OPCAO["Pedra"]),
        ("📄 Papel cobre 🪨 Pedra", "O Papel vence a Pedra.", CORES_OPCAO["Papel"]),
        ("✂️ Tesoura corta 📄 Papel", "A Tesoura vence o Papel.", CORES_OPCAO["Tesoura"]),
    ]
    for titulo_regra, desc_regra, (borda, fundo) in regras_cards:
        st.markdown(
            f"""
            <div class="rule-card" style="border-left-color: {borda}; background: {fundo};">
                <strong>{titulo_regra}</strong><br>
                <span>{desc_regra}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.info(
        f"🏆 **Condição de vitória:** Quem alcançar **{VITORIAS_PARA_GANHAR} vitórias** primeiro ganha a partida. "
        "Jogadas iguais resultam em **Empate** e não somam pontos."
    )

with aba_resultados:
    total_rodadas = len(st.session_state.historico)
    aproveitamento = (
        int((st.session_state.placar_jogador / total_rodadas) * 100)
        if total_rodadas > 0
        else 0
    )

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Rodadas", total_rodadas)
    k2.metric("Vitórias", st.session_state.placar_jogador)
    k3.metric("Empates", st.session_state.empates)
    k4.metric("Aproveitamento", f"{aproveitamento}%")

    st.markdown("### Histórico detalhado")
    if st.session_state.historico:
        st.dataframe(
            list(reversed(st.session_state.historico)),
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("Nenhuma rodada disputada ainda. Vá para **Iniciar jogo** e faça a primeira jogada!")
