"""Saturn web app with a separate site folder.
Run with: python -m streamlit run app.py
Requires: streamlit
Original project: https://github.com/abdiillaa/abdiillaa.github.io
"""

import io
import json
import tarfile
import tempfile
import hashlib
import hmac
import os
from pathlib import Path

import streamlit as st
from streamlit.components.v1 import declare_component


DEFAULT_PASSWORD_HASH = "5d12a1186b29c553a097e194711b058d1bc6b5b8cac8100fb568eeb0110fa43a"


def require_password():
    """Unlock this Streamlit session after a successful password check."""
    if st.session_state.get("saturn_unlocked"):
        return True

    st.title("Saturn · ҰБТ дайындық")
    with st.form("saturn_access", clear_on_submit=True):
        password = st.text_input("Кіру паролі", type="password")
        submitted = st.form_submit_button("Кіру")

    if not submitted:
        return False

    configured_password = os.environ.get("SATURN_PASSWORD")
    expected = (
        hashlib.sha256(configured_password.encode()).hexdigest()
        if configured_password
        else DEFAULT_PASSWORD_HASH
    )
    entered = hashlib.sha256(password.encode()).hexdigest()
    if not hmac.compare_digest(entered, expected):
        st.error("Пароль қате.")
        return False

    st.session_state["saturn_unlocked"] = True
    st.rerun()


@st.cache_resource
def prepare_site():
    root = Path(__file__).resolve().parent
    files = ("saturn_assets_1.bin", "saturn_assets_2.bin", "saturn_tests.json")
    missing = [name for name in files if not (root / name).is_file()]
    if missing:
        raise FileNotFoundError(", ".join(missing))

    site = tempfile.TemporaryDirectory(prefix="saturn-")
    payload = b"".join((root / name).read_bytes() for name in files[:2])
    with tarfile.open(fileobj=io.BytesIO(payload), mode="r:gz") as archive:
        archive.extractall(site.name, filter="data")

    tests = json.loads((root / files[2]).read_text(encoding="utf-8"))
    target = Path(site.name).resolve()
    for name, entry in tests.items():
        path = (target / name).resolve()
        if not path.is_relative_to(target) or path.suffix != ".json":
            raise ValueError("Invalid test data path")
        path.parent.mkdir(parents=True, exist_ok=True)
        contents = entry["raw"] if "raw" in entry else json.dumps(entry["data"], ensure_ascii=False)
        path.write_text(contents, encoding="utf-8")
    return site


def main():
    st.set_page_config(page_title="Saturn · ҰБТ дайындық", page_icon="🪐", layout="wide")
    if not require_password():
        st.stop()

    st.markdown(
        """<style>
        [data-testid="stHeader"], [data-testid="stToolbar"], footer {display:none;}
        [data-testid="stMainBlockContainer"] {
            max-width:none; padding:0; margin:0;
        }
        [data-testid="stVerticalBlock"] {gap:0;}
        iframe[title$=".saturn"] {
            display:block; width:100%; height:100dvh !important; border:0;
        }
        </style>""",
        unsafe_allow_html=True,
    )
    try:
        site = prepare_site()
    except FileNotFoundError as error:
        st.error(f"Файлдар табылмады — {error}")
        st.stop()
    saturn = declare_component("saturn", path=site.name)
    saturn(key="saturn")


if __name__ == "__main__":
    main()
