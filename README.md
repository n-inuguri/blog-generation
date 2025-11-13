# ✍️ AI Blog Generator

An intelligent blog generation application powered by Groq's LLaMA models and LangGraph. Generate creative, SEO-friendly blog posts automatically based on any topic with a beautiful Streamlit interface.

## 🌟 Features

- **AI-Powered Content Generation**: Uses Groq's advanced LLaMA models for high-quality blog creation
- **Multiple Model Support**: Choose from various Groq models including LLaMA 3.1, LLaMA 3.2, Mixtral, and Gemma
- **Two-Stage Generation**: Separate nodes for title creation and content generation
- **Clean UI**: Simple and intuitive Streamlit interface
- **Markdown Support**: Generated blogs are formatted in Markdown
- **Download Capability**: Export your generated blogs as Markdown files
- **LangGraph Workflow**: Structured graph-based approach for reliable content generation

## 🏗️ Architecture

The application uses a graph-based workflow built with LangGraph:

```
START → Title Creation → Content Generation → END
```

**Components:**
- **GroqLLM**: Integrates with Groq's API for LLM access
- **BlogNode**: Handles title and content generation logic
- **GraphBuilder**: Orchestrates the workflow
- **BlogState**: Manages state through the generation pipeline
- **Streamlit UI**: User-friendly interface for interaction

## 📋 Prerequisites

- Python 3.8+
- Groq API Key ([Get one here](https://console.groq.com/keys))
- pip or uv package manager

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/n-inuguri/blog-generation.git
   cd blog-generation
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
   
   Or if you're using `uv`:
   ```bash
   uv pip install -r requirements.txt
   ```

3. **Set up environment variables (Optional)**
   
   Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   LANGCHAIN_API_KEY=your_langchain_api_key_here  # Optional, for LangSmith tracking
   ```

   > **Note**: You can also enter your API key directly in the UI without using a `.env` file

## 💻 Usage

### Quick Start

Run the application using the provided script:

```bash
./run_app.sh
```

Or manually:

```bash
streamlit run streamlit_app.py
```

The app will open in your browser at `http://localhost:8501`

### Using the Application

1. **Configure Settings** (in sidebar):
   - Select a Groq model from the dropdown
   - Enter your Groq API key

2. **Generate a Blog**:
   - Enter your blog topic in the main input field
   - Click "🚀 Generate Blog Post"
   - Wait for the AI to create your content

3. **Download Your Blog**:
   - Click the "📥 Download Blog as Markdown" button
   - Save the file to your desired location

## 🎯 Available Models

- `llama-3.1-8b-instant` (Default - Fast and efficient)
- `llama-3.1-70b-versatile` (More capable, slower)
- `llama-3.2-1b-preview`
- `llama-3.2-3b-preview`
- `llama-3.2-11b-vision-preview`
- `llama-3.2-90b-vision-preview`
- `mixtral-8x7b-32768`
- `gemma-7b-it`
- `gemma2-9b-it`

## 📁 Project Structure

```
blog-generation/
├── src/
│   ├── graphs/
│   │   └── graph_builder.py    # LangGraph workflow orchestration
│   ├── llms/
│   │   └── groqllm.py          # Groq LLM integration
│   ├── nodes/
│   │   └── blog_node.py        # Blog generation nodes
│   └── states/
│       └── blogstate.py        # State management
├── streamlit_app.py            # Streamlit UI
├── run_app.sh                  # Launch script
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🛠️ Development

### Running with LangGraph Studio

The project includes `langgraph.json` configuration for use with LangGraph Studio:

```bash
langgraph dev
```

## 📦 Dependencies

Key dependencies:
- `streamlit` - Web interface
- `langchain` - LLM framework
- `langgraph` - Graph-based workflow
- `langchain-groq` - Groq integration
- `python-dotenv` - Environment management

See `requirements.txt` for full list.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with [Groq](https://groq.com/) for fast LLM inference
- Powered by [LangGraph](https://github.com/langchain-ai/langgraph) for workflow orchestration
- UI built with [Streamlit](https://streamlit.io/)

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**Happy Blogging! ✍️**
