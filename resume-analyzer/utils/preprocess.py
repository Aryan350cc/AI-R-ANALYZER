"""
Text preprocessing and cleaning utilities
"""
import re


def clean_text(text):
    """
    Clean text by removing noise and special characters
    
    Args:
        text: Raw text
        
    Returns:
        str: Cleaned text
    """
    # Convert to lowercase
    text = text.lower()
    
    # Remove URLs
    text = re.sub(r'http\S+|www\S+', '', text)
    
    # Remove special characters (keep only alphanumeric and spaces)
    text = re.sub(r'\W+', ' ', text)
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text


# Legacy class interface for backward compatibility
class TextPreprocessor:
    """Clean and preprocess text data"""
    
    def clean(self, text):
        """Clean text by removing noise"""
        return clean_text(text)
    
    def tokenize(self, text):
        """Tokenize text into words"""
        return text.split()
    
    def remove_stopwords(self, tokens):
        """Remove stopwords from token list"""
        return tokens
