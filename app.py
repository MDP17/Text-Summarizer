import streamlit as st
import time
from summarizer import TextSummarizer

# Page configuration
st.set_page_config(
    page_title="Text Summarizer",
    page_icon="📝",
    layout="wide"
)

# Initialize the summarizer
@st.cache_resource
def load_summarizer():
    return TextSummarizer()

try:
    # Initialize the summarizer
    summarizer = load_summarizer()
    
    # Main app header
    st.title("📝 Text Summarizer")
    st.markdown("Summarize your text using extractive summarization algorithms")
    
    # Text input area
    text_input = st.text_area(
        "Enter or paste your text here:",
        height=300,
        placeholder="Paste your long text here to summarize..."
    )
    
    # Sidebar for options
    with st.sidebar:
        st.header("Summarization Options")
        
        # Method selection
        method = st.radio(
            "Choose summarization method:",
            ["Frequency-based (Long)", "Frequency-based (Short)"]
        )
        
        # Parameters based on method
        if method == "Frequency-based (Long)":
            max_length = st.slider("Summary length", 3, 10, 5, 
                                   help="Higher values include more sentences in the summary")
        else:  # Short version
            sentences = st.slider("Number of sentences in summary", 1, 5, 3)
    
    # Process when the user submits
    if st.button("Summarize") and text_input:
        if len(text_input.split()) < 10:
            st.error("Please provide a longer text to summarize (at least 10 words).")
        else:
            try:
                # Show progress
                with st.spinner("Generating summary..."):
                    start_time = time.time()
                    
                    # Get summary based on selected method
                    if method == "Frequency-based (Long)":
                        summary = summarizer.bart_summary(text_input, max_length * 30, max_length * 10)
                    else:
                        summary = summarizer.textrank_summary(text_input, sentences)
                    
                    end_time = time.time()
                
                # Display results
                st.subheader("Summary")
                st.success(summary)
                
                # Display stats
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.info(f"Original text: {len(text_input.split())} words")
                with col2:
                    st.info(f"Summary: {len(summary.split())} words")
                with col3:
                    compression = 100 - (len(summary.split()) / len(text_input.split()) * 100)
                    st.info(f"Compression: {compression:.1f}%")
                
                st.caption(f"Processing time: {end_time - start_time:.2f} seconds")
            
            except Exception as e:
                st.error(f"An error occurred during summarization: {str(e)}")
                st.exception(e)  # Display the full exception for debugging
    
    # Show example if no input is provided
    elif not text_input:
        st.info("Enter some text above and click 'Summarize' to get started.")
        
        # Add an example text that users can try
        if st.button("Try with example text"):
            example_text = """Artificial intelligence (AI) is intelligence demonstrated by machines, as opposed to human or animal intelligence. AI applications include advanced web search engines, recommendation systems, understanding human speech, self-driving cars, and competing at the highest level in strategic game systems. As machines become increasingly capable, tasks considered to require "intelligence" are often removed from the definition of AI, a phenomenon known as the AI effect. For instance, optical character recognition is frequently excluded from things considered to be AI, having become a routine technology.

The various sub-fields of AI research are centered around particular goals and the use of particular tools. The traditional goals of AI research include reasoning, knowledge representation, planning, learning, natural language processing, perception, and the ability to move and manipulate objects. General intelligence (the ability to solve an arbitrary problem) is among the field's long-term goals. To solve these problems, AI researchers have adapted and integrated a wide range of problem-solving techniques, including search and mathematical optimization, formal logic, artificial neural networks, and methods based on statistics, probability, and economics. AI also draws upon computer science, psychology, linguistics, philosophy, and many other fields.

The field was founded on the assumption that human intelligence "can be so precisely described that a machine can be made to simulate it". This raised philosophical arguments about the mind and the ethical consequences of creating artificial beings endowed with human-like intelligence; these issues have previously been explored by myth, fiction, and philosophy since antiquity. Computer scientists and philosophers have since suggested that AI may become an existential risk to humanity if its rational capacities are not steered towards beneficial goals."""
            st.session_state['example_text'] = example_text
            st.experimental_rerun()
    
    # If example was clicked, populate the text area
    if 'example_text' in st.session_state:
        text_input = st.session_state['example_text']
        del st.session_state['example_text']  # Clear it after use
    
    # Footer
    st.markdown("---")
    st.caption("Powered by extractive summarization algorithms")

except Exception as e:
    st.error(f"Failed to initialize the application: {str(e)}")
    st.exception(e)  # Show the full exception for debugging
