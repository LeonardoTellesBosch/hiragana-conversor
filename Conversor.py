import streamlit as st
import random

# ========================
# BASES DE DADOS
# ========================

HIRAGANA = {
    "あ": "a","い": "i","う": "u","え": "e","お": "o",
    "か": "ka","き": "ki","く": "ku","け": "ke","こ": "ko",
    "さ": "sa","し": "shi","す": "su","せ": "se","そ": "so",
    "た": "ta","ち": "chi","つ": "tsu","て": "te","と": "to",
    "な": "na","に": "ni","ぬ": "nu","ね": "ne","の": "no",
    "は": "ha","ひ": "hi","ふ": "fu","へ": "he","ほ": "ho",
    "ま": "ma","み": "mi","む": "mu","め": "me","も": "mo",
    "や": "ya","ゆ": "yu","よ": "yo",
    "ら": "ra","り": "ri","る": "ru","れ": "re","ろ": "ro",
    "わ": "wa","を": "wo","ん": "n",

    "きゃ": "kya","きゅ": "kyu","きょ": "kyo",
    "しゃ": "sha","しゅ": "shu","しょ": "sho",
    "ちゃ": "cha","ちゅ": "chu","ちょ": "cho",
    "にゃ": "nya","にゅ": "nyu","にょ": "nyo",
    "ひゃ": "hya","ひゅ": "hyu","ひょ": "hyo",
    "みゃ": "mya","みゅ": "myu","みょ": "myo",
    "りゃ": "rya","りゅ": "ryu","りょ": "ryo",

    "ぎゃ": "gya","ぎゅ": "gyu","ぎょ": "gyo",
    "じゃ": "ja","じゅ": "ju","じょ": "jo",
    "ぢゃ": "dya","ぢゅ": "dyu","ぢょ": "dyo",
    "びゃ": "bya","びゅ": "byu","びょ": "byo",
    "ぴゃ": "pya","ぴゅ": "pyu","ぴょ": "pyo",
}

KATAKANA = {
    "ア": "a","イ": "i","ウ": "u","エ": "e","オ": "o",
    "カ": "ka","キ": "ki","ク": "ku","ケ": "ke","コ": "ko",
    "サ": "sa","シ": "shi","ス": "su","セ": "se","ソ": "so",
    "タ": "ta","チ": "chi","ツ": "tsu","テ": "te","ト": "to",
    "ナ": "na","ニ": "ni","ヌ": "nu","ネ": "ne","ノ": "no",
    "ハ": "ha","ヒ": "hi","フ": "fu","ヘ": "he","ホ": "ho",
    "マ": "ma","ミ": "mi","ム": "mu","メ": "me","モ": "mo",
    "ヤ": "ya","ユ": "yu","ヨ": "yo",
    "ラ": "ra","リ": "ri","ル": "ru","レ": "re","ロ": "ro",
    "ワ": "wa","ヲ": "wo","ン": "n"
}

# ========================
# CONFIG
# ========================

st.set_page_config("Minigame Japonês", "🎌")
st.title("🎌 Minigame Japonês")

# ========================
# SESSION STATE
# ========================

if "modo" not in st.session_state:
    st.session_state.clear()
    st.session_state.modo = None
    st.session_state.fim = False

# ========================
# MENU
# ========================

if st.session_state.modo is None:
    st.subheader("Escolha o modo")

    col1, col2 = st.columns(2)

    if col1.button("🟢 Hiragana", use_container_width=True):
        st.session_state.modo = "HIRAGANA"
        st.session_state.base = HIRAGANA

    if col2.button("🔵 Katakana", use_container_width=True):
        st.session_state.modo = "KATAKANA"
        st.session_state.base = KATAKANA

    if st.session_state.modo:
        st.session_state.perguntas = random.sample(list(st.session_state.base.items()), 10)
        st.session_state.index = 0
        st.session_state.score = 0
        st.session_state.feedback = None
        st.session_state.fim = False
        st.rerun()

# ========================
# RESULTADO FINAL
# ========================

elif st.session_state.fim:
    st.success(f"🎯 Fim do jogo!")
    st.write(f"Pontuação: **{st.session_state.score}/10**")

    if st.session_state.score == 10:
        st.balloons()
        st.markdown("🏆 **Perfeito!**")
    elif st.session_state.score >= 7:
        st.markdown("🔥 **Muito bom!**")
    else:
        st.markdown("📘 **Continue praticando!**")

    if st.button("🔁 Jogar novamente", use_container_width=True):
        st.session_state.clear()
        st.rerun()

# ========================
# JOGO
# ========================

else:
    letra, resposta_correta = st.session_state.perguntas[st.session_state.index]

    st.progress((st.session_state.index + 1) / 10)
    st.subheader(f"{st.session_state.modo} | Pergunta {st.session_state.index + 1}/10")

    st.markdown(
        f"<h1 style='text-align:center;font-size:90px'>{letra}</h1>",
        unsafe_allow_html=True
    )

    if "opcoes_index" not in st.session_state or st.session_state.opcoes_index != st.session_state.index:
        opcoes = [resposta_correta]
        while len(opcoes) < 3:
            r = random.choice(list(st.session_state.base.values()))
            if r not in opcoes:
                opcoes.append(r)
        random.shuffle(opcoes)

        st.session_state.opcoes = opcoes
        st.session_state.opcoes_index = st.session_state.index

    escolha = st.radio("Qual é o romaji correto?", st.session_state.opcoes, index=None)

    if st.button("Responder", use_container_width=True) and escolha:
        if escolha == resposta_correta:
            st.session_state.score += 1
            st.session_state.feedback = "✅ Correto!"
        else:
            st.session_state.feedback = "❌ Errado!"

    if st.session_state.feedback:
        st.info(f"{st.session_state.feedback}\n\n📘 **Resposta:** {letra} = **{resposta_correta}**")

        if st.button("➡ Próxima", use_container_width=True):
            st.session_state.index += 1
            st.session_state.feedback = None

            if st.session_state.index >= 10:
                st.session_state.fim = True

            st.rerun()
