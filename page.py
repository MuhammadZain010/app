import streamlit as st

st.set_page_config(page_title="FIFO Page Replacement", layout="wide")
st.title("FIFO Page Replacement")
st.markdown("---")

# Sidebar
ref_string = st.sidebar.text_input("Reference String (comma-separated)", "7,0,1,2,0,3,0,4,2,3,0,3,0,3,2,1,2,0,1,7,0,1")
num_frames = st.sidebar.number_input("Number of Frames", min_value=1, max_value=10, value=3)
speed = st.sidebar.slider("Animation Speed (seconds)", 0.3, 3.0, 1.0, 0.1)

pages = [x.strip() for x in ref_string.split(",")]

# FIFO Simulation
def fifo_sim(pages, frames_num):
    frames = [None]*frames_num
    queue = []
    steps = []
    faults = 0
    for page in pages:
        hit = page in frames
        replaced = None
        replaced_index = None
        if not hit:
            faults += 1
            if None in frames:
                idx = frames.index(None)
                frames[idx] = page
                queue.append(page)
                replaced_index = idx
            else:
                replaced = queue.pop(0)
                idx = frames.index(replaced)
                frames[idx] = page
                queue.append(page)
                replaced_index = idx
        steps.append({
            "page": page, 
            "frames": frames.copy(), 
            "hit": hit, 
            "replaced": replaced, 
            "replaced_index": replaced_index
        })
    return steps, faults

# Initialize session state
if 'current_step' not in st.session_state:
    st.session_state.current_step = 0
if 'steps' not in st.session_state:
    st.session_state.steps = []
if 'total_faults' not in st.session_state:
    st.session_state.total_faults = 0

# Start simulation
if st.button("Start Simulation"):
    st.session_state.steps, st.session_state.total_faults = fifo_sim(pages, num_frames)
    st.session_state.current_step = 0

# Step navigation
if st.session_state.steps:
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("⏮️ Previous Step"):
            if st.session_state.current_step > 0:
                st.session_state.current_step -= 1
    with col2:
        st.markdown(f"### Step {st.session_state.current_step + 1} / {len(st.session_state.steps)}")
    with col3:
        if st.button("⏭️ Next Step"):
            if st.session_state.current_step < len(st.session_state.steps) - 1:
                st.session_state.current_step += 1

    step = st.session_state.steps[st.session_state.current_step]

    # Page reference
    st.markdown("### Page References")
    ref_html = "<div style='display:flex; justify-content:center; margin-bottom:15px;'>"
    ref_html += "<div style='margin-right:10px; font-weight:bold; min-width:100px; text-align:center;'>Page Ref</div>"
    for idx, s in enumerate(st.session_state.steps):
        color = "#ffeb3b" if idx == st.session_state.current_step else "#e3f2fd"
        ref_html += f"<div style='margin:2px; padding:10px; border:2px solid #333; min-width:50px; text-align:center; background-color:{color}; color:black;'>{s['page']}</div>"
    ref_html += "</div>"
    st.markdown(ref_html, unsafe_allow_html=True)

    # Frames visualization
    st.markdown("### Frames State")
    for i in range(num_frames):
        row_html = "<div style='display:flex; justify-content:center; margin-bottom:5px;'>"
        row_html += f"<div style='margin-right:10px; font-weight:bold; min-width:100px; text-align:center;'>Frame {i+1}</div>"
        for idx, s in enumerate(st.session_state.steps[:st.session_state.current_step + 1]):
            val = s["frames"][i] if s["frames"][i] is not None else ""
            # Highlight box if this frame is being replaced (on Miss)
            if not s["hit"] and s["replaced_index"] == i:
                bg = "#f48fb1"  # pink for replaced frame
            else:
                bg = "#90caf9" if val else "#fff"
            row_html += f"<div style='margin:2px; padding:10px; border:2px solid #333; min-width:50px; text-align:center; background-color:{bg};color:black;'>{val}</div>"
        row_html += "</div>"
        st.markdown(row_html, unsafe_allow_html=True)

    # Hit / Miss row
    status_html = "<div style='display:flex; justify-content:center; margin-top:10px;'>"
    status_html += "<div style='margin-right:10px; font-weight:bold; min-width:100px; text-align:center;'>Status</div>"
    for s in st.session_state.steps[:st.session_state.current_step + 1]:
        color = "#4caf50" if s["hit"] else "#f44336"
        text = "Hit" if s["hit"] else "Miss"
        status_html += f"<div style='margin:2px; padding:10px; border:2px solid #333; min-width:50px; text-align:center; color:white; background-color:{color};'>{text}</div>"
    status_html += "</div>"
    st.markdown(status_html, unsafe_allow_html=True)

    # Total page faults
    st.markdown(f"### Total Page Faults So Far: {sum(1 for s in st.session_state.steps[:st.session_state.current_step + 1] if not s['hit'])}")
