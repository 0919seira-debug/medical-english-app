import streamlit as st
import random

st.title("医学英語アプリ")
st.write("英単語を学ぶためのシンプルなアプリです。")

words = [
    {
        "english": "chief complaint",
        "japanese": "主訴",
        "example": "The chief complaint is abdominal pain."
    },
    {
        "english": "shortness of breath",
        "japanese": "息切れ",
        "example": "The patient developed shortness of breath this morning."
    },
    {
        "english": "nausea",
        "japanese": "悪心",
        "example": "She complains of nausea after meals."
    },
    {
        "english": "dizziness",
        "japanese": "めまい",
        "example": "He came to the clinic because of dizziness."
    },
    {
        "english": "palpitation",
        "japanese": "動悸",
        "example": "The patient noticed palpitation at rest."
    }
]

if "current_word" not in st.session_state:
    st.session_state.current_word = random.choice(words)

word = st.session_state.current_word

st.subheader("英単語")
st.write(word["english"])

if st.button("意味を表示"):
    st.write("### 日本語")
    st.write(word["japanese"])
    st.write("### 例文")
    st.write(word["example"])

if st.button("次の単語"):
    st.session_state.current_word = random.choice(words)
    st.rerun()