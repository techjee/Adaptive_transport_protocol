import streamlit as st
import time
import random
import streamlit.components.v1 as components
import pandas as pd

st.set_page_config(layout="wide")

st.title("Adaptive vs Sliding Window Protocol — Visual Simulation")

# ---------- Sidebar ----------
loss = st.sidebar.slider("Packet Loss (%)", 0, 50, 10)
message = st.sidebar.text_input(
    "Message",
    "this is a sample message to test adaptive protocol behavior"
)
run = st.sidebar.button("Run Simulation")

col1, col2 = st.columns(2)

# ---------- Animation ----------
def render_animation(packets_html):
    components.html(f"""
    <html>
    <head>
    <style>
    .pipeline {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-top: 10px;
    }}

    .node {{
        width: 20%;
        padding: 8px;
        text-align: center;
        border-radius: 6px;
        border: 1px solid #aaa;
        font-size: 13px;
    }}

    .sender {{ background-color: #e3f2fd; }}
    .network {{
        background-color: #eeeeee;
        width: 60%;
        height: 70px;
        position: relative;
        border-radius: 8px;
    }}
    .receiver {{ background-color: #e8f5e9; }}

    .packet {{
        width: 12px;
        height: 12px;
        border-radius: 50%;
        position: absolute;
        top: 28px;
        animation: move 1s linear;
    }}

    @keyframes move {{
        0% {{ left: 0%; }}
        100% {{ left: 95%; }}
    }}
    </style>
    </head>

    <body>
    <div class="pipeline">
        <div class="node sender">Sender</div>

        <div class="node network">
            {packets_html}
        </div>

        <div class="node receiver">Destination</div>
    </div>
    </body>
    </html>
    """, height=120)


# ---------- Simulation ----------
def simulate(mode, container):

    words = message.split()
    window = 4 if mode == "Sliding" else 1

    anim_placeholder = container.empty()
    status_placeholder = container.empty()

    logs = []
    results = []

    for word in words:

        packets_html = ""

        # MULTIPLE PACKETS (WINDOW EFFECT)
        for i in range(window):
            drop = random.randint(0, 100) < (loss + window * 2)
            color = "red" if drop else "green"

            packets_html += f"""
            <div class="packet" style="background:{color}; left:{i*14}px;"></div>
            """

        # SINGLE PIPELINE
        html = f"""
        <div>
            <div style="margin-bottom:6px;">
                <b>Mode:</b> {mode} | <b>Window:</b> {window}
            </div>
        </div>
        """

        anim_placeholder.markdown(html, unsafe_allow_html=True)
        render_animation(packets_html)

        # ---------- LOGIC ----------
        if random.randint(0, 100) < loss:
            status = "DROP"
            logs.append(f"DROP: {word}")
            results.append((word, "Dropped"))

            if mode == "Adaptive":
                window = max(1, window // 2)
        else:
            status = "ACK"
            logs.append(f"ACK: {word}")
            results.append((word, "Delivered"))

            if mode == "Adaptive":
                window += 1

        if mode == "Sliding":
            window = 4

        # STATUS DISPLAY
        status_placeholder.markdown(
            f"""
            <div style="margin-top:10px; padding:6px; border:1px solid #444;">
                <b>Packet:</b> {word} <br>
                <b>Status:</b> {status} <br>
                <b>Window:</b> {window}
            </div>
            """,
            unsafe_allow_html=True
        )

        time.sleep(0.6)

    # ---------- METRICS ----------
    total = len(words)
    drops = sum(1 for _, r in results if r == "Dropped")

    container.markdown("### Final Metrics")

    m1, m2, m3 = container.columns(3)
    m1.metric("Final Window", window)
    m2.metric("Packets Sent", total)
    m3.metric("Loss (%)", f"{(drops/total)*100:.1f}")

    # ---------- FINAL SUMMARY ----------
    container.markdown("### Packet Delivery Summary")

    df = pd.DataFrame(results, columns=["Packet", "Status"])
    container.table(df)


# ---------- RUN ----------
if run:

    with col1:
        st.subheader("Sliding Window")
        simulate("Sliding", col1)

    with col2:
        st.subheader("Adaptive (AIMD)")
        simulate("Adaptive", col2)

# ---------- Footer ----------
st.markdown("---")
st.caption("Transport Protocol Simulation with Dynamic Congestion Control")