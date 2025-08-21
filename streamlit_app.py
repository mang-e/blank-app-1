# streamlit_app.py
# --------------------------------------------------
# ⭕❌ 틱택토 (Tic-Tac-Toe) - 미니맥스 AI 대전
# 개선: 버튼 크기 동일 + 간격 최소화
# --------------------------------------------------

import streamlit as st
from typing import List, Optional

st.set_page_config(page_title="틱택토 - 미니맥스 AI", page_icon="⭕")
st.title("⭕❌ 틱택토 (Tic-Tac-Toe)")

# -----------------------------
# CSS로 버튼 스타일 통일 (정사각형 모양)
# -----------------------------
st.markdown("""
    <style>
    div[data-testid="column"] {
        padding: 0px 2px 0px 2px;   /* 좌우 간격 최소화 */
    }
    div.stButton > button {
        height: 80px;   /* 버튼 높이 */
        width: 80px;    /* 버튼 너비 */
        font-size: 2rem;  /* 글자 크게 */
    }
    </style>
    """, unsafe_allow_html=True)

# -----------------------------
# 유틸: 게임 상태
# -----------------------------
WIN_COMBOS = [
    (0,1,2),(3,4,5),(6,7,8),   # 가로
    (0,3,6),(1,4,7),(2,5,8),   # 세로
    (0,4,8),(2,4,6)            # 대각선
]

def check_winner(board: List[str]) -> Optional[str]:
    for a,b,c in WIN_COMBOS:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    if "" not in board:
        return "D"
    return None

def available_moves(board: List[str]) -> List[int]:
    return [i for i, v in enumerate(board) if v == ""]

def minimax(board: List[str], maximizing: bool) -> int:
    result = check_winner(board)
    if result == "O": return 1
    if result == "X": return -1
    if result == "D": return 0

    if maximizing:
        best = -10
        for i in available_moves(board):
            board[i] = "O"
            score = minimax(board, False)
            board[i] = ""
            best = max(best, score)
        return best
    else:
        best = 10
        for i in available_moves(board):
            board[i] = "X"
            score = minimax(board, True)
            board[i] = ""
            best = min(best, score)
        return best

def best_move(board: List[str]) -> int:
    best_score = -10
    move_choice = None
    for i in available_moves(board):
        board[i] = "O"
        score = minimax(board, False)
        board[i] = ""
        if score > best_score:
            best_score = score
            move_choice = i
    return move_choice if move_choice is not None else available_moves(board)[0]

# -----------------------------
# 세션 상태 초기화
# -----------------------------
def reset():
    st.session_state.board = [""] * 9
    st.session_state.game_over = False
    st.session_state.message = "당신은 X입니다. 빈 칸을 클릭해 시작하세요!"

if "board" not in st.session_state:
    reset()

# -----------------------------
# 상단 메시지
# -----------------------------
st.markdown(f"**상태:** {st.session_state.message}")

# -----------------------------
# 셀 클릭 처리
# -----------------------------
def on_click_cell(idx: int):
    if st.session_state.game_over: return
    board = st.session_state.board
    if board[idx] != "": return

    # 플레이어 수
    board[idx] = "X"
    res = check_winner(board)
    if res: finish(res); return

    # AI 수
    ai_idx = best_move(board)
    board[ai_idx] = "O"
    res = check_winner(board)
    if res: finish(res); return

def finish(res: str):
    if res == "X":
        st.session_state.message = "🎉 당신의 승리!"
    elif res == "O":
        st.session_state.message = "😵 패배… AI가 승리했습니다."
    else:
        st.session_state.message = "🤝 무승부!"
    st.session_state.game_over = True

# -----------------------------
# 3x3 보드 출력 (격자형)
# -----------------------------
for r in range(3):
    cols = st.columns(3)
    for c in range(3):
        i = r * 3 + c
        label = st.session_state.board[i] if st.session_state.board[i] else ""
        disabled = st.session_state.game_over or (st.session_state.board[i] != "")
        if cols[c].button(label if label else " ", key=f"cell-{i}", disabled=disabled):
            on_click_cell(i)

st.divider()

# -----------------------------
# 다시 시작 버튼
# -----------------------------
if st.button("🔁 다시 시작"):
    reset()
    st.rerun()
