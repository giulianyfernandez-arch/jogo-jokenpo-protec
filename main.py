import random
import streamlit as st

st.set_page_config(page_title="Jokenpô Arena", page_icon="🎮", layout="centered")

OPCOES = ["Pedra", "Papel", "Tesoura"]
EMOJIS = {"Pedra": "🪨", "Papel": "📄", "Tesoura": "✂️"}
CORES_OPCAO = {
    "Pedra": ("#38bdf8", "rgba(56, 189, 248, 0.14)"),
    "Papel": ("#a855f7", "rgba(168, 85, 247, 0.14)"),
    "Tesoura": ("#f97316", "rgba(249, 115, 22, 0.14)"),
}
VENCE = {"Pedra": "Tesoura", "Papel": "Pedra", "Tesoura": "Papel"}
VITORIAS_PARA_GANHAR = 3

st.markdown("""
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
        .hero-title { font-size: 2.1rem; font-weight: 800; margin: 0 0 6px 0; }
        .hero-sub { color: #cbd5e1; margin: 0; font-size: 0.98rem; }
        .duel-card { border-radius: 16px; padding: 16px; text-align: center; border: 2px solid; }
        .duel-label { font-size: 0.8rem; font-weight: 700; text-transform: uppercase; color: #64748b; margin-bottom: 6px; }
        .duel-emoji { font-size: 2.6rem; line-height: 1.2; margin: 4px 0; }
        .duel-choice { font-size: 1.05rem; font-weight: 700; }
        .banner-vitoria { background: linear-gradient(90deg, #10b981, #059669); color: #ffffff; padding: 14px 18px; border-radius: 14px; font-weight: 700; font-size: 1.05rem; margin: 12px 0; }
        .banner-derrota { background: linear-gradient(90deg, #f43f5e, #e11d48); color: #ffffff; padding: 14px 18px; border-radius: 14px; font-weight: 700; font-size: 1.05rem; margin: 12px 0; }
        .banner-empate { background: linear-gradient(90deg, #f59e0b, #d97706); color: #ffffff; padding: 14px 18px; border-radius: 14px; font-weight: 700; font-size: 1.05rem; margin: 12px 0; }
        .rule-card { border-radius: 14px; padding: 14px 16px; margin-bottom: 10px; border-left: 5px solid; }
    </style>
""", unsafe_allow_html=True)

if "nome_jogador" not in st.session_state:
    st.session_state.nome_jogador = ""
if "jogo_iniciado" not in st.session_state:
    st.session_state.jogo_iniciado = False
if "placar_jogador" not in st.session_state:
    st.session_state.placar_jogador = 0
if "placar_pc" not in st.session_state:
    st.session_state.placar_pc = 0
if "empates" not in st.session_state:
    st.session_state.empates = 0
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
    st.session_state.historico = []
    st.session_state.ultima_rodada = None
    st.session_state.campeao_anunciado = False

def trocar_jogador():
    reiniciar_partida()
    st.session_state.jogo_iniciado = False

st.markdown(f'<div class="hero-box"><div class="hero-badge">⚡ Melhor de 5 • Meta: {VITORIAS_PARA_GANHAR} vitórias</div><h1 class="hero-title">🪨 📄 ✂️ Jokenpô Arena</h1><p class="hero-sub">Informe o seu nome e desafie o computador!</p></div>', unsafe_allow_html=True)

aba_jogo, aba_regras, aba_resultados = st.tabs(["🎮 Iniciar jogo", "📜 Consultar regras", "📊 Consultar resultados"])

with aba_jogo:
    if not st.session_state.jogo_iniciado:
        st.markdown("### Digite o seu nome para começar:")
        with st.form("form_nome"):
            nome_input = st.text_input("Nome do Jogador:", value=st.session_state.nome_jogador, placeholder="Ex.: Giuliany")
            btn_entrar = st.form_submit_button("🚀 Entrar no Jogo", type="primary")
        if btn_entrar:
            if not nome_input.strip():
                st.warning("Por favor, digite um nome válido!")
            else:
                st.session_state.nome_jogador = nome_input.strip()
                st.session_state.jogo_iniciado = True
                reiniciar_partida()
                st.rerun()
    else:
        nome = st.session_state.nome_jogador
        st.write(f"👤 **Jogador atual:** {nome}")
        
        partida_encerrada = (st.session_state.placar_jogador >= VITORIAS_PARA_GANHAR or st.session_state.placar_pc >= VITORIAS_PARA_GANHAR)
        
        if partida_encerrada:
            if st.session_state.placar_jogador >= VITORIAS_PARA_GANHAR:
                st.markdown(f'<div class="banner-vitoria">🏆 PARABÉNS {nome.upper()}! Você venceu a partida!</div>', unsafe_allow_html=True)
                if not st.session_state.campeao_anunciado:
                    st.balloons()
                    st.session_state.campeao_anunciado = True
            else:
                st.markdown(f'<div class="banner-derrota">💻 FIM DE JOGO! O computador venceu a partida contra {nome}.</div>', unsafe_allow_html=True)
        else:
            st.markdown(f"### {nome}, faça a sua jogada:")

        col1, col2, col3 = st.columns(3)
        escolha_clicada = None
        with col1:
            if st.button("🪨 Pedra", use_container_width=True, type="primary", disabled=partida_encerrada):
                escolha_clicada = "Pedra"
        with col2:
            if st.button("📄 Papel", use_container_width=True, disabled=partida_encerrada):
                escolha_clicada = "Papel"
        with col3:
            if st.button("✂️ Tesoura", use_container_width=True, disabled=partida_encerrada):
                escolha_clicada = "Tesoura"

        if escolha_clicada and not partida_encerrada:
            pc = random.choice(OPCOES)
            jog = escolha_clicada
            if jog == pc:
                res = "Empate"
                msg = f"⚡ Empate! Ambos jogaram {EMOJIS[jog]} {jog}."
                st.session_state.empates += 1
            elif VENCE[jog] == pc:
                res = "Vitória"
                msg = f"🎉 {nome} venceu! {EMOJIS[jog]} {jog} vence {EMOJIS[pc]} {pc}."
                st.session_state.placar_jogador += 1
            else:
                res = "Derrota"
                msg = f"🤖 Computador venceu! {EMOJIS[pc]} {pc} vence {EMOJIS[jog]} {jog}."
                st.session_state.placar_pc += 1

            st.session_state.ultima_rodada = {"jog": jog, "pc": pc, "res": res, "msg": msg}
            st.session_state.historico.append({"Rodada": len(st.session_state.historico) + 1, nome: f"{EMOJIS[jog]} {jog}", "Computador": f"{EMOJIS[pc]} {pc}", "Resultado": res})
            st.rerun()

        st.markdown("---")

        if st.session_state.ultima_rodada:
            u = st.session_state.ultima_rodada
            cor_j, bg_j = CORES_OPCAO[u["jog"]]
            cor_p, bg_p = CORES_OPCAO[u["pc"]]
            
            c_e, c_m, c_d = st.columns([5, 2, 5])
            with c_e:
                st.markdown(f'<div class="duel-card" style="border-color:{cor_j}; background:{bg_j};"><div class="duel-label">{nome}</div><div class="duel-emoji">{EMOJIS[u["jog"]]}</div><div class="duel-choice">{u["jog"]}</div></div>', unsafe_allow_html=True)
            with c_m:
                st.markdown('<div style="text-align:center; padding-top:40px; font-weight:800; color:#64748b;">VS</div>', unsafe_allow_html=True)
            with c_d:
                st.markdown(f'<div class="duel-card" style="border-color:{cor_p}; background:{bg_p};"><div class="duel-label">Computador</div><div class="duel-emoji">{EMOJIS[u["pc"]]}</div><div class="duel-choice">{u["pc"]}</div></div>', unsafe_allow_html=True)
            
            b_class = "banner-vitoria" if u["res"] == "Vitória" else ("banner-derrota" if u["res"] == "Derrota" else "banner-empate")
            st.markdown(f'<div class="{b_class}">{u["msg"]}</div>', unsafe_allow_html=True)

        st.markdown("### Placar da Partida")
        p1, p2 = st.columns(2)
        p1.metric(f"🧑 {nome}", f"{st.session_state.placar_jogador} / {VITORIAS_PARA_GANHAR}")
        p1.progress(min(st.session_state.placar_jogador / VITORIAS_PARA_GANHAR, 1.0))
        p2.metric("💻 Computador", f"{st.session_state.placar_pc} / {VITORIAS_PARA_GANHAR}")
        p2.progress(min(st.session_state.placar_pc / VITORIAS_PARA_GANHAR, 1.0))

        st.write("")
        b1, b2 = st.columns(2)
        with b1:
            if st.button("🔄 Reiniciar partida", use_container_width=True):
                reiniciar_partida()
                st.rerun()
        with b2:
            if st.button("👤 Trocar jogador", use_container_width=True):
                trocar_jogador()
                st.rerun()

with aba_regras:
    st.markdown("### Regras do Jokenpô")
    st.markdown(f'<div class="rule-card" style="border-left-color:{CORES_OPCAO["Pedra"][0]}; background:{CORES_OPCAO["Pedra"][1]};"><strong>🪨 Pedra esmaga ✂️ Tesoura</strong><br>Pedra ganha de Tesoura.</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="rule-card" style="border-left-color:{CORES_OPCAO["Papel"][0]}; background:{CORES_OPCAO["Papel"][1]};"><strong>📄 Papel cobre 🪨 Pedra</strong><br>Papel ganha de Pedra.</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="rule-card" style="border-left-color:{CORES_OPCAO["Tesoura"][0]}; background:{CORES_OPCAO["Tesoura"][1]};"><strong>✂️ Tesoura corta 📄 Papel</strong><br>Tesoura ganha de Papel.</div>', unsafe_allow_html=True)
    st.info(f"🏆 Vence a partida quem fizer **{VITORIAS_PARA_GANHAR} vitórias** primeiro!")

with aba_resultados:
    tot = len(st.session_state.historico)
    aprov = int((st.session_state.placar_jogador / tot) * 100) if tot > 0 else 0
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Rodadas", tot)
    k2.metric("Vitórias", st.session_state.placar_jogador)
    k3.metric("Empates", st.session_state.empates)
    k4.metric("Aproveitamento", f"{aprov}%")
    st.markdown("### Histórico de Jogadas")
    if st.session_state.historico:
        st.dataframe(list(reversed(st.session_state.historico)), use_container_width=True, hide_index=True)
    else:
        st.info("Nenhuma jogada realizada ainda.")
