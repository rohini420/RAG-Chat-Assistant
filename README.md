# 📝 RAG Chat Assistant

A Retrieval Augmented Generation (RAG) chat assistant that indexes Wikipedia pages and provides intelligent question-answering through a ReAct agent powered by GPT.

## 🎯 Project Overview

This project demonstrates building a complete RAG pipeline that:
- **Indexes** any Wikipedia page(s) chosen by the user
- **Queries** the indexed content via a ReAct agent powered by OpenAI GPT
- **Provides** a simple interactive UI using Chainlit

The assistant combines the power of semantic search with large language models to provide accurate, grounded responses based on specific Wikipedia content.

## 🛠️ Technical Stack

- **Backend**: Python 3.8+
- **LLM Framework**: LlamaIndex
- **Frontend**: Chainlit
- **LLM Provider**: OpenAI GPT-3.5-turbo/GPT-4
- **Data Source**: Wikipedia
- **Vector Storage**: In-memory vector index
- **Agent**: ReAct (Reasoning + Acting)

## 🚀 Features

- **Dynamic Content Indexing**: Index any Wikipedia page on demand
- **Semantic Search**: Vector-based retrieval for relevant content chunks
- **ReAct Agent**: Intelligent reasoning loop that decides when to search vs. generate
- **Interactive UI**: Real-time chat interface with settings panel
- **Secure API Key Management**: YAML-based configuration (no hardcoded secrets)

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API key with billing enabled
- Git (for cloning the repository)

## 🔧 Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd rag-chat-assistant
   ```

2. **Create and activate virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API keys**:
   Create `apikeys.yml` in the project root:
   ```yaml
   openai_api_key: "sk-your-openai-api-key-here"
   ```

## 📦 Dependencies

The project uses carefully pinned versions to avoid dependency conflicts:

```txt
chainlit==1.1.402
pydantic==2.8.2
llama-index
wikipedia
pyyaml
openai
```

## 🏃‍♂️ Quick Start

1. **Launch the application**:
   ```bash
   chainlit run chat_agent.py
   ```

2. **Open your browser** to the displayed URL (typically `http://localhost:8000`)

3. **Configure settings**:
   - Select your preferred model (gpt-3.5-turbo recommended)
   - Enter Wikipedia pages to index (e.g., "please index: London, Paris")

4. **Start chatting**: Ask questions about the indexed content!

## 💡 Usage Examples

### Indexing Content
In the settings panel, enter:
```
please index: 2023 United States banking crisis
```

### Sample Queries
- "What caused the banking crisis in 2023?"
- "Which banks were affected?"
- "What was the government response?"
- "How did this compare to 2008 financial crisis?"

## 🏗️ Project Structure

```
rag-chat-assistant/
├── chat_agent.py          # Main Chainlit application
├── requirements.txt       # Python dependencies
├── apikeys.yml           # API key configuration (create this)
├── .venv/                # Virtual environment
└── README.md             # This file
```

## 🔍 How It Works

### 1. Content Indexing
- Uses `WikipediaReader` to fetch page content
- Splits text into chunks (150 tokens, 45 overlap)
- Creates vector embeddings using OpenAI embeddings
- Stores in `VectorStoreIndex` for fast retrieval

### 2. Query Processing
- User question triggers ReAct agent
- Agent decides whether to search indexed content or use general knowledge
- Retrieves relevant chunks using semantic similarity
- Generates grounded response using retrieved context

### 3. User Interface
- Chainlit provides real-time chat interface
- Settings panel for model selection and content indexing
- Streaming responses for better user experience

## 🐛 Troubleshooting

### Common Issues

**FileNotFoundError: apikeys.yml**
- Ensure `apikeys.yml` exists in project root
- Check file permissions and YAML syntax

**401 Invalid API Key**
- Verify you're using a secret key (starts with `sk-`)
- Ensure billing is enabled in your OpenAI account

**429 Rate Limit / Billing Not Active**
- Add payment method to OpenAI account
- Check usage limits and quotas

**Dependency Conflicts**
- Use the exact versions in `requirements.txt`
- Create fresh virtual environment if needed

**ModuleNotFoundError**
- Activate virtual environment before running
- Reinstall dependencies: `pip install -r requirements.txt`

## 🧠 Key Learnings

This project demonstrates:
- **RAG Architecture**: How retrieval + generation reduces hallucinations
- **Agent Design**: ReAct pattern for reasoning about when to search
- **Dependency Management**: Handling version conflicts in AI libraries
- **API Security**: Safe handling of API keys and secrets
- **Iterative Development**: Breaking complex projects into manageable tasks
- **Production Readiness**: Virtual environments, requirements, error handling

## 🔄 Development Process

The project was built incrementally:

1. **Setup** (Tasks 0-1): Environment, API keys, project structure
2. **Data Models** (Tasks 2-3): Pydantic models, imports, Wikipedia integration
3. **Core Logic** (Tasks 4-5): Document loading, indexing, embeddings
4. **Agent Setup** (Tasks 6-9): ReAct agent, query engine tools
5. **UI Integration** (Tasks 10-11): Chainlit settings, message handling
6. **Testing & Deployment** (Tasks 12-13): Dependency resolution, testing

Each task included debugging real errors and iterating on the solution.

## 🚀 Next Steps

### Immediate Improvements
- [ ] Add support for multiple document sources (PDFs, web pages)
- [ ] Implement conversation memory/history
- [ ] Add document upload functionality
- [ ] Improve chunk sizing and overlap strategies

### Advanced Features
- [ ] Multi-modal support (images, tables)
- [ ] Custom embedding models
- [ ] Persistent vector storage (Chroma, Pinecone)
- [ ] Advanced retrieval strategies (hybrid search, reranking)

### Production Deployment
- [ ] Docker containerization
- [ ] Kubernetes deployment
- [ ] Monitoring and logging (OpenTelemetry)
- [ ] Alternative LLM providers (Groq, Together, Ollama)
- [ ] Rate limiting and authentication

### DevOps Integration
- [ ] CI/CD pipeline
- [ ] Automated testing
- [ ] Performance benchmarking
- [ ] Cost monitoring and optimization

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📞 Support

For questions or issues:
- Open an issue on GitHub
- Check the troubleshooting section above
- Review LlamaIndex and Chainlit documentation

---

**Built with ❤️ using LlamaIndex, Chainlit, and OpenAI**