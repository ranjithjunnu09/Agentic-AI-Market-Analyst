"""
📈 Offline Agentic AI Analyst
Author: Ranjith J
Description:
A fully offline, self-improving AI agent using Ollama (Llama3 or Mistral),
LangChain, and ChromaDB for reasoning, memory, and reflection.
"""

# === Imports ===
import os
import time
import random
import datetime
import psutil
from ollama import chat
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


# =========================================================
# ⚙️ Auto Model Selector (based on available RAM)
# =========================================================
def choose_model():
    """Select best-suited model based on system memory."""
    total_ram_gb = psutil.virtual_memory().total / (1024 ** 3)
    if total_ram_gb < 8:
        return "mistral"          # lightweight 7B model
    elif total_ram_gb < 16:
        return "llama3.1:3b"      # medium model
    else:
        return "llama3"           # full-size model (requires 16GB+)
    

MODEL = "tinyllama"


# =========================================================
# 🧩 1. Initialization (Memory Setup)
# =========================================================
def init_memory():
    """Initialize persistent local memory for storing past events and analyses."""
    os.makedirs("memory", exist_ok=True)
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    return Chroma(
        persist_directory="memory",
        embedding_function=embeddings
    )


# =========================================================
# 👀 2. Perception Layer (Simulated Market Feed)
# =========================================================
def generate_market_event():
    """Simulate live BTC market price events."""
    price = 100.0
    while True:
        price += random.uniform(-3, 3)
        yield f"BTC price changed to {round(price, 2)} USD"
        time.sleep(3)


# =========================================================
# 🧠 3. Cognition Layer (Reasoning via Ollama)
# =========================================================
def analyze_event(event):
    """Analyze market data using Ollama model."""
    prompt = f"""
    You are an autonomous AI financial analyst.
    Analyze this market event and classify it as bullish, bearish, or neutral.
    Event: {event}
    Give reasoning in one concise sentence.
    """
    try:
        response = chat(model=MODEL, messages=[{"role": "user", "content": prompt}])
        if "message" in response:
            return response["message"]["content"]
        elif "content" in response:
            return response["content"]
        else:
            return str(response)
    except Exception as e:
        return f"⚠️ Error analyzing event using {MODEL}: {e}"


# =========================================================
# 💾 4. Memory Layer (Vector DB Storage)
# =========================================================
def store_memory(memory, event, analysis):
    """Store analyzed events into persistent vector memory."""
    try:
        memory.add_texts([f"Event: {event}\nAnalysis: {analysis}"])
    except Exception as e:
        print(f"⚠️ Memory store error: {e}")


# =========================================================
# ⚡ 5. Action Layer (Output Reports)
# =========================================================
def generate_report(event, analysis):
    """Print a structured market analysis report."""
    print("\n🧠 Agent Report")
    print(f"⏰ {datetime.datetime.now().strftime('%H:%M:%S')}")
    print(f"📊 Event: {event}")
    print(f"💬 Analysis: {analysis}")


# =========================================================
# 🔁 6. Reflection Layer (Self-Improvement)
# =========================================================
def reflect_on_recent(memory_log):
    """Reflect on the last few analyses for pattern or bias detection."""
    if len(memory_log) < 3:
        return "Not enough data to reflect yet."
    summary = "\n".join(memory_log[-5:])
    prompt = f"""
    You are a reflective AI analyst.
    Review the last few analyses:
    {summary}

    Identify any bias or repetitive reasoning.
    Suggest how to improve future decision accuracy in one short sentence.
    """
    try:
        response = chat(model=MODEL, messages=[{"role": "user", "content": prompt}])
        if "message" in response:
            return response["message"]["content"]
        elif "content" in response:
            return response["content"]
        else:
            return str(response)
    except Exception as e:
        return f"⚠️ Reflection error: {e}"


# =========================================================
# 🧩 7. Agent Brain Loop (Autonomous Execution)
# =========================================================
def run_agent(max_cycles=None):
    """Run the autonomous offline AI analyst agent."""
    print(f"🤖 Starting Offline Agentic AI Analyst using [{MODEL}]...\n")
    memory = init_memory()
    recent_log = []

    for i, event in enumerate(generate_market_event()):
        if max_cycles and i >= max_cycles:
            print("\n✅ Completed maximum cycles. Stopping agent.")
            break

        # Step 1: Think
        analysis = analyze_event(event)

        # Step 2: Act
        generate_report(event, analysis)

        # Step 3: Remember
        store_memory(memory, event, analysis)
        recent_log.append(f"Event: {event} → {analysis}")

        # Step 4: Reflect (every 5 cycles)
        if i > 0 and i % 5 == 0:
            reflection = reflect_on_recent(recent_log)
            print("\n🔁 Agent Reflection:")
            print(reflection)


# =========================================================
# 🚀 Entry Point
# =========================================================
if __name__ == "__main__":
    run_agent(max_cycles=10)  # set None for continuous mode
