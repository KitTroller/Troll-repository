import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Ερώτηση", layout="centered")

st.title("Important Question")

# Session state controls button size
if "yes_size" not in st.session_state:
    st.session_state.yes_size = 20

# YES button that grows
yes_clicked = st.button("YES", key="yes")

# Apply dynamic styling to YES button
st.markdown(f"""
<style>
div[data-testid="stButton"] > button[kind="secondary"] {{
    font-size: {st.session_state.yes_size}px;
    padding: {st.session_state.yes_size/2}px {st.session_state.yes_size}px;
}}
</style>
""", unsafe_allow_html=True)

if yes_clicked:
    st.balloons()
    st.success("Προφανώς, συγκεντρώσου.")

components.html("""
<style>

body {
    overflow:hidden;
}

#noBtn {
    position:absolute;
    padding:12px 24px;
    font-size:18px;
    background-color:#ff4b4b;
    color:white;
    border:none;
    border-radius:10px;
    cursor:pointer;
}

</style>

<div style="text-align:center; margin-top:20px;">
    <h2>Είναι ο Πράππας Gay;</h2>
    <button id="noBtn">No</button>
</div>

<script>

const btn = document.getElementById("noBtn");

let scale = 1;

btn.addEventListener("mouseover", function() {

    // shrink button
    scale *= 0.85;
    btn.style.transform = `scale(${scale})`;

    // move randomly
    const x = Math.random() * (window.innerWidth - 120);
    const y = Math.random() * (window.innerHeight - 80);

    btn.style.left = x + "px";
    btn.style.top = y + "px";

});

</script>
""", height=550)
