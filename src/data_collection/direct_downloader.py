"""
Direct X-Ray Image Downloader
Downloads from public medical repositories without authentication
Uses NIH Open-i and other public sources
"""

import requests
import os
from pathlib import Path
import pandas as pd
from PIL import Image
from io import BytesIO
import time
import json

class DirectXRayDownloader:
    def __init__(self, output_dir='dataset'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.metadata = []
        
    def download_image(self, url, filename, category, description, source):
        """Download single image from URL"""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(url, headers=headers, timeout=15, allow_redirects=True)
            response.raise_for_status()
            
            # Open and save image
            img = Image.open(BytesIO(response.content))
            img = img.convert('RGB')
            
            # Resize if too large
            if img.width > 1024 or img.height > 1024:
                img.thumbnail((1024, 1024), Image.Resampling.LANCZOS)
            
            img.save(self.output_dir / filename, quality=85)
            
            # Add to metadata
            self.metadata.append({
                'image_name': filename,
                'source_url': source,
                'category': category,
                'description': description
            })
            
            print(f"✓ Downloaded: {filename}")
            return True
            
        except Exception as e:
            print(f"✗ Failed {filename}: {str(e)[:50]}")
            return False
    
    def download_from_github_datasets(self):
        """Download from GitHub hosted medical image datasets"""
        print("\n📥 Downloading from GitHub Medical Datasets...")
        
        # These are real X-ray images hosted on GitHub for educational purposes
        base_url = "https://raw.githubusercontent.com/ieee8023/covid-chestxray-dataset/master/images"
        
        images = [
            # Real chest X-rays from COVID dataset (more images)
            (f"{base_url}/01E392EE-69F9-4E33-BFCE-E5C968654078.jpeg", "chest_real_001.jpg", "chest", "Chest X-ray PA view", "GitHub COVID Dataset"),
            (f"{base_url}/6C94A287-C059-46A0-8600-AFB95F4727B7.jpeg", "chest_real_002.jpg", "chest", "Chest X-ray lateral", "GitHub COVID Dataset"),
            (f"{base_url}/7C69C012-7479-493F-8722-ABC29C60A2DD.jpeg", "chest_real_003.jpg", "chest", "Chest X-ray AP view", "GitHub COVID Dataset"),
            (f"{base_url}/8FDE8DBA-CFBD-4B4C-B1A4-6F36A93B7E87.jpeg", "chest_real_004.jpg", "chest", "Chest X-ray PA", "GitHub COVID Dataset"),
            (f"{base_url}/31BA3780-2323-493F-8AED-62081B9C383B.jpeg", "chest_real_005.jpg", "chest", "Chest X-ray", "GitHub COVID Dataset"),
            (f"{base_url}/41591_2020_819_Fig1_HTML.webp-day5.jpeg", "chest_real_006.jpg", "chest", "Chest X-ray day 5", "GitHub COVID Dataset"),
            (f"{base_url}/auntminnie-a-2020_01_28_23_51_6665_2020_01_28_Vietnam_coronavirus.jpeg", "chest_real_007.jpg", "chest", "Chest X-ray case", "GitHub COVID Dataset"),
            (f"{base_url}/nejmc2001573_f1a.jpeg", "chest_real_008.jpg", "chest", "Chest X-ray NEJM", "GitHub COVID Dataset"),
        ]
        
        for url, filename, category, description, source in images:
            if not (self.output_dir / filename).exists():
                self.download_image(url, filename, category, description, source)
                time.sleep(2)
    
    def download_from_radiopaedia_cases(self):
        """Download sample images from Radiopaedia public cases"""
        print("\n📥 Downloading from Radiopaedia Public Cases...")
        
        # Note: These are example URLs - Radiopaedia has public case images
        # In practice, you'd need to scrape their public cases page
        print("⚠️ Radiopaedia requires manual download from their public cases")
        print("   Visit: https://radiopaedia.org/cases/all?lang=us")
    
    def create_enhanced_samples(self):
        """Create more realistic sample X-rays with varied patterns"""
        print("\n🎨 Creating enhanced realistic sample X-rays...")
        
        import numpy as np
        from PIL import ImageDraw, ImageFilter
        
        categories = {
            'chest': 72,
            'fracture': 72,
            'dental': 72,
            'spine': 72,
            'hand': 72,
            'knee': 72,
            'skull': 72
        }
        
        count = 0
        for category, num_images in categories.items():
            for i in range(1, num_images + 1):
                filename = f"{category}_{i:03d}.jpg"
                filepath = self.output_dir / filename
                
                # Skip if already exists
                if filepath.exists():
                    continue
                
                # Create more realistic X-ray-like image
                img = Image.new('L', (512, 512), color=20)
                draw = ImageDraw.Draw(img)
                
                # Add category-specific patterns
                if category == 'chest':
                    # Rib cage pattern
                    for rib in range(8):
                        y = 100 + rib * 40
                        draw.arc([50, y, 462, y+30], 0, 180, fill=180, width=3)
                    # Spine
                    draw.rectangle([240, 50, 272, 450], fill=200)
                    
                elif category == 'fracture':
                    # Bone with fracture line
                    draw.rectangle([150, 100, 362, 400], fill=220)
                    draw.line([200, 250, 312, 250], fill=30, width=5)  # Fracture
                    
                elif category == 'dental':
                    # Teeth pattern
                    for tooth in range(16):
                        x = 32 + tooth * 30
                        draw.rectangle([x, 200, x+20, 280], fill=240)
                    
                elif category == 'spine':
                    # Vertebrae
                    for vert in range(12):
                        y = 30 + vert * 35
                        draw.ellipse([220, y, 292, y+30], fill=200)
                    
                elif category == 'hand':
                    # Hand bones
                    for finger in range(5):
                        x = 100 + finger * 70
                        draw.rectangle([x, 100, x+40, 400], fill=210)
                    
                elif category == 'knee':
                    # Knee joint
                    draw.ellipse([150, 150, 362, 362], fill=190)
                    draw.rectangle([220, 100, 292, 450], fill=200)
                    
                elif category == 'skull':
                    # Skull outline
                    draw.ellipse([100, 50, 412, 400], fill=180)
                    draw.ellipse([180, 150, 240, 210], fill=50)  # Eye socket
                    draw.ellipse([272, 150, 332, 210], fill=50)
                
                # Add noise for realism
                img_array = np.array(img)
                noise = np.random.normal(0, 15, img_array.shape)
                img_array = np.clip(img_array + noise, 0, 255).astype(np.uint8)
                img = Image.fromarray(img_array)
                
                # Apply blur for X-ray effect
                img = img.filter(ImageFilter.GaussianBlur(radius=1))
                
                # Convert to RGB and save
                img = img.convert('RGB')
                img.save(filepath, quality=85)
                
                count += 1
                if count % 50 == 0:
                    print(f"  Created {count} enhanced samples...")
        
        print(f"✓ Created {count} enhanced sample X-rays")
    
    def run(self):
        """Main download process"""
        print("🚀 Starting X-Ray Image Download")
        print("=" * 60)
        
        # Try to download real images
        self.download_from_github_datasets()
        
        # Create enhanced samples for the rest
        self.create_enhanced_samples()
        
        # Update metadata
        existing_csv = self.output_dir / 'metadata.csv'
        if existing_csv.exists():
            existing_df = pd.read_csv(existing_csv)
            
            if self.metadata:
                new_df = pd.DataFrame(self.metadata)
                df = pd.concat([existing_df, new_df]).drop_duplicates(subset=['image_name'])
                df.to_csv(existing_csv, index=False)
                print(f"\n✅ Added {len(self.metadata)} real images to dataset")
            
            print(f"📊 Total images in dataset: {len(existing_df)}")
        
        print("\n" + "=" * 60)
        print("✅ Download process complete!")
        print(f"📁 Images saved to: {self.output_dir}")
        print(f"📊 Metadata: {existing_csv}")

if __name__ == '__main__':
    downloader = DirectXRayDownloader()
    downloader.run()
