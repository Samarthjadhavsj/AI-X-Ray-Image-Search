"""
Multi-Source X-Ray Image Scraper
Collects real X-ray images from multiple public sources
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
from pathlib import Path
import time
import json
from urllib.parse import urljoin, urlparse
import hashlib
from tqdm import tqdm

class MultiSourceXRayScraper:
    def __init__(self, output_dir='dataset'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.metadata = []
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
        
        # Load existing metadata
        metadata_file = self.output_dir / 'metadata.csv'
        if metadata_file.exists():
            existing_df = pd.read_csv(metadata_file)
            self.metadata = existing_df.to_dict('records')
            print(f"Loaded {len(self.metadata)} existing images")
    
    def download_image(self, url, filename, category, description, source):
        """Download single image"""
        try:
            filepath = self.output_dir / filename
            if filepath.exists():
                return True
            
            response = self.session.get(url, timeout=15, stream=True)
            response.raise_for_status()
            
            with open(filepath, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            self.metadata.append({
                'image_name': filename,
                'source_url': url,
                'category': category,
                'description': description,
                'source': source
            })
            
            time.sleep(1)  # Be respectful
            return True
            
        except Exception as e:
            print(f"Error downloading {url}: {e}")
            return False
    
    def scrape_pexels(self, query, category, num_images=50):
        """
        Scrape from Pexels (Free stock photos)
        Note: Requires API key for automated access
        """
        print(f"\n📸 Pexels: Search for '{query}'")
        print("Note: For automated access, get free API key from https://www.pexels.com/api/")
        
        # Manual URLs for medical/xray images
        urls = []
        return urls
    
    def scrape_unsplash(self, query, category, num_images=50):
        """
        Scrape from Unsplash (Free high-quality images)
        """
        print(f"\n📸 Unsplash: Search for '{query}'")
        print("Note: Get free API key from https://unsplash.com/developers")
        return []
    
    def get_openi_images(self, query, category, num_images=100):
        """
        Get images from OpenI (NIH Open Access)
        """
        print(f"\n🏥 OpenI: Searching for '{query}'...")
        
        base_url = "https://openi.nlm.nih.gov/api/search"
        images = []
        
        try:
            params = {
                'query': query,
                'it': 'xg',  # X-ray/radiograph
                'm': num_images
            }
            
            response = self.session.get(base_url, params=params, timeout=30)
            
            if response.status_code == 200:
                # Parse XML response
                soup = BeautifulSoup(response.content, 'xml')
                
                for idx, doc in enumerate(soup.find_all('doc')[:num_images]):
                    try:
                        # Extract image URL
                        img_url = doc.find('imgLarge')
                        if img_url:
                            img_url = img_url.text
                            
                            # Extract metadata
                            title = doc.find('articleTitle')
                            title = title.text if title else f"{query} X-ray"
                            
                            filename = f"{category}_openi_{idx+1:03d}.jpg"
                            
                            images.append({
                                'url': img_url,
                                'filename': filename,
                                'category': category,
                                'description': title[:100],
                                'source': 'OpenI'
                            })
                    except Exception as e:
                        continue
                
                print(f"✓ Found {len(images)} images from OpenI")
            
        except Exception as e:
            print(f"✗ Error accessing OpenI: {e}")
        
        return images
    
    def get_radiopaedia_cases(self, category, num_images=50):
        """
        Get case URLs from Radiopaedia
        Note: Requires manual download due to authentication
        """
        print(f"\n🏥 Radiopaedia: {category} cases")
        print("Note: Radiopaedia requires account for image download")
        print("Visit: https://radiopaedia.org/")
        return []
    
    def save_metadata(self):
        """Save metadata to CSV"""
        if not self.metadata:
            print("No metadata to save")
            return
        
        df = pd.DataFrame(self.metadata)
        df = df.drop_duplicates(subset=['image_name'])
        df.to_csv(self.output_dir / 'metadata.csv', index=False)
        print(f"\n✓ Saved metadata for {len(df)} images")
        
        # Print statistics
        print("\n📊 Dataset Statistics:")
        print(df['category'].value_counts())
        print(f"\nTotal images: {len(df)}")
        print(f"Sources: {df['source'].nunique()}")

def main():
    """Main collection workflow"""
    
    print("""
╔══════════════════════════════════════════════════════════════════════════╗
║           MULTI-SOURCE X-RAY IMAGE COLLECTOR                             ║
╚══════════════════════════════════════════════════════════════════════════╝

This script helps collect X-ray images from multiple public sources.

IMPORTANT NOTES:
1. Many sources require API keys or manual download
2. Respect rate limits and terms of service
3. Always check image licenses before use
4. For educational purposes only

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")
    
    scraper = MultiSourceXRayScraper()
    
    # Define search queries for each category
    searches = [
        ('chest x-ray', 'chest', 100),
        ('chest radiograph', 'chest', 100),
        ('fracture x-ray', 'fracture', 50),
        ('bone fracture', 'fracture', 50),
        ('dental x-ray', 'dental', 50),
        ('spine x-ray', 'spine', 50),
        ('hand x-ray', 'hand', 50),
        ('knee x-ray', 'knee', 30),
        ('skull x-ray', 'skull', 20),
    ]
    
    all_images = []
    
    # Collect from OpenI (Public domain, no API key needed)
    print("\n" + "="*80)
    print("COLLECTING FROM OPENI (NIH Open Access)")
    print("="*80)
    
    for query, category, num in searches:
        images = scraper.get_openi_images(query, category, num)
        all_images.extend(images)
        time.sleep(2)  # Be respectful
    
    # Download collected images
    if all_images:
        print(f"\n\n📥 Downloading {len(all_images)} images...")
        print("="*80)
        
        success_count = 0
        for img in tqdm(all_images, desc="Downloading"):
            if scraper.download_image(**img):
                success_count += 1
        
        print(f"\n✓ Successfully downloaded {success_count}/{len(all_images)} images")
    
    scraper.save_metadata()
    
    # Print additional sources
    print("\n\n" + "="*80)
    print("ADDITIONAL SOURCES (Manual Download Required)")
    print("="*80)
    
    print("""
1. NIH CHEST X-RAY DATASET (112,120 images)
   URL: https://nihcc.app.box.com/v/ChestXray-NIHCC
   - Download images_001.tar.gz to images_012.tar.gz
   - Extract to dataset folder
   - Use first 200-300 images

2. KAGGLE DATASETS
   a) Chest X-Ray Images (Pneumonia) - 5,863 images
      https://www.kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia
   
   b) COVID-19 Radiography Database - 21,165 images
      https://www.kaggle.com/datasets/tawsifurrahman/covid19-radiography-database
   
   Install: pip install kaggle
   Download: kaggle datasets download -d <dataset-name>

3. MIMIC-CXR DATABASE (377,110 images)
   URL: https://physionet.org/content/mimic-cxr/2.0.0/
   - Requires credentialed access
   - Complete training course
   - Sign data use agreement

4. RADIOPAEDIA (Thousands of cases)
   URL: https://radiopaedia.org/
   - Create free account
   - Browse cases by body part
   - Download manually

5. WIKIMEDIA COMMONS (100+ images)
   URL: https://commons.wikimedia.org/
   - Search: "chest x-ray", "fracture x-ray", etc.
   - Download manually
   - Check licenses
""")
    
    print("\n" + "="*80)
    print("NEXT STEPS")
    print("="*80)
    print("""
1. Check dataset/ folder for downloaded images
2. Download additional images from manual sources above
3. Update metadata.csv with new images
4. Restart Flask server to index new images
5. Test at http://localhost:5000
""")

if __name__ == '__main__':
    main()
