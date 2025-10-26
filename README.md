# 🩺 Doctor Chatbot - AI-Powered Medical Assistant

An intelligent medical chatbot that assists users with medical questions and information using AI-powered responses from medical documents and web search integration.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

## ✨ Features

- 🤖 **AI-Powered Responses**: Uses Groq's Llama 3.1 70B model for intelligent responses
- 📚 **Knowledge Base**: Search through medical PDF documents using FAISS vector database
- 🌐 **Web Search Integration**: Falls back to Google search for additional information
- 🎯 **Health-Specific**: Only answers health and medical-related questions
- 💬 **Dual Interface**: Both web-based chat and command-line interface
- 🔒 **Secure**: API keys stored in environment variables

## 🎯 How It Works

### Architecture

```
User Query → Health Filter → FAISS Vector Search → LLM Processing → Response
                ↓ (if not found)
            Google Search → Additional Info → Response
```

### Working Principle

1. **Document Processing**:
   - Loads PDF medical documents from `data/` folder
   - Splits text into chunks (1000 chars with 200 char overlap)
   - Creates embeddings using HuggingFace sentence transformers
   - Stores in FAISS vector database for fast similarity search

2. **Query Processing**:
   - Checks if query is health-related using keyword matching
   - Searches vector database for relevant content
   - Uses Retrieval-Augmented Generation (RAG) with Groq LLM
   - Falls back to Google search if no relevant answer found

3. **Response Generation**:
   - Combines knowledge base results with AI reasoning
   - Formats response with "BrainWave AI" branding
   - Handles "I don't know" scenarios gracefully

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip or conda
- GROQ API key (required)

### Installation

#### Option 1: Using Conda (Recommended)

```bash
# Create conda environment
conda create -n doctorbot python=3.11 -y
conda activate doctorbot

# Install dependencies
pip install -r requirements.txt
```

#### Option 2: Using Python venv

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Configuration

1. **Create `.env` file** in the root directory:

```env
GROQ_API_KEY=your_groq_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
GOOGLE_CSE_ID=your_google_cse_id_here
LANGCHAIN_API_KEY=your_langchain_api_key_here
```

2. **Get API Keys**:

   - **GROQ API** (Required): https://console.groq.com/
   - **Google API** (Optional): https://console.cloud.google.com/
   - **LangChain API** (Optional): https://smith.langchain.com/

3. **Prepare Data**:
   - Add medical PDF files to the `data/` folder
   - The app will automatically process them on first run

### Running the Application

#### Web Interface (Recommended)

```bash
python app.py
```

Then open http://127.0.0.1:5000 in your browser

#### Command Line Interface

```bash
python app.py --cli
```

## 📁 Project Structure

```
DoctorChatbot/
├── app.py                 # Main Flask application
├── storage.py             # Core chatbot logic with AI and search
├── store_index.py         # FAISS vector database initialization
├── requirements.txt       # Python dependencies
├── setup.py               # Package setup
├── .env                   # API keys (create this)
├── .gitignore            # Git ignore rules
│
├── src/
│   ├── helper.py         # PDF loading and text processing
│   ├── prompt.py         # LLM prompt template
│   └── __init__.py
│
├── data/                 # Medical PDF documents (add your PDFs here)
├── faiss_index/         # Vector database (created automatically)
│
├── templates/
│   └── chat.html        # Web chat interface
│
├── research/
│   └── Mr_Bot.ipynb    # Original research notebook
│
└── README.md            # This file
```

## 🔧 Setup from Scratch

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/DoctorChatbot.git
cd DoctorChatbot
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Setup Environment

Create `.env` file with your API keys (see Configuration section above)

### Step 4: Add Medical Documents

Place your medical PDF files in the `data/` folder

### Step 5: Run the Application

```bash
python app.py
```

The first run will:
- Process all PDFs from `data/` folder
- Build FAISS vector index (may take 5-10 minutes)
- Save the index for future use

### Step 6: Start Chatting!

Open http://127.0.0.1:5000 and start asking medical questions

## 📝 Example Questions

- "What medicine should I take for a headache?"
- "Tell me about diabetes and its symptoms"
- "What are the side effects of paracetamol?"
- "Explain rheumatoid arthritis treatment options"
- "What is the dosage for aspirin?"

## 🔑 Dependencies

### Core Libraries

- `flask` - Web framework
- `langchain` - LLM framework
- `langchain-groq` - Groq integration
- `langchain-community` - Community tools
- `faiss-cpu` - Vector database
- `sentence-transformers` - Text embeddings
- `pypdf` - PDF processing
- `python-dotenv` - Environment variables

### Full List

See `requirements.txt` for complete list of dependencies.

## 🛠️ Technologies Used

- **Frontend**: HTML, CSS, JavaScript, Flask Templates
- **Backend**: Python, Flask
- **AI/ML**: 
  - Groq (Llama 3.1 70B)
  - LangChain
  - HuggingFace Transformers
  - FAISS Vector Database
- **Search**: Google Custom Search API
- **Embeddings**: Sentence Transformers (all-MiniLM-L6-v2)

## 📊 Key Components

### 1. Vector Database (FAISS)

- Converts documents to embeddings
- Enables semantic search
- Fast similarity matching
- Auto-loaded on startup

### 2. Retrieval-Augmented Generation (RAG)

- Combines document retrieval with LLM generation
- Provides context-aware responses
- Handles out-of-scope questions

### 3. Health Query Filter

- Keyword-based filtering
- Ensures medical focus
- Prevents off-topic responses

### 4. Fallback Search

- Google Search integration
- Additional context when needed
- Structured agent-based search

## 🐛 Troubleshooting

### Issue: Module not found

```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: API key errors

- Check `.env` file exists in root directory
- Verify API keys are correct
- Ensure no extra spaces in `.env` file

### Issue: FAISS index not found

- Let the app run on first launch to build index
- Or manually trigger from `store_index.py`

### Issue: PDFs not loading

- Check `data/` folder contains PDF files
- Verify file permissions
- Check for corrupted PDFs

### Issue: Import errors

```bash
# Update langchain packages
pip install --upgrade langchain langchain-community langchain-core
```

## 🚧 Future Enhancements

- [ ] Support for more document formats (Word, TXT)
- [ ] Multi-language support
- [ ] Voice interface
- [ ] Medication interaction checker
- [ ] Symptom checker with confidence scores
- [ ] Integration with medical databases
- [ ] User history and favorites
- [ ] Export chat history


