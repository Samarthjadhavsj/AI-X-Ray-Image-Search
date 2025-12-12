"""
Kaggle Dataset Downloader for X-Ray Images
Automates downloading from Kaggle datasets
"""

import os
import subprocess
import shutil
from pathlib import Path
import pandas as pd
from tqdm import tqdm

class KaggleXRayDownloader:
    def __init__(self, output_dir='dataset'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.temp_dir = Path('temp_kaggle')
        self.temp_dir.mkdir(exist_ok=True)
    
    def check_kaggle_setup(self):
        """Check if Kaggle CLI is set up"""
        try:
            result = subprocess.run(['kaggle', '--version'], 
                                  capture_output=True, text=True)
            print(f"✓ Kaggle CLI installed: {result.stdout.strip()}")
            return True
        except FileNotFoundError:
            print("✗ Kaggle CLI not installed")
            print("\nInstall with: pip install kaggle")
            return False
        except Exception as e:
            print(f"✗ Error checking Kaggle: {e}")
            return False
    
    def setup_kaggle_api(self):
        """Guide user through Kaggle API setup"""
        print("""
╔══════════════════════════════════════════════════════════════════════════╗
║                    KAGGLE API SETUP GUIDE                                ║
╚══════════════════════════════════════════════════════════════════════════╝

1. Go to https://www.kaggle.com/account
2. Scroll to "API" section
3. Click "Create New API Token"
4. Download kaggle.json file

5. Place kaggle.json in:
   Windows: C:\\Users\\<username>\\.kaggle\\kaggle.json
   Linux/Mac: ~/.kaggle/kaggle.json

6. Run this script again

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")
    
    def download_chest_xray_pneumonia(self, num_images=200):
        """Download Chest X-Ray Images (Pneumonia) dataset"""
        print("\n📥 Downloading Chest X-Ray Images (Pneumonia)...")
        
        dataset_name = "paultimothymooney/chest-xray-pneumonia"
        
        try:
            # Download dataset
            cmd = ['kaggle', 'datasets', 'download', '-d', dataset_name, 
                   '-p', str(self.temp_dir)]
            subprocess.run(cmd, check=True)
            
            # Unzip
            import zipfile
            zip_path = self.temp_dir / 'chest-xray-pneumonia.zip'
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(self.temp_dir)
            
            # Copy images
            self._copy_images_from_kaggle(
                self.temp_dir / 'chest_xray',
                'chest',
                num_images,
                'Kaggle-Pneumonia'
            )
            
            print(f"✓ Downloaded {num_images} chest X-rays from Kaggle")
            
        except subprocess.CalledProcessError:
            print("✗ Failed to download. Check Kaggle API setup.")
            self.setup_kaggle_api()
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def download_covid_radiography(self, num_images=150):
        """Download COVID-19 Radiography Database"""
        print("\n📥 Downloading COVID-19 Radiography Database...")
        
        dataset_name = "tawsifurrahman/covid19-radiography-database"
        
        try:
            cmd = ['kaggle', 'datasets', 'download', '-d', dataset_name,
                   '-p', str(self.temp_dir)]
            subprocess.run(cmd, check=True)
            
            # Unzip and copy
            import zipfile
            zip_path = self.temp_dir / 'covid19-radiography-database.zip'
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(self.temp_dir)
            
            self._copy_images_from_kaggle(
                self.temp_dir / 'COVID-19_Radiography_Dataset',
                'chest',
                num_images,
                'Kaggle-COVID19'
            )
            
            print(f"✓ Downloaded {num_images} COVID-19 X-rays from Kaggle")
            
        except Exception as e:
            print(f"✗ Error: {e}")
    
    def _copy_images_from_kaggle(self, source_dir, category, num_images, source_name):
        """Copy images from Kaggle dataset to our dataset folder"""
        
        # Find all image files
        image_files = []
        for ext in ['*.jpg', '*.jpeg', '*.png']:
            image_files.extend(source_dir.rglob(ext))
        
        # Copy first num_images
        metadata = []
        for idx, img_path in enumerate(tqdm(image_files[:num_images], 
                                            desc=f"Copying {category} images")):
            try:
                new_filename = f"{category}_kaggle_{idx+1:03d}{img_path.suffix}"
                dest_path = self.output_dir / new_filename
                
                shutil.copy2(img_path, dest_path)
                
                metadata.append({
                    'image_name': new_filename,
                    'source_url': f'https://www.kaggle.com/{source_name}',
                    'category': category,
                    'description': f'{category.title()} X-ray from Kaggle',
                    'source': source_name
                })
                
            except Exception as e:
                print(f"Error copying {img_path}: {e}")
        
        # Update metadata
        self._update_metadata(metadata)
    
    def _update_metadata(self, new_metadata):
        """Update metadata CSV"""
        metadata_file = self.output_dir / 'metadata.csv'
        
        if metadata_file.exists():
            existing_df = pd.read_csv(metadata_file)
            new_df = pd.DataFrame(new_metadata)
            combined_df = pd.concat([existing_df, new_df], ignore_index=True)
        else:
            combined_df = pd.DataFrame(new_metadata)
        
        combined_df = combined_df.drop_duplicates(subset=['image_name'])
        combined_df.to_csv(metadata_file, index=False)
    
    def cleanup(self):
        """Clean up temporary files"""
        if self.temp_dir.exists():
            shutil.rmtree(self.temp_dir)
            print("✓ Cleaned up temporary files")

def main():
    print("""
╔══════════════════════════════════════════════════════════════════════════╗
║              KAGGLE X-RAY DATASET DOWNLOADER                             ║
╚══════════════════════════════════════════════════════════════════════════╝

This script downloads X-ray images from Kaggle datasets.

Available datasets:
1. Chest X-Ray Images (Pneumonia) - 5,863 images
2. COVID-19 Radiography Database - 21,165 images

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")
    
    downloader = KaggleXRayDownloader()
    
    # Check Kaggle setup
    if not downloader.check_kaggle_setup():
        print("\n❌ Please install Kaggle CLI first:")
        print("   pip install kaggle")
        return
    
    # Check API credentials
    kaggle_json = Path.home() / '.kaggle' / 'kaggle.json'
    if not kaggle_json.exists():
        downloader.setup_kaggle_api()
        return
    
    print("\n✓ Kaggle API configured")
    
    # Download datasets
    try:
        print("\n" + "="*80)
        print("DOWNLOADING DATASETS")
        print("="*80)
        
        # Download chest X-rays
        downloader.download_chest_xray_pneumonia(num_images=200)
        
        # Download COVID-19 X-rays
        downloader.download_covid_radiography(num_images=150)
        
        print("\n" + "="*80)
        print("✓ DOWNLOAD COMPLETE")
        print("="*80)
        
        # Show statistics
        metadata_file = Path('dataset/metadata.csv')
        if metadata_file.exists():
            df = pd.read_csv(metadata_file)
            print(f"\nTotal images: {len(df)}")
            print("\nBy category:")
            print(df['category'].value_counts())
            print("\nBy source:")
            print(df['source'].value_counts())
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Download interrupted by user")
    finally:
        downloader.cleanup()
    
    print("\n✓ Done! Restart Flask server to index new images.")

if __name__ == '__main__':
    main()
