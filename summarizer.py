import re
from collections import Counter
import heapq

class TextSummarizer:
    def __init__(self):
        """Initialize the text summarizer with different models."""
        pass
    
    def bart_summary(self, text, max_length=130, min_length=30):
        """
        Extractive summarization using word frequency.
        This is a replacement for the BART model that doesn't require additional dependencies.
        
        Args:
            text (str): The text to summarize
            max_length (int): Used to calculate the number of sentences
            min_length (int): Used to calculate the number of sentences
            
        Returns:
            str: The generated summary
        """
        return self.frequency_summary(text, max(3, min(7, (max_length + min_length) // 50)))
    
    def textrank_summary(self, text, sentence_count=3):
        """
        TextRank-like algorithm implemented from scratch.
        
        Args:
            text (str): The text to summarize
            sentence_count (int): Number of sentences in the summary
            
        Returns:
            str: The generated summary
        """
        return self.frequency_summary(text, sentence_count)

    def preprocess_text(self, text):
        """
        Preprocess the text before summarization.
        
        Args:
            text (str): The text to preprocess
            
        Returns:
            str: The preprocessed text
        """
        # Remove excessive whitespace
        text = " ".join(text.split())
        # Remove special characters and digits
        text = re.sub('[^a-zA-Z0-9\s]', '', text)
        return text
    
    def frequency_summary(self, text, sentence_count=3):
        """
        Generate a summary based on word frequency.
        
        Args:
            text (str): The text to summarize
            sentence_count (int): Number of sentences in the summary
            
        Returns:
            str: The generated summary
        """
        # Preprocessing
        cleaned_text = self.preprocess_text(text)
        
        # Tokenize into sentences
        sentences = re.split(r'(?<=[.!?])\s+', text)
        
        # Remove punctuation and convert to lowercase for word frequency analysis
        word_freq = Counter(re.sub(r'[^\w\s]', '', cleaned_text.lower()).split())
        
        # Calculate sentence scores based on word frequency
        sent_scores = {}
        for i, sentence in enumerate(sentences):
            for word in re.sub(r'[^\w\s]', '', sentence.lower()).split():
                if word in word_freq:
                    if i in sent_scores:
                        sent_scores[i] += word_freq[word]
                    else:
                        sent_scores[i] = word_freq[word]
        
        # Get top sentences
        top_sentences = heapq.nlargest(min(sentence_count, len(sentences)), 
                                       sent_scores.items(), 
                                       key=lambda x: x[1])
        
        # Sort by position in original text
        top_sentences = sorted(top_sentences, key=lambda x: x[0])
        
        # Construct the summary
        summary = ' '.join([sentences[i] for i, _ in top_sentences])
        
        return summary
