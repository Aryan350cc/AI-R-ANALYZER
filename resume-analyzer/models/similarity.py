"""
TF-IDF based similarity analysis
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def compute_similarity(text1, text2):
    """
    Calculate cosine similarity between two texts using TF-IDF
    
    Args:
        text1: First text (resume)
        text2: Second text (job description)
        
    Returns:
        float: Similarity score as percentage (0-100)
    """
    try:
        vectorizer = TfidfVectorizer(max_features=500, stop_words='english')
        vectors = vectorizer.fit_transform([text1, text2])
        
        # Calculate cosine similarity
        similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
        
        # Convert to percentage and round to 2 decimal places
        return round(float(similarity) * 100, 2)
    except Exception as e:
        print(f"Error calculating similarity: {e}")
        return 0.0


# Legacy class interface for backward compatibility
class SimilarityAnalyzer:
    """Calculates similarity between resume and job description"""
    
    def __init__(self):
        self.vectorizer = TfidfVectorizer(max_features=500, stop_words='english')
    
    def compare(self, text1, text2):
        """Calculate cosine similarity between two texts (0-1 scale)"""
        try:
            tfidf_matrix = self.vectorizer.fit_transform([text1, text2])
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
            return similarity
        except Exception as e:
            print(f"Error calculating similarity: {e}")
            return 0.0
    
    def get_top_terms(self, text1, text2, n=10):
        """Get top discriminating terms between two texts"""
        pass
