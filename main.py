import random
import streamlit as st

st.set_page_config(page_title="Jokenpô", page_icon="✊")

OPCOES = ["Pedra", "Papel", "Tesoura"]
EMOJIS = {"Pedra": "🪨", "Papel": "📄", "Tesoura": "✂️"}
VENCE = {"Pedra": "Tesoura", "Papel": "Pedra", "Tesoura": "Papel"}
VITORIAS_PARA_GANHAR = 3  # melhor de 5

if "placar_jogador" not in st.session_state:
    st.session_state.placar_jogador = 0
    st.session_state.placar_pc = 0
    st.session_state.historico = []
    st.session_state.ultimo_resultado = None

st.title("✊ 📄 ✂️ Jokenpô")

aba_jogo, aba_regras, aba_resultados = st.tabs(
    ["Iniciar jogo", "Consultar regras", "Consultar resultados"]
)

with aba_jogo:
    st.write(f"Primeiro a chegar a **{VITORIAS_PARA_GANHAR} vitórias** vence a partida.")

    col1, col2, col3 = st.columns(3)
    escolha_jogador = None

    with col1:
        if st.button(f"{EMOJIS['Pedra']} Pedra", use_container_width=True):
            escolha_jogador = "Pedra"
    with col2:
        if st.button(f"{EMOJIS['Papel']} Papel", use_container_width=True):
            escolha_jogador = "Papel"
    with col3:
        if st.button(f"{EMOJIS['Tesoura']} Tesoura", use_container_width=True):
            escolha_jogador = "Tesoura"

    if escolha_jogador:
        escolha_pc = random.choice(OPCOES)
        if escolha_jogador == escolha_pc:
            resultado = "Empate"
            mensagem = f"Empate! Ambos escolheram {EMOJIS[escolha_jogador]} {escolha_jogador}."
        elif VENCE[escolha_jogador] == escolha_pc:
            st.session_state.placar_jogador += 1
            resultado = "Vitória"
            mensagem = (
                f"Você venceu a rodada! {EMOJIS[escolha_jogador]} {escolha_jogador} "
                f"vence {EMOJIS[escolha_pc]} {escolha_pc}."
            )
        else:
            st.session_state.placar_pc += 1
            resultado = "Derrota"
            mensagem = (
                f"O computador venceu a rodada! {EMOJIS[escolha_pc]} {escolha_pc} "
                f"vence {EMOJIS[escolha_jogador]} {escolha_jogador}."
            )

        st.session_state.ultimo_resultado = (resultado, mensagem)
        st.session_state.historico.append(
            {
                "Você": f"{EMOJIS[escolha_jogador]} {escolha_jogador}",
                "Computador": f"{EMOJIS[escolha_pc]} {escolha_pc}",
                "Resultado": resultado,
            }
        )

    if st.session_state.ultimo_resultado:
        tipo, msg = st.session_state.ultimo_resultado
        if tipo == "Vitória":
            st.success(msg)
        elif tipo == "Derrota":
            st.error(msg)
        else:
            st.info(msg)

    m1, m2 = st.columns(2)
    m1.metric("Você", st.session_state.placar_jogador)
    m2.metric("Computador", st.session_state.placar_pc)

    if st.session_state.placar_jogador >= VITORIAS_PARA_GANHAR:
        st.balloons()
        st.success("🏆 Parabéns! Você venceu a partida!")
    elif st.session_state.placar_pc >= VITORIAS_PARA_GANHAR:
        st.warning("💻 O computador venceu a partida!")

    if st.button("Reiniciar partida"):
        st.session_state.placar_jogador = 0
        st.session_state.placar_pc = 0
        st.session_state.historico = []
        st.session_state.ultimo_resultado = None
        st.rerun()

with aba_regras:
    st.subheader("Como jogar")
    st.write("- **Pedra** vence **Tesoura**")
    st.write("- **Papel** vence **Pedra**")
    st.write("- **Tesoura** vence **Papel**")
    st.write(f"- Vence quem alcançar **{VITORIAS_PARA_GANHAR} vitórias** primeiro.")

with aba_resultados:
    st.subheader("Histórico de rodadas")
    if st.session_state.historico:
        st.dataframe(st.session_state.historico, use_container_width=True)
    else:
        st.info("Ainda não há rodadas jogadas nesta sessão.")
