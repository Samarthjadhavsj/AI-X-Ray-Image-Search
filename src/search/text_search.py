import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

class TextSearchEngine:
    def __init__(self, metadata_path='dataset/metadata.csv'):
        self.metadata = pd.read_csv(metadata_path)
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.embeddings = None
        self._build_index()
    
    def _build_index(self):
        """Build search index from metadata"""
        texts = []
        for _, row in self.metadata.iterrows():
            text = f"{row['category']} {row['description']}"
            texts.append(text)
        
        self.embeddings = self.model.encode(texts)
        print(f"Built index for {len(texts)} images")
    
    def search(self, query, top_k=10, min_score=0.15):
        """Search images by text query with minimum relevance threshold and category detection"""
        query_lower = query.lower()
        
        # Split query into words for word-boundary matching
        query_words = set(query_lower.split())
        
        # First, check for unavailable categories (check these FIRST before valid categories)
        # Use word boundary matching to avoid false positives (e.g., "ct" in "fracture")
        unavailable_terms = {
            'dental': ['dental', 'teeth', 'tooth', 'jaw'],
            'spine': ['spine', 'spinal', 'vertebra', 'back'],
            'hand': ['hand', 'finger', 'wrist'],
            'knee': ['knee', 'leg'],
            'skull': ['skull', 'head', 'cranial'],
            'brain': ['brain', 'cerebral', 'mri', 'ct', 'scan']
        }
        
        for category, terms in unavailable_terms.items():
            # Check if any term is a complete word in the query
            if any(term in query_words or term in query_lower for term in terms):
                # But allow if it's part of a valid term (e.g., "ct" in "fracture")
                # Only block if it's a standalone word or clear match
                for term in terms:
                    if term in query_words:  # Exact word match
                        return []  # Category not available in database
        
        # Detect category from query
        detected_category = None
        
        # Check for chest-related terms
        chest_terms = ['chest', 'lung', 'pneumonia', 'tuberculosis', 'tb', 'covid', 'respiratory', 'thorax', 'thoracic']
        if any(term in query_lower for term in chest_terms):
            detected_category = 'chest'
        
        # Check for fracture-related terms
        fracture_terms = ['fracture', 'broken', 'bone', 'break', 'crack', 'injury']
        if any(term in query_lower for term in fracture_terms):
            detected_category = 'fracture'
        
        query_embedding = self.model.encode([query])
        similarities = cosine_similarity(query_embedding, self.embeddings)[0]
        
        # Filter by minimum score first
        valid_indices = np.where(similarities >= min_score)[0]
        
        # If no results meet threshold, return empty
        if len(valid_indices) == 0:
            return []
        
        # Sort valid results by similarity
        valid_similarities = similarities[valid_indices]
        sorted_idx = np.argsort(valid_similarities)[::-1][:top_k]
        top_indices = valid_indices[sorted_idx]
        
        results = []
        for idx in top_indices:
            category = self.metadata.iloc[idx]['category']
            
            # If we detected a specific category, only return that category
            if detected_category and category != detected_category:
                continue
            
            results.append({
                'image_name': self.metadata.iloc[idx]['image_name'],
                'category': category,
                'description': self.metadata.iloc[idx]['description'],
                'score': float(similarities[idx])
            })
        
        return results
