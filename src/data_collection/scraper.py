import os
import requests
import pandas as pd
from pathlib import Path
from tqdm import tqdm
import time
import hashlib

class XRayImageScraper:
    def __init__(self, output_dir='dataset'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.metadata = []
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
        
        # Load existing metadata if available
        metadata_file = self.output_dir / 'metadata.csv'
        if metadata_file.exists():
            existing_df = pd.read_csv(metadata_file)
            self.metadata = existing_df.to_dict('records')
    
    def download_image(self, url, filename, category, description='', source=''):
        """Download single image and update metadata"""
        try:
            # Check if already downloaded
            filepath = self.output_dir / filename
            if filepath.exists():
                print(f"Skipping {filename} - already exists")
                return True
            
            print(f"Downloading {filename}...")
            response = self.session.get(url, timeout=15, stream=True)
            response.raise_for_status()
            
            # Save image
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            # Add to metadata
            self.metadata.append({
                'image_name': filename,
                'source_url': url,
                'category': category,
                'description': description,
                'source': source
            })
            
            print(f"✓ Downloaded {filename}")
            time.sleep(0.5)  # Be respectful to servers
            return True
            
        except Exception as e:
            print(f"✗ Error downloading {url}: {e}")
            return False
    
    def download_from_list(self, image_list):
        """Download multiple images from a list"""
        success_count = 0
        for item in tqdm(image_list, desc="Downloading images"):
            if self.download_image(**item):
                success_count += 1
        
        print(f"\nDownloaded {success_count}/{len(image_list)} images successfully")
        return success_count
    
    def save_metadata(self):
        """Save metadata to CSV"""
        if not self.metadata:
            print("No metadata to save")
            return
        
        df = pd.DataFrame(self.metadata)
        # Remove duplicates
        df = df.drop_duplicates(subset=['image_name'])
        df.to_csv(self.output_dir / 'metadata.csv', index=False)
        print(f"✓ Saved metadata for {len(df)} images")

# Sample X-ray image URLs from public sources
SAMPLE_XRAY_URLS = [
    # Chest X-rays
    {
        'url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/e/e2/Chest_Xray_PA_3-8-2010.png/800px-Chest_Xray_PA_3-8-2010.png',
        'filename': 'chest_001.jpg',
        'category': 'chest',
        'description': 'Normal chest X-ray PA view',
        'source': 'Wikimedia Commons'
    },
    {
        'url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/4/4f/Chest_radiograph_in_influenza_and_Haemophilus_influenzae%2C_posteroanterior%2C_annotated.jpg/800px-Chest_radiograph_in_influenza_and_Haemophilus_influenzae%2C_posteroanterior%2C_annotated.jpg',
        'filename': 'chest_002.jpg',
        'category': 'chest',
        'description': 'Chest X-ray showing pneumonia',
        'source': 'Wikimedia Commons'
    },
    {
        'url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/1/17/Chest_X-ray_-_pneumothorax.jpg/800px-Chest_X-ray_-_pneumothorax.jpg',
        'filename': 'chest_003.jpg',
        'category': 'chest',
        'description': 'Chest X-ray with pneumothorax',
        'source': 'Wikimedia Commons'
    },
    
    # Fractures
    {
        'url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/8/8c/Colles-fracture.jpg/800px-Colles-fracture.jpg',
        'filename': 'fracture_001.jpg',
        'category': 'fracture',
        'description': 'Colles fracture of the wrist',
        'source': 'Wikimedia Commons'
    },
    {
        'url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/d/d9/Fractured_tibia.jpg/800px-Fractured_tibia.jpg',
        'filename': 'fracture_002.jpg',
        'category': 'fracture',
        'description': 'Fractured tibia',
        'source': 'Wikimedia Commons'
    },
    
    # Hand X-rays
    {
        'url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/8/8d/Hand_X-ray.jpg/800px-Hand_X-ray.jpg',
        'filename': 'hand_001.jpg',
        'category': 'hand',
        'description': 'Normal hand X-ray',
        'source': 'Wikimedia Commons'
    },
    
    # Dental X-rays
    {
        'url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/3/38/Dental_X-ray.jpg/800px-Dental_X-ray.jpg',
        'filename': 'dental_001.jpg',
        'category': 'dental',
        'description': 'Dental panoramic X-ray',
        'source': 'Wikimedia Commons'
    },
    
    # Spine X-rays
    {
        'url': 'https://upload.wikimedia.org/wikipedia/commons/thumb/5/5c/Lumbar_spine_X-ray.jpg/600px-Lumbar_spine_X-ray.jpg',
        'filename': 'spine_001.jpg',
        'category': 'spine',
        'description': 'Lumbar spine lateral view',
        'source': 'Wikimedia Commons'
    },
]

if __name__ == '__main__':
    print("=" * 60)
    print("X-Ray Image Scraper")
    print("=" * 60)
    
    scraper = XRayImageScraper()
    
    print("\nStarting download of sample X-ray images...")
    scraper.download_from_list(SAMPLE_XRAY_URLS)
    scraper.save_metadata()
    
    print("\n" + "=" * 60)
    print("Download complete!")
    print("=" * 60)
