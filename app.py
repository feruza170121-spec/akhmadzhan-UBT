"""Saturn · ҰБТ. Компьютерде: python app.py.

Streamlit-та осы файлды негізгі бет ретінде таңдауға болады.
Saturn бір рет интернетпен кірген браузерде кітапхана мен тесттерді офлайн ашады.
Тест нәтижесі сол браузерде сақталып, байланыс келгенде Saturn серверіне жіберіледі.
"""

import sys
import webbrowser

SATURN_URL = "https://saturn-study-ubt.chatgpt-edu-5235.chatgpt.site/"


def run_streamlit():
    """Show the launch screen when Streamlit runs this same file."""
    try:
        import streamlit as st
        from streamlit.runtime.scriptrunner import get_script_run_ctx
    except ImportError:
        return False

    if get_script_run_ctx(suppress_warning=True) is None:
        return False

    st.set_page_config(page_title="Saturn · ҰБТ", page_icon="🪐")
    st.title("Saturn · ҰБТ")
    st.link_button("Компьютердегі Saturn кабинетін ашу", SATURN_URL, type="primary")
    st.caption("Офлайн оқу үшін Saturn-ға осы браузерден бір рет интернетпен кір.")
    return True


def main():
    if "--url" in sys.argv[1:]:
        print(SATURN_URL)
        return
    if run_streamlit():
        return
    if not webbrowser.open(SATURN_URL, new=2):
        print("Saturn-ды браузермен аш:", SATURN_URL)


if __name__ == "__main__":
    main()
