# Text Summarizer

This is a simple text summarization application built with Streamlit that allows users to summarize text using extractive summarization techniques.

## Features

- Two summarization methods: Frequency-based (Long) and Frequency-based (Short)
- Interactive web interface with Streamlit
- Example text to demonstrate functionality
- Statistics showing compression ratio and word counts
- No external API keys or heavy dependencies required

## How to Run

1. Install the required packages:
   ```
   pip install streamlit
   ```

2. Run the application:
   ```
   streamlit run app.py
   ```

3. The application will open in your web browser at `http://localhost:8501`

## How to Use

1. Enter or paste your text in the text area, or click "Try with example text" to use the provided example
2. Choose a summarization method from the sidebar:
   - Frequency-based (Long): Produces a more comprehensive summary with more sentences
   - Frequency-based (Short): Generates a shorter, more concise summary
3. Adjust the summary length using the slider
4. Click "Summarize" to generate the summary
5. View the results, including word count and compression ratio

## How It Works

This text summarizer uses a word frequency-based approach to extractive summarization:

1. The text is preprocessed to remove unnecessary characters and normalize the content
2. The algorithm calculates the frequency of each word in the document
3. Each sentence is scored based on the sum of its word frequencies
4. The top-scoring sentences are selected to create the summary
5. Sentences are presented in their original order to maintain coherence

## Dependencies

- Python 3.6+
- Streamlit
- Built-in Python libraries: re, collections, heapq, time

## Author

This application was created with AI assistance.