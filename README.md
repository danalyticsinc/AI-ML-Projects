# 🧠 Multi-Agentic RAG AI Research Scientist

A **Multi-Agentic Retrieval-Augmented Generation (RAG)** system designed to act like an **AI Research Scientist**.  
This project uses multiple intelligent agents to **search, retrieve, reason, rerank, and validate** research information from documents and the web.

---

## 🚀 Features

- 🔍 **Multi-Agent Architecture**
  - Search Agent
  - Retrieval Agent
  - Reasoning Agent
  - Reranking Agent
  - Safety Agent
  - Ingestion Agent
  - Planner Agent

- 📄 **PDF & Document Ingestion**
- 🧠 **LLM-powered Reasoning**
- 📊 **Evaluation Framework**
- 🖥️ **Streamlit UI**
- 🔗 **API Support**
- 📈 **Monitoring & Logging**
- 🔐 **Environment-based Configuration**

---

## 🏗️ Project Structure

```bash
Multi-Agentic-RAG-AI-Research-Scientist/
│
├── agents/                 # Core AI agents
│   ├── ingestion.py
│   ├── planner.py
│   ├── reasoning.py
│   ├── rerank.py
│   ├── retrieval.py
│   ├── safety.py
│   └── search.py
│
├── prompts/                # Prompt templates
│   ├── planner_prompt.txt
│   ├── reasoning_prompt.txt
│   ├── rerank_prompt.txt
│   └── safety_prompt.txt
│
├── utils/                  # Utility functions
│   ├── embeddings.py
│   ├── groq_client.py
│   ├── monitoring.py
│   ├── pdf_utils.py
│   └── vector_store.py
│
├── evaluation/             # Evaluation framework
│   ├── expected_papers.json
│   ├── test_queries.json
│   └── run_eval.py
│
├── api.py                  # API endpoints
├── orchestrator.py         # Agent orchestration logic
├── streamlit_app.py        # Streamlit UI
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
└── README.md
⚙️ Installation
1️⃣ Clone the Repository
git clone https://github.com/your-username/Multi-Agentic-RAG-AI-Research-Scientist.git
cd Multi-Agentic-RAG-AI-Research-Scientist
2️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
🔐 Environment Setup
Copy .env.example to .env

Add your API keys and configuration values

GROQ_API_KEY=your_api_key_here
EMBEDDING_MODEL=your_model_name
▶️ Running the Application
Run Streamlit App
streamlit run streamlit_app.py
Run API Server
python api.py
🧪 Evaluation
To run evaluation tests:

python evaluation/run_eval.py
This compares generated outputs with expected research papers and queries.

🧠 How It Works
Planner Agent breaks the user query into steps

Search Agent finds relevant sources

Retrieval Agent fetches documents

Rerank Agent prioritizes best results

Reasoning Agent synthesizes answers

Safety Agent validates responses

📌 Use Cases
AI Research Assistant

Academic Paper Discovery

Enterprise Knowledge Search

RAG-based Chatbots

Multi-Agent AI Experiments

🛠️ Tech Stack
Python

LLMs (Groq / OpenAI compatible)

Vector Databases

Streamlit

RAG Architecture

Multi-Agent Systems

📄 License
This project is licensed under the MIT License.

🙌 Contributions
Contributions are welcome!
Feel free to fork the repo and submit a pull request.

📬 Contact
For questions or collaborations, please reach out via GitHub Issues.

Happy Building 🚀
