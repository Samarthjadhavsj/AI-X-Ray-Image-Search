# ⚡ Quick Start Guide

Get up and running in 5 minutes!

## 🚀 Installation

```bash
# 1. Clone repository
git clone https://github.com/yourusername/xray-search-system.git
cd xray-search-system

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run application
python app.py

# 4. Open browser
# Navigate to: http://localhost:5000
```

## 🎯 Usage

### Image Search
1. Click **"Upload Image"** tab
2. Select an X-ray image
3. Click **"Search"**
4. View similar images

### Text Search
1. Click **"Text Search"** tab
2. Type description (e.g., "chest pneumonia")
3. Click **"Search"**
4. View matching images

## 📝 Example Queries

**Chest X-rays:**
- "chest"
- "lung pneumonia"
- "tuberculosis"
- "covid chest"

**Fracture X-rays:**
- "fracture"
- "broken bone"
- "bone injury"

**Unavailable (returns "Not Found"):**
- "dental"
- "spine"
- "brain scan"

## ✅ Verify Installation

```bash
# Run tests
python ULTIMATE_FINAL_TEST.py

# Expected: All 12 tests pass
```

## 🐛 Common Issues

**Port already in use?**
```python
# Edit app.py, change port:
app.run(debug=True, port=5001)
```

**Missing packages?**
```bash
pip install -r requirements.txt
```

**Slow first search?**
- Normal! Features are being cached
- Subsequent searches will be faster

## 📚 More Information

- **Full Setup**: See [SETUP_GUIDE.md](SETUP_GUIDE.md)
- **Documentation**: See [README.md](README.md)
- **Contributing**: See [CONTRIBUTING.md](CONTRIBUTING.md)

## 🎉 That's it!

You're ready to search X-ray images!

---

**Need help?** Open an issue on GitHub.
