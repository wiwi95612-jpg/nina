import streamlit as st

if "slide" not in st.session_state:
    st.session_state.slide = 1

st.set_page_config(page_title="Para Nina 💖", page_icon="💌")

if st.session_state.slide == 1:
    st.markdown(
        "<h2 style='text-align:center;'>💖 Te quiero mucho Nina 💖</h2>",
        unsafe_allow_html=True
    )

    if st.button("Pasar de diapositiva ➡️"):
        st.session_state.slide = 2
        st.experimental_rerun()

elif st.session_state.slide == 2:
    st.markdown(
        "<h3 style='text-align:center;'>Elige una opción ✨</h3>",
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Texto 1"):
            st.success(
                "Eres el amor de mi vida y quiero que siempre lo sepas por más peleas que haya 💕"
            )

    with col2:
        if st.button("Texto 2"):
            st.info("Mi dupla brawlastica 🎮💙")
