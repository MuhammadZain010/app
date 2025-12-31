def load_css(st):
    st.markdown("""
    <style>
    .page-box {
        display: flex; align-items: center; justify-content: center;
        height: 45px; width: 45px;
        border: 2px solid #333;
        border-radius: 5px;
        font-weight: bold;
        font-size: 18px;
        color: black;
        margin: auto;
    }
    .hit-bg { background-color: #2ecc71; color: white; border: none; }
    .miss-bg { background-color: #e74c3c; color: white; border: none; }
    .current-bg { background-color: #f1c40f; color: black; border: 3px solid #000; }
    .empty-bg { background-color: #f8f9fa; color: #999; border: 1px dashed #ccc; }
    .replaced-bg { background-color: #e84393; color: white; }
    .label-text { text-align: center; font-weight: bold; color: #555; }
    </style>
    """, unsafe_allow_html=True)
