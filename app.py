import streamlit as st
import pandas as pd
import time
import matplotlib.pyplot as plt
import random

st.set_page_config(page_title="CPU Scheduling Simulator", layout="wide")

st.title("🎬 Live CPU Scheduling Simulation – SJF (Non-Preemptive)")
st.write("Watch the CPU executing processes with a full animated Gantt chart!")

# ------------------ Input Section ------------------
num = st.number_input("Number of processes", min_value=1, max_value=10, value=4)

process_data = []
for i in range(num):
    col1, col2 = st.columns(2)
    b = col1.number_input(f"Burst time of P{i+1}", min_value=1, value=4)
    a = col2.number_input(f"Arrival time of P{i+1}", min_value=0, value=i)
    process_data.append([f"P{i+1}", a, b])

df = pd.DataFrame(process_data, columns=["Process", "Arrival", "Burst"])
st.write("### Input Table")
st.dataframe(df)

# Unique colors for each process
color_map = {}
for p in df["Process"]:
    color_map[p] = (random.random(), random.random(), random.random())  # RGB tuple


# ------------------ Simulation Function ------------------
def sjf_sim(df):

    df = df.copy()
    df["Remaining"] = df["Burst"]
    df["Start"] = -1
    df["Finish"] = -1

    time_now = 0
    completed = 0
    n = len(df)

    gantt_full = []  # store (pid, start, finish)

    progress_area = st.empty()
    chart_area = st.empty()

    # Keep track of bars drawn so far
    bars_drawn = []

    while completed < n:

        available = df[(df["Arrival"] <= time_now) & (df["Remaining"] > 0)]

        if available.empty:
            with progress_area.container():
                st.subheader(f"⏳ CPU Idle at time {time_now}")
            time.sleep(0.5)
            time_now += 1
            continue

        # Select shortest burst
        p = available.sort_values("Burst").iloc[0]
        pid = p["Process"]

        start = time_now
        finish = time_now + p["Burst"]

        df.loc[df["Process"] == pid, "Start"] = start
        df.loc[df["Process"] == pid, "Finish"] = finish
        df.loc[df["Process"] == pid, "Remaining"] = 0

        # Animation – update step-by-step
        for t in range(start, finish + 1):

            with progress_area.container():
                st.subheader(f"🟢 Running: **{pid}**")
                st.write(f"Time: {t}")

            # Draw full Gantt chart with all past bars
            fig, ax = plt.subplots(figsize=(12, 2))

            # Draw already completed bars
            for (pp, s, f) in bars_drawn:
                ax.barh("CPU", f - s, left=s, color=color_map[pp], edgecolor="black")
                ax.text(s + (f - s)/2, 0, pp, ha="center", va="center", color="white")

            # Draw growing bar of current process
            ax.barh("CPU", t - start, left=start, color=color_map[pid], edgecolor="black")
            ax.text(start + max((t - start)/2, 0.1), 0, pid, ha="center", va="center", color="white")

            ax.set_xlim(0, finish + 2)
            ax.set_yticks([])
            ax.set_xlabel("Time")
            ax.set_title("Live Gantt Chart Simulation")

            chart_area.pyplot(fig)
            plt.close(fig)
            time.sleep(0.5)

        # After process completes, add final bar
        bars_drawn.append((pid, start, finish))
        gantt_full.append((pid, start, finish))

        time_now = finish
        completed += 1

    return df, gantt_full


# ------------------ Run Simulation ------------------
if st.button("Start Simulation 🚀"):
    result, gantt = sjf_sim(df)

    result["Waiting"] = result["Finish"] - result["Arrival"] - result["Burst"]
    result["Turnaround"] = result["Finish"] - result["Arrival"]

    st.success("Simulation Complete!")

    st.write("### Final Result Table")
    st.dataframe(result)

    # Final full Gantt chart
    st.write("### 🟦 Final Complete Gantt Chart")

    fig, ax = plt.subplots(figsize=(12, 2))
    for (pid, start, finish) in gantt:
        ax.barh("CPU", finish - start, left=start, color=color_map[pid], edgecolor="black")
        ax.text(start + (finish - start)/2, 0, pid, ha="center", va="center", color="white")

    ax.set_xlabel("Time")
    ax.set_yticks([])
    ax.set_title("Final Gantt Chart — SJF (Non-Preemptive)")
    st.pyplot(fig)
    plt.close(fig)   # <-- VERY IMPORTAN