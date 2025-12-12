"""
Public X-Ray Image Downloader
Downloads from freely accessible sources without authentication
"""

import requests
import os
from pathlib import Path
import pandas as pd
from PIL import Image
from io import BytesIO
import time

class PublicXRayDownloader:
    def __init__(self, output_dir='dataset'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.metadata = []
        
    def download_image(self, url, filename, category, description):
        """Download single image from URL"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            # Open and save image
            img = Image.open(BytesIO(response.content))
            img = img.convert('RGB')
            img.save(self.output_dir / filename)
            
            # Add to metadata
            self.metadata.append({
                'image_name': filename,
                'source_url': url,
                'category': category,
                'description': description
            })
            
            print(f"✓ Downloaded: {filename}")
            return True
            
        except Exception as e:
            print(f"✗ Failed {filename}: {e}")
            return False
    
    def download_from_wikimedia(self):
        """Download X-rays from Wikimedia Commons"""
        print("\n📥 Downloading from Wikimedia Commons...")
        
        # Sample of freely available X-ray images from Wikimedia
        images = [
            # Chest X-rays
            ("https://upload.wikimedia.org/wikipedia/commons/thumb/4/4f/Chest_Xray_PA_3-8-2010.png/800px-Chest_Xray_PA_3-8-2010.png", 
             "chest_wiki_001.jpg", "chest", "Normal chest X-ray PA view"),
            ("https://upload.wikimedia.org/wikipedia/commons/thumb/e/e3/Chest_radiograph_in_influenza_and_Haemophilus_influenzae%2C_posteroanterior%2C_annotated.jpg/800px-Chest_radiograph_in_influenza_and_Haemophilus_influenzae%2C_posteroanterior%2C_annotated.jpg",
             "chest_wiki_002.jpg", "chest", "Chest X-ray with influenza"),
            
            # Skull X-rays
            ("https://upload.wikimedia.org/wikipedia/commons/thumb/6/6f/Skull_X-ray_lateral_view.jpg/800px-Skull_X-ray_lateral_view.jpg",
             "skull_wiki_001.jpg", "skull", "Skull X-ray lateral view"),
            
            # Hand X-rays
            ("https://upload.wikimedia.org/wikipedia/commons/thumb/8/8d/Hand_X-ray.jpg/800px-Hand_X-ray.jpg",
             "hand_wiki_001.jpg", "hand", "Normal hand X-ray"),
            
            # Dental X-rays
            ("https://upload.wikimedia.org/wikipedia/commons/thumb/3/3f/Dental_X-ray.jpg/800px-Dental_X-ray.jpg",
             "dental_wiki_001.jpg", "dental", "Dental panoramic X-ray"),
        ]
        
        for url, filename, category, description in images:
            self.download_image(url, filename, category, description)
            time.sleep(1)  # Be polite to servers
    
    def download_sample_set(self):
        """Download a small set of real X-rays from public sources"""
        print("🚀 Starting public X-ray download...")
        print("=" * 60)
        
        self.download_from_wikimedia()
        
        # Save metadata
        if self.metadata:
            df = pd.DataFrame(self.metadata)
            
            # Merge with existing metadata if it exists
            existing_csv = self.output_dir / 'metadata.csv'
            if existing_csv.exists():
                existing_df = pd.read_csv(existing_csv)
                # Remove duplicates and append new ones
                df = pd.concat([existing_df, df]).drop_duplicates(subset=['image_name'])
            
            df.to_csv(existing_csv, index=False)
            print(f"\n✅ Downloaded {len(self.metadata)} images")
            print(f"📊 Metadata saved to {existing_csv}")
        else:
            print("\n⚠️ No images were downloaded")

if __name__ == '__main__':
    downloader = PublicXRayDownloader()
    downloader.download_sample_set()
