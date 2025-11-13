import streamlit as st
from src.graphs.graph_builder import GraphBuilder
from src.llms.groqllm import GroqLLM
from dotenv import load_dotenv
import os

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Blog Generator",
    page_icon="✍️",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .blog-title {
        font-size: 2rem;
        font-weight: bold;
        margin-top: 2rem;
        margin-bottom: 1rem;
        color: #1f77b4;
    }
    .blog-content {
        background-color: #f8f9fa;
        padding: 2rem;
        border-radius: 10px;
        margin-top: 1rem;
    }
    .stTextInput input {
        font-family: monospace;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">✍️ AI Blog Generator</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Generate creative, SEO-friendly blog posts powered by AI</div>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    st.markdown("Please configure your Groq settings below:")
    
    # Model selector (mandatory) - moved to top
    available_models = [
        "llama-3.1-8b-instant",
        "llama-3.1-70b-versatile",
        "llama-3.2-1b-preview",
        "llama-3.2-3b-preview",
        "llama-3.2-11b-vision-preview",
        "llama-3.2-90b-vision-preview",
        "mixtral-8x7b-32768",
        "gemma-7b-it",
        "gemma2-9b-it"
    ]
    
    selected_model = st.selectbox(
        "Select Groq Model *",
        options=available_models,
        index=0,
        help="Choose the Groq AI model for blog generation"
    )
    
    # Groq API Key input (mandatory)
    groq_api_key = st.text_input(
        "Groq API Key *",
        type="password",
        placeholder="Enter your Groq API key...",
        help="Get your API key from https://console.groq.com/keys"
    )
    
    st.markdown("---")
    st.header("About")
    st.info("""
    This application uses AI to automatically generate blog posts based on your topic.
    
    **How it works:**
    1. Enter your Groq API Key
    2. Select a model
    3. Enter a blog topic
    4. Click Generate
    5. Get your blog with title and content
    """)
    
    st.markdown("---")
    st.caption("Powered by Groq • LangGraph • Streamlit")

# Main content
col1, col2, col3 = st.columns([1, 3, 1])

with col2:
    # Input section
    st.subheader("What would you like to write about?")
    
    topic = st.text_input(
        "Enter your blog topic:",
        placeholder="e.g., Artificial Intelligence, Climate Change, Healthy Eating...",
        label_visibility="collapsed"
    )
    
    # Example topics
    st.caption("💡 Example topics: Machine Learning, Sustainable Living, Digital Marketing, Mental Health")
    
    # Generate button
    generate_button = st.button("🚀 Generate Blog Post", type="primary", use_container_width=True)
    
    # Generation logic
    if generate_button:
        # Validate mandatory fields
        if not groq_api_key:
            st.error("⚠️ Please enter your Groq API Key in the sidebar!")
            st.stop()
        
        if not selected_model:
            st.error("⚠️ Please select a model in the sidebar!")
            st.stop()
        
        if not topic:
            st.error("⚠️ Please enter a topic first!")
            st.stop()
        
        with st.spinner("🤖 AI is crafting your blog post... This may take a few moments..."):
            try:
                # Initialize the blog generator with user-provided credentials
                groqllm = GroqLLM(api_key=groq_api_key, model=selected_model)
                llm = groqllm.get_llm()
                graph_builder = GraphBuilder(llm)
                
                # Build and run the graph
                graph = graph_builder.setup_graph(usecase="topic")
                state = graph.invoke({"topic": topic})
                
                blog_data = state.get("blog", {})
                
                if blog_data and ("title" in blog_data or "content" in blog_data):
                    # Success message
                    st.success("✅ Blog post generated successfully!")
                    
                    # Display the blog content
                    st.markdown("---")
                    blog_content = blog_data.get("content", "No content generated")
                    st.markdown(blog_content)
                    
                    # Download button
                    st.markdown("---")
                    blog_title = blog_data.get("title", "Untitled")
                    blog_text = f"# {blog_title}\n\n{blog_content}"
                    st.download_button(
                        label="📥 Download Blog as Markdown",
                        data=blog_text,
                        file_name=f"blog_{topic.replace(' ', '_').lower()}.md",
                        mime="text/markdown",
                        use_container_width=True
                    )
                else:
                    st.error("❌ No blog data was generated")
                    st.info("State received: " + str(state))
                    
            except Exception as e:
                st.error(f"❌ An error occurred: {str(e)}")
                st.exception(e)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666; padding: 1rem;'>"
    "Built with Streamlit • LangGraph • Groq"
    "</div>",
    unsafe_allow_html=True
)
