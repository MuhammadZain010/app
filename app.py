import streamlit as st
from algorithms.fifo import fifo_sim
from algorithms.optimal import optimal_sim
from algorithms.lru import lru_sim
from styles import load_css

st.set_page_config(page_title="Page Replacement Visualizer", layout="wide")
load_css(st)

st.title("📟 Page Replacement Visualizer")

# Sidebar
with st.sidebar:
    algo = st.selectbox("Algorithm", ["FIFO", "Optimal","LRU"])
    ref_input = st.text_input("Reference String", "7,0,1,2,0,3,0")
    frames = st.number_input("Frames", 1, 10, 3)

pages = [x.strip() for x in ref_input.split(",") if x.strip()]

# ✅ Session State init
if "data" not in st.session_state:
    st.session_state.data = None
if "step" not in st.session_state:
    st.session_state.step = 0

# Run button
if st.button("Run"):
    if algo == "FIFO":
        st.session_state.data = fifo_sim(pages, frames)
        st.session_state.step = 0
    elif algo == "LRU":
        st.session_state.data = lru_sim(pages, frames)
        st.session_state.step = 0
    elif algo == "Optimal":
        st.session_state.data = optimal_sim(pages, frames)
        st.session_state.step = 0


# --- UI Layout ---
if st.session_state.data:
    data = st.session_state.data
    curr = st.session_state.step

    # Navigation Buttons
    c1, c2, c3 = st.columns([1, 2, 1])
    with c1:
        if st.button("⬅️ Previous") and curr > 0:
            st.session_state.step -= 1
            st.rerun()
    with c2:
        st.markdown(f"<h3 style='text-align: center;'>Step {curr + 1} / {len(data)}</h3>", unsafe_allow_html=True)
    with c3:
        if st.button("Next ➡️") and curr < len(data) - 1:
            st.session_state.step += 1
            st.rerun()

    st.divider()

    # Row 1: Reference String
    st.markdown("<p class='label-text'>Reference String</p>", unsafe_allow_html=True)
    ref_cols = st.columns(len(data))
    for i in range(len(data)):
        active_class = "current-bg" if i == curr else ""
        ref_cols[i].markdown(
            f"<div class='page-box {active_class}'>{data[i]['page']}</div>",
            unsafe_allow_html=True
        )

    st.write("")

    # Row 2: Frames
    st.markdown("<p class='label-text'>Frames State</p>", unsafe_allow_html=True)
    for f_idx in range(frames):
        f_cols = st.columns(len(data))
        for s_idx in range(curr + 1):
            val = data[s_idx]['frames'][f_idx]
            bg = "empty-bg"
            if val is not None:
                bg = "replaced-bg" if (
                    not data[s_idx]['hit']
                    and data[s_idx]['replaced_idx'] == f_idx
                ) else ""
            display_val = val if val is not None else "-"
            f_cols[s_idx].markdown(
                f"<div class='page-box {bg}'>{display_val}</div>",
                unsafe_allow_html=True
            )

    st.write("")

    # Row 3: Hit/Miss
    st.markdown("<p class='label-text'>Status (Hit/Miss)</p>", unsafe_allow_html=True)
    res_cols = st.columns(len(data))
    faults = 0
    for s_idx in range(curr + 1):
        is_hit = data[s_idx]['hit']
        status_char = "H" if is_hit else "M"
        status_bg = "hit-bg" if is_hit else "miss-bg"
        res_cols[s_idx].markdown(
            f"<div class='page-box {status_bg}'>{status_char}</div>",
            unsafe_allow_html=True
        )
        if not is_hit:
            faults += 1

    # Final Stats
    st.divider()
    sc1, sc2 = st.columns(2)
    sc1.metric("Page Faults", faults)
    sc2.metric("Page Hits", (curr + 1) - faults)

    if data[curr]['hit']:
        st.success(f"Step {curr+1}: Page {data[curr]['page']} already in memory (Hit!)")
    else:
        st.error(
            f"Step {curr+1}: Page {data[curr]['page']} loaded into "
            f"Frame {data[curr]['replaced_idx'] + 1} (Miss!)"
        )
