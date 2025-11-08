"""
💹 Advanced AI Market Analyst Dashboard
Author: Ranjith J (Junnu)
Description:
An advanced offline AI trading analyst dashboard powered by Ollama.
Features: Candlestick chart, MA indicators, reflection, data persistence & controls.
"""

import streamlit as st
import plotly.graph_objects as go
import random, time, datetime, os, sqlite3
import pandas as pd
from ollama import chat

# ========== CONFIG ==========
MODEL_FALLBACK = ["llama3.1:3b", "mistral", "tinyllama"]
UPDATE_INTERVAL = 3
MAX_CANDLES = 60
DB_PATH = "market_memory.db"

# ========== STREAMLIT SETUP ==========
st.set_page_config(
    page_title="🤖 Agentic AI Market Analyst",
    layout="wide",
    page_icon="🤖"
)

st.title("🤖📊 Agentic AI Market Analyst")
st.markdown("### Autonomous Offline AI that simulates and analyzes BTC market trends with intelligence and visualization.")

col_chart, col_controls = st.columns([3, 1])

# ========== STATE INIT ==========
if "running" not in st.session_state:
    st.session_state.running = False
if "data" not in st.session_state:
    st.session_state.data = []
if "logs" not in st.session_state:
    st.session_state.logs = []
if "price" not in st.session_state:
    st.session_state.price = 100.0

# ========== DATABASE SETUP ==========
def init_db():
    if not os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS market_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                time TEXT,
                open REAL,
                high REAL,
                low REAL,
                close REAL,
                analysis TEXT
            );
        """)
        conn.commit()
        conn.close()

init_db()

# ========== MODEL SELECTION ==========
def select_model():
    """Auto-selects the smallest available model."""
    for m in MODEL_FALLBACK:
        try:
            chat(model=m, messages=[{"role": "user", "content": "ping"}])
            return m
        except Exception:
            continue
    return "tinyllama"

MODEL = select_model()

# ========== AI FUNCTIONS ==========
def analyze_event(event):
    """Analyze market event using Ollama."""
    prompt = f"""
    You are an autonomous AI market analyst.
    Analyze this BTC candle and determine if the trend is bullish, bearish, or neutral.
    Event: {event}
    Provide reasoning in one concise sentence.
    """
    try:
        response = chat(model=MODEL, messages=[{"role": "user", "content": prompt}])
        return response.get("message", {}).get("content", "No response")
    except Exception as e:
        return f"⚠️ AI Error: {e}"

def reflect_on_recent(logs):
    """Meta-reflection on recent analyses."""
    if len(logs) < 5:
        return "Not enough data to reflect yet."
    summary = "\n".join([f"{l['event']} → {l['analysis']}" for l in logs[-5:]])
    prompt = f"""
    Review these recent analyses:
    {summary}
    Identify any bias or pattern, and suggest one improvement for future accuracy.
    """
    try:
        response = chat(model=MODEL, messages=[{"role": "user", "content": prompt}])
        return response.get("message", {}).get("content", "No reflection")
    except Exception as e:
        return f"⚠️ Reflection Error: {e}"

# ========== CANDLE GENERATION ==========
def generate_candle():
    last_close = st.session_state.price
    open_price = last_close
    high = open_price + random.uniform(0.5, 2)
    low = open_price - random.uniform(0.5, 2)
    close = random.uniform(low, high)
    st.session_state.price = close
    return {
        "time": datetime.datetime.now(),
        "open": round(open_price, 2),
        "high": round(high, 2),
        "low": round(low, 2),
        "close": round(close, 2)
    }

def update_chart():
    """Simulate one market tick."""
    candle = generate_candle()
    event = f"BTC candle closed at {candle['close']} USD"
    analysis = analyze_event(event)

    # Save to memory
    st.session_state.data.append(candle)
    st.session_state.logs.append({"time": candle["time"], "event": event, "analysis": analysis})

    # Persist to DB
    conn = sqlite3.connect(DB_PATH)
    conn.execute("INSERT INTO market_log (time, open, high, low, close, analysis) VALUES (?, ?, ?, ?, ?, ?)",
                 (candle["time"].strftime("%H:%M:%S"), candle["open"], candle["high"], candle["low"], candle["close"], analysis))
    conn.commit()
    conn.close()

# ========== CHART DRAWING ==========
def draw_chart(chart_type):
    df = pd.DataFrame(st.session_state.data[-MAX_CANDLES:])
    if df.empty:
        return

    df["MA5"] = df["close"].rolling(window=5).mean()
    df["MA10"] = df["close"].rolling(window=10).mean()

    fig = go.Figure()

    if chart_type == "Candlestick":
        fig.add_trace(go.Candlestick(
            x=df["time"], open=df["open"], high=df["high"],
            low=df["low"], close=df["close"],
            increasing_line_color="green",
            decreasing_line_color="red",
            name="BTC/USD"
        ))
    elif chart_type == "Line":
        fig.add_trace(go.Scatter(
            x=df["time"], y=df["close"],
            mode="lines+markers", name="BTC Price (USD)"
        ))
    elif chart_type == "OHLC":
        fig.add_trace(go.Ohlc(
            x=df["time"], open=df["open"], high=df["high"],
            low=df["low"], close=df["close"],
            increasing_line_color="green",
            decreasing_line_color="red",
            name="BTC/USD"
        ))

    # Add moving averages (optional for Candlestick & OHLC)
    if chart_type != "Line":
        fig.add_trace(go.Scatter(x=df["time"], y=df["MA5"], mode="lines", name="MA5", line=dict(width=1.5)))
        fig.add_trace(go.Scatter(x=df["time"], y=df["MA10"], mode="lines", name="MA10", line=dict(width=1.5, dash="dot")))

    fig.update_layout(
        template="plotly_dark",
        title=f"{chart_type} Pattern View — BTC/USD Market Simulation",
        xaxis_title="Time",
        yaxis_title="Price (USD)",
        height=600,
        xaxis_rangeslider_visible=False,
    )
    col_chart.plotly_chart(fig, use_container_width=True)

# ========== CONTROL PANEL ==========
with col_controls:
    st.subheader("⚙️ Controls")

    # --- Start / Pause Buttons ---
    if st.button("▶️ Start Simulation", use_container_width=True):
        st.session_state.running = True
    if st.button("⏸️ Pause Simulation", use_container_width=True):
        st.session_state.running = False

    # --- Chart Type Selector ---
    chart_type = st.selectbox(
        "📊 Choose Chart Pattern:",
        ["Candlestick", "Line", "OHLC"],
        index=0
    )

    # --- Clear Memory Button ---
    if st.button("🗑️ Clear Memory", use_container_width=True):
        st.session_state.data.clear()
        st.session_state.logs.clear()
        if os.path.exists(DB_PATH):
            os.remove(DB_PATH)
        init_db()
        st.success("Cleared all data.")

    st.markdown("---")
    st.markdown("### 🧠 AI Reflection")
    if st.session_state.logs:
        if len(st.session_state.logs) % 10 == 0:
            reflection = reflect_on_recent(st.session_state.logs)
            st.info(reflection)

    st.markdown("---")
    st.markdown("### Recent AI Analyses")
    for log in st.session_state.logs[-6:][::-1]:
        st.markdown(f"**⏰ {log['time'].strftime('%H:%M:%S')}** — {log['event']}  \n💬 {log['analysis']}")

# ========== MAIN LOOP ==========
while st.session_state.running:
    update_chart()
    draw_chart(chart_type)
    time.sleep(UPDATE_INTERVAL)
