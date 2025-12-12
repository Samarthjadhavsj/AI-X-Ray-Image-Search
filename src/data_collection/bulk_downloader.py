"""
Bulk X-Ray Image Downloader
Downloads X-ray images from multiple public datasets
"""

import requests
import pandas as pd
from pathlib import Path
from tqdm import tqdm
import time

class BulkXRayDownloader:
    def __init__(self, output_dir='dataset'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.metadata = []
        
    def download_nih_chest_xrays(self, num_images=100):
        """
        Download sample images from NIH Chest X-ray dataset
        Note: Full dataset requires special access
        """
        print("NIH Chest X-ray dataset requires download from:")
        print("https://nihcc.app.box.com/v/ChestXray-NIHCC")
        print("Please download manually and extract to dataset folder")
        
    def download_from_kaggle(self):
        """
        Instructions for Kaggle datasets
        """
        print("\nKaggle X-ray Datasets:")
        print("1. Chest X-Ray Images (Pneumonia)")
        print("   https://www.kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia")
        print("\n2. COVID-19 Radiography Database")
        print("   https://www.kaggle.com/datasets/tawsifurrahman/covid19-radiography-database")
        print("\nInstall kaggle CLI: pip install kaggle")
        print("Then run: kaggle datasets download -d <dataset-name>")

def print_collection_guide():
    """Print comprehensive guide for collecting X-ray images"""
    
    guide = """
╔══════════════════════════════════════════════════════════════════════════╗
║                    X-RAY IMAGE COLLECTION GUIDE                          ║
╚══════════════════════════════════════════════════════════════════════════╝

📋 REQUIREMENT: 500+ images from 5+ sources

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 SOURCE 1: WIKIMEDIA COMMONS (Free, No Registration)
   URL: https://commons.wikimedia.org/
   Search: "chest x-ray", "dental x-ray", "fracture x-ray"
   License: Public domain / Creative Commons
   Images: ~50-100 available
   
   How to download:
   1. Search for X-ray images
   2. Click on image → "More details"
   3. Right-click "Original file" → Save image

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 SOURCE 2: NIH CHEST X-RAY DATASET (Free, Registration Required)
   URL: https://nihcc.app.box.com/v/ChestXray-NIHCC
   Images: 112,120 chest X-rays
   License: Public domain
   
   How to download:
   1. Visit the Box link
   2. Download "images_001.tar.gz" to "images_012.tar.gz"
   3. Extract to dataset folder
   4. Use first 200-300 images

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 SOURCE 3: KAGGLE DATASETS (Free, Account Required)
   URL: https://www.kaggle.com/
   
   Recommended datasets:
   a) Chest X-Ray Images (Pneumonia)
      https://www.kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia
      Images: 5,863 X-rays
   
   b) COVID-19 Radiography Database
      https://www.kaggle.com/datasets/tawsifurrahman/covid19-radiography-database
      Images: 21,165 X-rays
   
   How to download:
   1. Create Kaggle account
   2. Install: pip install kaggle
   3. Get API token from kaggle.com/account
   4. Run: kaggle datasets download -d <dataset-name>

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 SOURCE 4: RADIOPAEDIA (Free, Registration Required)
   URL: https://radiopaedia.org/
   Images: Thousands of cases
   License: Creative Commons (with attribution)
   
   How to download:
   1. Create free account
   2. Browse cases by body part
   3. Download images (right-click → Save)
   4. Note: Respect rate limits

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔹 SOURCE 5: OPENI (Free, No Registration)
   URL: https://openi.nlm.nih.gov/
   Images: 3.7 million+ medical images
   License: Public domain
   
   How to download:
   1. Search for "chest x-ray", "fracture", etc.
   2. Click on images
   3. Download full resolution

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 RECOMMENDED DISTRIBUTION:

   Category        | Target Count | Sources
   ─────────────────────────────────────────────
   Chest           | 200 images   | NIH, Kaggle, OpenI
   Fracture        | 100 images   | Wikimedia, Radiopaedia
   Dental          | 50 images    | Wikimedia, Radiopaedia
   Spine           | 50 images    | Radiopaedia, OpenI
   Hand            | 50 images    | Wikimedia, Radiopaedia
   Knee            | 30 images    | Radiopaedia
   Skull           | 20 images    | Wikimedia, Radiopaedia
   ─────────────────────────────────────────────
   TOTAL           | 500 images   |

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚡ QUICK START (Automated):

   1. Run the sample scraper:
      python src/data_collection/scraper.py
   
   2. This will download ~10 sample images from Wikimedia
   
   3. For more images, use the manual methods above

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📝 METADATA FORMAT:

   After downloading, update dataset/metadata.csv:
   
   image_name,source_url,category,description,source
   chest_001.jpg,https://...,chest,Normal chest X-ray,NIH
   fracture_001.jpg,https://...,fracture,Wrist fracture,Wikimedia

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ LEGAL NOTES:

   ✓ All sources listed are public domain or Creative Commons
   ✓ Always check license before using
   ✓ Provide attribution where required
   ✓ This is for educational purposes only

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
    print(guide)

if __name__ == '__main__':
    print_collection_guide()
    
    print("\n" + "="*80)
    choice = input("\nDownload sample images from Wikimedia now? (y/n): ")
    
    if choice.lower() == 'y':
        print("\nStarting download...")
        import scraper
        s = scraper.XRayImageScraper()
        s.download_from_list(scraper.SAMPLE_XRAY_URLS)
        s.save_metadata()
        print("\n✓ Sample images downloaded!")
        print("✓ Check the 'dataset' folder")
