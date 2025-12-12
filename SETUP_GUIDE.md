# 🚀 Complete Setup Guide

This guide will help you set up the X-Ray Search System from scratch.

## 📋 Prerequisites

### Required Software
- **Python 3.8 or higher** - [Download Python](https://www.python.org/downloads/)
- **pip** - Python package manager (included with Python)
- **Git** - [Download Git](https://git-scm.com/downloads)

### System Requirements
- **RAM**: Minimum 4GB, recommended 8GB+
- **Storage**: 2GB free space for dataset and models
- **OS**: Windows, macOS, or Linux

## 🔧 Installation Steps

### 1. Clone the Repository

```bash
# Clone from GitHub
git clone https://github.com/yourusername/xray-search-system.git

# Navigate to project directory
cd xray-search-system
```

### 2. Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- PyTorch (deep learning)
- torchvision (computer vision)
- sentence-transformers (NLP)
- opencv-python (image processing)
- scikit-learn (machine learning)
- pandas, numpy (data processing)
- Pillow (image handling)

### 4. Download Dataset (Optional)

The repository includes sample images. To add more:

```bash
# Run dataset collection script
python src/data_collection/kaggle_downloader.py
```

Or manually place X-ray images in `dataset/` folder.

### 5. Build Feature Index

```bash
# This will extract and cache features from all images
python -c "from src.search.image_search import ImageSearchEngine; ImageSearchEngine()"
```

Expected output:
```
Building enhanced image feature index...
Extracting deep learning + traditional features...
Built and cached enhanced features for 763 images
```

### 6. Run the Application

```bash
python app.py
```

Expected output:
```
Built index for 763 images
Loaded cached enhanced features for 763 images
Search engines initialized successfully
 * Running on http://127.0.0.1:5000
```

### 7. Open in Browser

Navigate to: **http://localhost:5000**

## ✅ Verify Installation

### Run Tests

```bash
python ULTIMATE_FINAL_TEST.py
```

Expected output:
```
🎉🎉🎉 ALL TESTS PASSED! 🎉🎉🎉
Total Tests: 12
Passed: 12
Failed: 0
```

### Manual Testing

1. **Test Image Search**:
   - Upload a chest X-ray → Should return chest images
   - Upload a fracture X-ray → Should return fracture images

2. **Test Text Search**:
   - Search "chest" → Should return chest images
   - Search "fracture" → Should return fracture images
   - Search "dental" → Should return "No Results Found"

## 🐛 Troubleshooting

### Issue: ModuleNotFoundError

**Problem**: Missing Python packages

**Solution**:
```bash
pip install -r requirements.txt
```

### Issue: Port 5000 already in use

**Problem**: Another application is using port 5000

**Solution**: Change port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use port 5001
```

### Issue: Out of memory error

**Problem**: Not enough RAM for model loading

**Solution**:
- Close other applications
- Reduce batch size in code
- Use a machine with more RAM

### Issue: Slow image search

**Problem**: Feature extraction takes time

**Solution**:
- Features are cached after first run
- Subsequent searches will be faster
- Ensure `models/image_features.pkl` exists

### Issue: No images in dataset

**Problem**: Dataset folder is empty

**Solution**:
```bash
# Check if images exist
ls dataset/*.jpg

# If empty, run data collection
python src/data_collection/kaggle_downloader.py
```

### Issue: CUDA/GPU errors

**Problem**: PyTorch trying to use GPU but failing

**Solution**: Install CPU-only version:
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
```

## 🔐 Security Notes

### For Development
- Default settings are fine for local development
- Debug mode is enabled for easier troubleshooting

### For Production
1. **Disable debug mode** in `app.py`:
   ```python
   app.run(debug=False, host='0.0.0.0', port=5000)
   ```

2. **Use production server** (not Flask development server):
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

3. **Set up HTTPS** with SSL certificate

4. **Add authentication** for sensitive deployments

5. **Configure firewall** to restrict access

## 📁 Directory Structure

After setup, your directory should look like:

```
xray-search-system/
├── venv/                      # Virtual environment (if created)
├── dataset/
│   ├── metadata.csv          # Image metadata
│   ├── chest_*.jpg           # Chest X-rays
│   └── fracture_*.jpg        # Fracture X-rays
├── models/
│   ├── image_features.pkl    # Cached features
│   └── text_features.pkl     # Cached embeddings
├── uploads/                  # Temporary uploads
├── src/                      # Source code
├── app.py                    # Main application
└── requirements.txt          # Dependencies
```

## 🎓 Next Steps

1. **Explore the interface** - Try different searches
2. **Read the documentation** - Check README.md
3. **Run tests** - Verify everything works
4. **Customize** - Adjust thresholds and parameters
5. **Contribute** - See CONTRIBUTING.md

## 📞 Getting Help

If you encounter issues:

1. **Check this guide** - Most common issues are covered
2. **Read error messages** - They often indicate the problem
3. **Search existing issues** - Someone may have had the same problem
4. **Open a new issue** - Provide detailed information:
   - Error message
   - Steps to reproduce
   - Your environment (OS, Python version)
   - Screenshots if applicable

## 🎉 Success!

If you see the web interface and tests pass, you're all set! 

Start searching for X-ray images and explore the features.

---

**Need more help?** Open an issue on GitHub or contact the maintainers.
