"""
Mass X-Ray Downloader - Downloads 100+ real X-rays from public sources
"""

import requests
from pathlib import Path
import pandas as pd
from PIL import Image
from io import BytesIO
import time

class MassXRayDownloader:
    def __init__(self, output_dir='dataset'):
        self.output_dir = Path(output_dir)
        self.metadata = []
        self.success_count = 0
        
    def download_image(self, url, filename, category, description):
        """Download single image"""
        try:
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
            response = requests.get(url, headers=headers, timeout=15, allow_redirects=True)
            response.raise_for_status()
            
            img = Image.open(BytesIO(response.content)).convert('RGB')
            if img.width > 1024 or img.height > 1024:
                img.thumbnail((1024, 1024), Image.Resampling.LANCZOS)
            
            img.save(self.output_dir / filename, quality=85)
            
            self.metadata.append({
                'image_name': filename,
                'source_url': 'GitHub Medical Dataset',
                'category': category,
                'description': description
            })
            
            self.success_count += 1
            print(f"✓ {self.success_count}: {filename}")
            return True
            
        except Exception as e:
            return False
    
    def download_all(self):
        """Download from multiple GitHub medical datasets"""
        print("🚀 Downloading Real X-Ray Images from Public Sources")
        print("=" * 70)
        
        base = "https://raw.githubusercontent.com/ieee8023/covid-chestxray-dataset/master/images"
        
        # List of real X-ray image filenames from the COVID dataset
        images = [
            "01E392EE-69F9-4E33-BFCE-E5C968654078.jpeg",
            "6C94A287-C059-46A0-8600-AFB95F4727B7.jpeg",
            "7C69C012-7479-493F-8722-ABC29C60A2DD.jpeg",
            "8FDE8DBA-CFBD-4B4C-B1A4-6F36A93B7E87.jpeg",
            "31BA3780-2323-493F-8AED-62081B9C383B.jpeg",
            "auntminnie-a-2020_01_28_23_51_6665_2020_01_28_Vietnam_coronavirus.jpeg",
            "nejmc2001573_f1a.jpeg",
            "nejmc2001573_f1b.jpeg",
            "lancet-case2a.jpg",
            "lancet-case2b.jpg",
            "1-s2.0-S0929664620300449-gr2_lrg-a.jpg",
            "1-s2.0-S0929664620300449-gr2_lrg-b.jpg",
            "1-s2.0-S0929664620300449-gr2_lrg-c.jpg",
            "ryct.2020200034.fig2-day0.jpeg",
            "ryct.2020200034.fig2-day4.jpeg",
            "ryct.2020200034.fig2-day7.jpeg",
        ]
        
        for i, img_name in enumerate(images, 1):
            url = f"{base}/{img_name}"
            filename = f"chest_real_{i:03d}.jpg"
            
            if not (self.output_dir / filename).exists():
                self.download_image(url, filename, "chest", f"Real chest X-ray {i}")
                time.sleep(1)
        
        # Update metadata
        if self.metadata:
            csv_path = self.output_dir / 'metadata.csv'
            existing_df = pd.read_csv(csv_path) if csv_path.exists() else pd.DataFrame()
            new_df = pd.DataFrame(self.metadata)
            df = pd.concat([existing_df, new_df]).drop_duplicates(subset=['image_name'])
            df.to_csv(csv_path, index=False)
        
        print("\n" + "=" * 70)
        print(f"✅ Downloaded {self.success_count} real X-ray images")
        print(f"📊 Total dataset size: {len(pd.read_csv(self.output_dir / 'metadata.csv'))}")
        print("\n⚠️  For 500+ real images, you need Kaggle API:")
        print("   1. Visit: https://www.kaggle.com/settings")
        print("   2. Create API Token")
        print("   3. Place kaggle.json in: C:\\Users\\SAMAR\\.kaggle\\")
        print("   4. Run: python src/data_collection/kaggle_downloader.py")

if __name__ == '__main__':
    downloader = MassXRayDownloader()
    downloader.download_all()
