"""
Create a sample dataset with placeholder images for testing
This allows you to test the application while collecting real X-ray images
"""

from PIL import Image, ImageDraw, ImageFont
import pandas as pd
from pathlib import Path
import random

def create_sample_xray_image(filename, category, width=800, height=600):
    """Create a placeholder X-ray image for testing"""
    
    # Create grayscale image
    img = Image.new('L', (width, height), color=20)
    draw = ImageDraw.Draw(img)
    
    # Add some random "bone-like" structures
    for _ in range(50):
        x1 = random.randint(0, width)
        y1 = random.randint(0, height)
        x2 = x1 + random.randint(50, 200)
        y2 = y1 + random.randint(50, 200)
        color = random.randint(100, 200)
        draw.ellipse([x1, y1, x2, y2], fill=color, outline=color)
    
    # Add text label
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()
    
    text = f"{category.upper()} X-RAY\n(Sample Image)"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    x = (width - text_width) // 2
    y = (height - text_height) // 2
    
    draw.text((x, y), text, fill=255, font=font)
    
    return img

def create_sample_dataset(output_dir='dataset', num_images_per_category=10):
    """Create a complete sample dataset"""
    
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)
    
    categories = {
        'chest': 'Chest X-ray showing thoracic cavity',
        'fracture': 'X-ray showing bone fracture',
        'dental': 'Dental panoramic X-ray',
        'spine': 'Spinal column X-ray',
        'hand': 'Hand and wrist X-ray',
        'knee': 'Knee joint X-ray',
        'skull': 'Skull X-ray lateral view'
    }
    
    metadata = []
    image_count = 0
    
    print("Creating sample X-ray dataset...")
    print("=" * 60)
    
    for category, description in categories.items():
        print(f"\nCreating {num_images_per_category} {category} X-rays...")
        
        for i in range(1, num_images_per_category + 1):
            filename = f"{category}_{i:03d}.jpg"
            filepath = output_path / filename
            
            # Create image
            img = create_sample_xray_image(filename, category)
            img.save(filepath, 'JPEG', quality=85)
            
            # Add to metadata
            metadata.append({
                'image_name': filename,
                'source_url': 'https://sample-dataset.local',
                'category': category,
                'description': f'{description} - Sample {i}',
                'source': 'Generated Sample'
            })
            
            image_count += 1
            print(f"  ✓ Created {filename}")
    
    # Save metadata
    df = pd.DataFrame(metadata)
    df.to_csv(output_path / 'metadata.csv', index=False)
    
    print("\n" + "=" * 60)
    print(f"✓ Created {image_count} sample X-ray images")
    print(f"✓ Saved metadata to {output_path / 'metadata.csv'}")
    print("=" * 60)
    print("\nNOTE: These are placeholder images for testing.")
    print("Replace with real X-ray images for actual use.")
    print("\nSee COLLECTION_GUIDE.md for instructions on collecting real images.")
    
    return image_count

if __name__ == '__main__':
    print("""
╔══════════════════════════════════════════════════════════════════════════╗
║              SAMPLE X-RAY DATASET GENERATOR                              ║
╚══════════════════════════════════════════════════════════════════════════╝

This script creates placeholder X-ray images for testing the application.

⚠️  IMPORTANT: These are NOT real X-ray images!
   They are generated placeholders to test the search functionality.

For real X-ray images, see COLLECTION_GUIDE.md

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
""")
    
    choice = input("Create sample dataset? (y/n): ")
    
    if choice.lower() == 'y':
        num_per_category = input("\nImages per category (default 10): ").strip()
        num_per_category = int(num_per_category) if num_per_category else 10
        
        create_sample_dataset(num_images_per_category=num_per_category)
        
        print("\n✓ Sample dataset created!")
        print("\nNext steps:")
        print("1. Restart the Flask server (it will auto-reload)")
        print("2. Open http://localhost:5000")
        print("3. Try searching for 'chest', 'fracture', etc.")
        print("4. Upload one of the generated images for reverse search")
    else:
        print("\nCancelled. See COLLECTION_GUIDE.md for real image sources.")
