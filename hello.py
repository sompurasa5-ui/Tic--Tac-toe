import numpy as np
import streamlit as st

st.set_page_config(page_title="Tic-Tac-Toe", page_icon="🎮")


# Your exact winner-checking logic
def check_winner(b):
    if 3 in np.sum(b, axis=1) or 3 in np.sum(b, axis=0):
        return "X"
    if -3 in np.sum(b, axis=1) or -3 in np.sum(b, axis=0):
        return "O"

    if np.trace(b) == 3 or np.trace(np.fliplr(b)) == 3:
        return "X"
    if np.trace(b) == -3 or np.trace(np.fliplr(b)) == -3:
        return "O"

    if 0 not in b:
        return "DRAW"

    return None


# Initialize game state in Streamlit
if "board" not in st.session_state:
    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = 1
    st.session_state.winner = None


def handle_click(r, c):
    # Only allow moves if the cell is empty and the game isn't over
    if st.session_state.board[r, c] == 0 and st.session_state.winner is None:
        st.session_state.board[r, c] = st.session_state.current
        st.session_state.winner = check_winner(st.session_state.board)

        if st.session_state.winner is None:
            st.session_state.current *= -1


def reset_game():
    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = 1
    st.session_state.winner = None


# --- UI Layout ---
st.title("Welcome to Tic-Tac-Toe")

# Status Banner
if st.session_state.winner == "DRAW":
    st.warning("Ohoo, it's a draw! 🤝")
elif st.session_state.winner is not None:
    st.success(f"🎉 Player {st.session_state.winner} wins!")
else:
    player_symbol = "X" if st.session_state.current == 1 else "O"
    st.info(f"Player **{player_symbol}**'s turn")

# 3x3 Button Grid
symbols = {0: " ", 1: "❌", -1: "⭕"}

for r in range(3):
    cols = st.columns(3)
    for c in range(3):
        cell_val = st.session_state.board[r, c]
        cols[c].button(
            symbols[cell_val],
            key=f"cell_{r}_{c}",
            on_click=handle_click,
            args=(r, c),
            use_container_width=True,
            disabled=(cell_val != 0 or st.session_state.winner is not None),
        )

st.divider()
st.button("🔄 Restart Game", on_click=reset_game, use_container_width=True)