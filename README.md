# 🤖 Agentic AI Market Analyst

> A fully **offline autonomous AI analyst** that simulates market activity, performs intelligent reasoning using **Ollama**, and visualizes results through an interactive **Streamlit dashboard** with real-time charts.

---

### 🧠 Overview

**Agentic AI Market Analyst** is a self-improving, AI-powered financial analysis system that uses **local LLMs (TinyLlama / Mistral)** via **Ollama**.  
It simulates Bitcoin (BTC) price movements, performs real-time reasoning, and visualizes the data through dynamic charts (Candlestick, Line, or OHLC).

💹 **Built by:** Ranjith J (Junnu)  
🚀 **Powered by:** Python, LangChain, Ollama, and Streamlit  
🧩 **Fully Offline:** Works without any internet model calls  

---

## 🌟 Features

✅ **Autonomous AI Market Simulation**  
Simulates BTC price movements in real-time and performs AI-driven analysis.

✅ **Offline Intelligence**  
Uses locally hosted Ollama models like `tinyllama` or `mistral`.

✅ **Interactive Dashboard**  
View live market activity through **Streamlit + Plotly** with multiple chart styles:
- 📊 Candlestick  
- 📈 Line  
- 🧩 OHLC  

✅ **AI Reflection System**  
The agent periodically reflects on its analyses to identify bias or trends.

✅ **Customizable Controls**  
Pause, resume, and clear memory directly from the dashboard.

---

## 🧰 Tech Stack

| Component | Technology |
|------------|-------------|
| 🧠 LLM Engine | Ollama (TinyLlama / Mistral) |
| 🔗 Framework | LangChain |
| 💾 Vector Store | Chroma / SQLite |
| 🎨 UI Framework | Streamlit + Plotly |
| 🐍 Language | Python 3.11+ |

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/ranjithjunnu09/Agentic-AI-Market-Analyst.git
cd Agentic-AI-Market-Analyst
2️⃣ Create and Activate a Virtual Environment
bash
Copy code
python -m venv venv
# Activate:
venv\Scripts\activate  # (on Windows)
source venv/bin/activate  # (on macOS/Linux)
3️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Pull Ollama Model
bash
Copy code
ollama pull tinyllama
5️⃣ Run the Dashboard
bash
Copy code
streamlit run ui_agent.py
Then open the local Streamlit URL displayed (e.g., http://localhost:8501).

💹 Dashboard Preview
You’ll see:

Real-time BTC simulation chart

AI reasoning for each price event

Reflection summaries

Chart pattern selector (Candlestick, Line, OHLC)

📸 (You can add a screenshot here later)

markdown
Copy code
![Dashboard Screenshot](https://user-images.githubusercontent.com/your-image.png)
🧩 Folder Structure
bash
Copy code
Agentic-AI-Market-Analyst/
│
├── agent.py                  # Core agent logic (offline autonomous analyst)
├── ui_agent.py               # Streamlit dashboard with chart selector
├── requirements.txt          # Project dependencies
├── .gitignore                # Ignored folders (venv, memory, cache)
└── README.md                 # Project documentation
🚀 Future Enhancements
📈 Add multi-agent system (Analyst, Reporter, Risk Evaluator)

💬 Voice alerts or notifications

🌐 Live crypto data integration (Binance / Coinbase)

🧠 Memory-based trend forecasting

💬 Author
👨‍💻 Ranjith J (Junnu)
Autonomous Intelligence Developer
🔗 GitHub Profile
