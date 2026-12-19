"""Hosted entry point. The invitation secret is configured in Streamlit, not Git."""
import hashlib
import hmac
import re

import streamlit as st

from app import app

KEY = "room_invite_digest"


def invite_matches(invite: str, expected: str) -> bool:
    if not re.fullmatch(r"[a-f0-9]{64}", expected):
        return False
    if not re.fullmatch(r"[A-Za-z0-9_-]{43}", invite):
        return False
    return hmac.compare_digest(hashlib.sha256(invite.encode("ascii")).hexdigest(), expected)


def main() -> None:
    try:
        expected = str(st.secrets.get("ROOM_INVITE_SHA256", "")).strip()
    except (FileNotFoundError, KeyError):
        expected = ""
    values = st.query_params.get_all("moi")
    if len(values) == 1 and invite_matches(values[0], expected):
        st.session_state[KEY] = expected
        st.query_params.clear()
    if not re.fullmatch(r"[a-f0-9]{64}", expected) or not hmac.compare_digest(
        str(st.session_state.get(KEY, "")), expected
    ):
        st.title("Phòng riêng")
        st.info("Để vào phòng, hãy mở đường dẫn mời đầy đủ do chủ phòng gửi.")
        st.stop()
    app()


if __name__ == "__main__":
    main()
