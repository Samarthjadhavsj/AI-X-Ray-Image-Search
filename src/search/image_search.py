import torch
import torchvision.models as models
import torchvision.transforms as transforms
from PIL import Image, ImageStat
import numpy as np
from pathlib import Path
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import StandardScaler
import pickle
import cv2

class ImageSearchEngine:
    def __init__(self, dataset_dir='dataset', cache_file='models/image_features.pkl'):
        self.dataset_dir = Path(dataset_dir)
        self.cache_file = Path(cache_file)
        self.cache_file.parent.mkdir(exist_ok=True)
        
        # Load pretrained ResNet50
        self.model = models.resnet50(pretrained=True)
        self.model = torch.nn.Sequential(*list(self.model.children())[:-1])
        self.model.eval()
        
        # Enhanced transforms with data augmentation for better feature extraction
        self.transform = transforms.Compose([
            transforms.Resize(256),
            transforms.CenterCrop(224),
            transforms.Grayscale(num_output_channels=3),  # Convert to grayscale then back to 3 channels
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                               std=[0.229, 0.224, 0.225])
        ])
        
        self.metadata = pd.read_csv(self.dataset_dir / 'metadata.csv')
        self.features = None
        self.category_encodings = None
        self.scaler = None  # Store the scaler used for normalization
        self._load_or_build_index()
    
    def _extract_features(self, image_path):
        """Extract enhanced features from single image"""
        img = Image.open(image_path).convert('RGB')
        
        # 1. Deep learning features (ResNet50)
        img_tensor = self.transform(img).unsqueeze(0)
        with torch.no_grad():
            deep_features = self.model(img_tensor).squeeze().numpy()
        
        # 2. Traditional image features for X-rays
        img_array = np.array(img.convert('L'))  # Grayscale
        
        # Histogram features (intensity distribution)
        hist = cv2.calcHist([img_array], [0], None, [64], [0, 256])
        hist = hist.flatten() / hist.sum()  # Normalize
        
        # Statistical features
        mean_intensity = np.mean(img_array)
        std_intensity = np.std(img_array)
        
        # Edge features (important for X-rays)
        edges = cv2.Canny(img_array, 50, 150)
        edge_density = np.sum(edges > 0) / edges.size
        
        # Texture features (using Sobel)
        sobelx = cv2.Sobel(img_array, cv2.CV_64F, 1, 0, ksize=3)
        sobely = cv2.Sobel(img_array, cv2.CV_64F, 0, 1, ksize=3)
        texture_score = np.mean(np.sqrt(sobelx**2 + sobely**2))
        
        # Combine all features
        traditional_features = np.array([
            mean_intensity / 255.0,
            std_intensity / 255.0,
            edge_density,
            texture_score / 255.0
        ])
        
        # Concatenate deep features with traditional features
        combined_features = np.concatenate([
            deep_features,
            hist * 10,  # Weight histogram features
            traditional_features * 5  # Weight statistical features
        ])
        
        return combined_features

    def _load_or_build_index(self):
        """Load cached features or build new index"""
        if self.cache_file.exists():
            try:
                with open(self.cache_file, 'rb') as f:
                    cache_data = pickle.load(f)
                
                # Handle both old and new cache formats
                if isinstance(cache_data, dict):
                    self.features = cache_data['features']
                    self.category_encodings = cache_data.get('category_encodings', None)
                    self.scaler = cache_data.get('scaler', None)
                else:
                    # Old format - just features
                    self.features = cache_data
                    self.category_encodings = None
                    self.scaler = None
                
                # Ensure features is 2D array
                if len(self.features.shape) == 1:
                    self.features = self.features.reshape(1, -1)
                
                # If scaler is missing, rebuild index
                if self.scaler is None:
                    print("Scaler missing in cache. Rebuilding index...")
                    self._build_index()
                else:
                    print(f"Loaded cached enhanced features for {len(self.features)} images")
            except Exception as e:
                print(f"Error loading cache: {e}. Rebuilding index...")
                self._build_index()
        else:
            self._build_index()
    
    def _build_index(self):
        """Build enhanced feature index for all images"""
        self.features = []
        self.category_encodings = []
        
        print("Building enhanced image feature index...")
        print("Extracting deep learning + traditional features...")
        
        # Get unique categories
        categories = self.metadata['category'].unique()
        category_to_idx = {cat: idx for idx, cat in enumerate(categories)}
        
        for idx, row in self.metadata.iterrows():
            img_path = self.dataset_dir / row['image_name']
            if img_path.exists():
                try:
                    features = self._extract_features(img_path)
                    self.features.append(features)
                    
                    # One-hot encode category
                    cat_encoding = np.zeros(len(categories))
                    cat_encoding[category_to_idx[row['category']]] = 1.0
                    self.category_encodings.append(cat_encoding)
                except Exception as e:
                    print(f"Error processing {row['image_name']}: {e}")
                    # Use zero features as fallback
                    self.features.append(np.zeros(2116))  # 2048 + 64 + 4
                    self.category_encodings.append(np.zeros(len(categories)))
            else:
                self.features.append(np.zeros(2116))
                self.category_encodings.append(np.zeros(len(categories)))
        
        self.features = np.array(self.features)
        self.category_encodings = np.array(self.category_encodings)
        
        # Normalize features for better comparison
        self.scaler = StandardScaler()
        self.features = self.scaler.fit_transform(self.features)
        
        # Save to cache (including the scaler!)
        cache_data = {
            'features': self.features,
            'category_encodings': self.category_encodings,
            'categories': categories,
            'scaler': self.scaler  # Save scaler for query normalization
        }
        
        with open(self.cache_file, 'wb') as f:
            pickle.dump(cache_data, f)
        
        print(f"Built and cached enhanced features for {len(self.features)} images")
    
    def search(self, query_image_path, top_k=10, category_boost=True, min_score=0.01):
        """Advanced search with multiple similarity metrics and minimum relevance threshold"""
        # Extract features from query image
        query_features = self._extract_features(query_image_path)
        
        # Ensure query features is 1D array
        if len(query_features.shape) > 1:
            query_features = query_features.flatten()
        
        # Normalize query features using THE SAME scaler as database features
        # This is CRITICAL - using a new scaler breaks similarity comparison!
        query_features = self.scaler.transform(query_features.reshape(1, -1))
        
        # Ensure database features is 2D
        if len(self.features.shape) == 1:
            self.features = self.features.reshape(1, -1)
        
        # 1. Compute visual similarity (cosine similarity)
        visual_similarities = cosine_similarity(query_features, self.features)[0]
        
        # Check if top similarities are too low (image is very different from our database)
        # This detects spine, dental, hand, knee, skull, brain, abdomen, etc.
        top_10_similarities = np.sort(visual_similarities)[::-1][:10]
        avg_top_10_similarity = np.mean(top_10_similarities)
        max_similarity = np.max(visual_similarities)
        
        # If the best matches are weak, it's likely an X-ray type we don't have
        # Based on analysis:
        # - Real chest/fracture: max=1.0, avg_top10=0.35-0.51
        # - Different X-ray: max<0.40, avg_top10<0.30
        # Threshold: avg of top 10 < 0.30 AND max < 0.45
        if avg_top_10_similarity < 0.30 and max_similarity < 0.45:
            return []  # Not similar enough to any images in database
        
        # 2. Use visual voting to predict category (don't rely on filename for uploaded images)
        predicted_category = None
        
        if self.category_encodings is not None:
            # Use ONLY top 5 most similar images for voting
            # This focuses on the closest matches, reducing dataset size bias
            top_5_indices = np.argsort(visual_similarities)[::-1][:5]
            category_counts = {}
            
            for idx in top_5_indices:
                cat = self.metadata.iloc[idx]['category']
                category_counts[cat] = category_counts.get(cat, 0) + 1
            
            # Use the category with most votes in top 5
            predicted_category = max(category_counts, key=category_counts.get)
        
        # Check if predicted category exists in database
        available_categories = set(self.metadata['category'].unique())
        
        # If predicted category is not in database, return empty (not found)
        if predicted_category and predicted_category not in available_categories:
            return []  # Category not in our database
        
        # 3. Apply category boost if enabled
        final_scores = visual_similarities.copy()
        
        if category_boost and predicted_category:
            # Very strong boost for images from the same predicted category
            for idx in range(len(final_scores)):
                if self.metadata.iloc[idx]['category'] == predicted_category:
                    final_scores[idx] *= 10.0  # 900% boost for same category (maximum accuracy)
                else:
                    final_scores[idx] *= 0.1  # Heavily penalize other categories
        
        # 4. Select ONLY from predicted category for maximum accuracy
        top_indices = np.argsort(final_scores)[::-1]
        
        # Select results - 100% from predicted category
        selected_indices = []
        
        # Get all results from predicted category
        for idx in top_indices:
            if len(selected_indices) >= top_k:
                break
            cat = self.metadata.iloc[idx]['category']
            if cat == predicted_category:
                selected_indices.append(idx)
        
        # If we don't have enough from predicted category, fill with top results
        if len(selected_indices) < top_k:
            for idx in top_indices:
                if len(selected_indices) >= top_k:
                    break
                if idx not in selected_indices:
                    selected_indices.append(idx)
        
        # 5. Prepare results
        results = []
        
        # Get scores for selected indices
        selected_scores = [final_scores[idx] for idx in selected_indices[:top_k]]
        
        # Normalize scores to 0-1 range based on selected results only
        if len(selected_scores) > 0:
            min_score = min(selected_scores)
            max_score = max(selected_scores)
            score_range = max_score - min_score
            
            for i, idx in enumerate(selected_indices[:top_k]):
                # Normalize score
                if score_range > 0:
                    normalized_score = (selected_scores[i] - min_score) / score_range
                else:
                    normalized_score = 1.0  # All scores are the same
                
                # Ensure score is between 0 and 1
                normalized_score = max(0.0, min(1.0, normalized_score))
                
                results.append({
                    'image_name': self.metadata.iloc[idx]['image_name'],
                    'category': self.metadata.iloc[idx]['category'],
                    'description': self.metadata.iloc[idx]['description'],
                    'score': float(normalized_score),
                    'predicted_category': predicted_category
                })
        
        return results
