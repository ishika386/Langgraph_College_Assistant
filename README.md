# 🎓 LangGraph College Assistant

An AI-powered college assistant built using **LangGraph**, **LangChain**, **Groq**, and **Streamlit**. The assistant intelligently routes user queries to the appropriate knowledge source using conditional workflows and Retrieval-Augmented Generation (RAG).

## ✨ Features

* 📘 Answers academic queries using a college handbook.
* 💰 Handles fee-related questions using a fee structure document.
* 🧠 Uses **conditional routing** to classify queries into:

  * Academic
  * Fee
  * General
* 🔍 Retrieval-Augmented Generation (RAG) with **FAISS** vector search.
* 🎓 Personalized responses based on the selected student programme.
* 💬 Clean and interactive Streamlit chat interface.

## 🛠️ Tech Stack

* **Python**
* **LangGraph**
* **LangChain**
* **Groq**
* **HuggingFace Embeddings** 
* **FAISS**
* **Streamlit**

## 📂 Project Structure

```text
LangGraph_College_Assistant/
├── app.py
├── conditional_RAG.py
├── academics_handbook.pdf
├── fee_structure.pdf
├── requirements.txt
├── .env.example
└── README.md
```

## 🚀 Installation

1. Clone the repository.
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file and add your Groq API key:

```env
GROQ_API_KEY=your_api_key_here
```

4. Run the application:

```bash
streamlit run app.py
```

## 📌 How It Works

1. The user selects their programme.
2. The assistant classifies the query as **Academic**, **Fee**, or **General**.
3. Academic and fee queries are answered using **RAG** over the relevant PDF documents.
4. General queries are answered directly by the LLM.
5. The final response is displayed in an interactive chat interface.

## 📖 Note

The PDF documents included in this project are **sample documents** used for demonstrating the RAG workflow. The project is designed to work with any college handbook or fee structure by replacing the source PDFs.

## 🔮 Future Improvements

* Conversation memory
* Source citations for retrieved answers
* Multi-document support
* Chat history persistence
* Admin panel for uploading new documents

---

⭐ If you found this project useful, consider giving it a star!
