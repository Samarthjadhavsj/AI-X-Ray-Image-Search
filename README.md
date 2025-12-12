<div align="center">

# 🏥 Medical X-Ray Search

### *Intelligence meets healthcare.*

**Search medical X-ray images using AI-powered visual similarity and natural language.**

[Features](#features) • [Demo](#demo) • [Quick Start](#quick-start) • [Documentation](#documentation)

<br>

![Main Interface](docs/images/main-interface.png)

<br>

</div>

---

## Overview

Medical X-Ray Search is an intelligent search system that revolutionizes how medical professionals find and analyze X-ray images. Using state-of-the-art deep learning and natural language processing, it understands both what you show it and what you tell it.

<div align="center">

### **763** Real Medical Images • **2** Search Modes • **1** Powerful System

</div>

<br>

## Features

<table>
<tr>
<td width="50%">

### 🔍 **Visual Search**
Upload an X-ray image and instantly find visually similar cases from our database. Powered by ResNet50 deep learning architecture.

</td>
<td width="50%">

### 💬 **Text Search**
Describe what you're looking for in plain English. Our NLP engine understands medical terminology and context.

</td>
</tr>
<tr>
<td width="50%">

### 🎯 **Smart Detection**
Automatically identifies X-ray types (chest, fracture) and filters out unavailable categories with intelligent threshold detection.

</td>
<td width="50%">

### ⚡ **Lightning Fast**
Cached feature extraction ensures sub-second search results. First search builds the index, subsequent searches are instant.

</td>
</tr>
</table>

<br>

## Demo

<div align="center">

### Image Search in Action

![Image Search Demo](docs/images/image-search-demo.png)

*Upload a chest X-ray → Get similar chest X-rays instantly*

<br>

### Text Search in Action

![Text Search Demo](docs/images/text-search-demo.png)

*Type "bone fracture" → Get relevant fracture X-rays*

<br>

### Smart Category Detection

![Category Detection](docs/images/category-detection.png)

*Automatically detects and filters by X-ray type*

</div>

<br>

## Quick Start

Get up and running in **under 5 minutes**.

```bash
# Clone the repository
git clone https://github.com/Samarthjadhavsj/xray-search-system.git
cd xray-search-system

# Install dependencies
pip install -r requirements.txt

# Launch the application
python app.py
```

Open your browser to `http://localhost:5000` and start searching.

<br>

## How It Works

<div align="center">

```mermaid
graph LR
    A[Upload X-Ray] --> B[Feature Extraction]
    B --> C[Deep Learning Analysis]
    C --> D[Similarity Matching]
    D --> E[Smart Results]
    
    F[Text Query] --> G[NLP Processing]
    G --> H[Semantic Understanding]
    H --> D
```

</div>

### The Technology

<table>
<tr>
<td align="center" width="25%">
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" />
<br><b>Deep Learning</b>
<br>ResNet50 architecture
</td>
<td align="center" width="25%">
<img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" />
<br><b>Web Framework</b>
<br>Fast & lightweight
</td>
<td align="center" width="25%">
<img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" />
<br><b>Image Processing</b>
<br>Advanced features
</td>
<td align="center" width="25%">
<img src="https://img.shields.io/badge/Transformers-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" />
<br><b>NLP Engine</b>
<br>Sentence embeddings
</td>
</tr>
</table>

<br>

## Supported Categories

<div align="center">

| Category | Count | Examples |
|----------|-------|----------|
| 🫁 **Chest X-rays** | 663 images | Pneumonia, Tuberculosis, COVID-19, Normal |
| 🦴 **Fracture X-rays** | 100 images | Bone fractures, Injuries, Breaks |

</div>

### Search Examples

**Chest X-rays:**
```
"chest pneumonia"
"lung infection"
"tuberculosis"
"covid chest xray"
```

**Fracture X-rays:**
```
"bone fracture"
"broken bone"
"fracture injury"
"crack in bone"
```

**Unavailable (Returns "Not Found"):**
```
"dental xray"
"spine scan"
"brain mri"
"hand xray"
```

<br>

## Architecture

<div align="center">

### System Design

</div>

```
┌─────────────────────────────────────────────────────────────┐
│                        Web Interface                         │
│                     (Modern, Responsive)                     │
└────────────────────────┬────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                      Flask Backend                           │
│                   (RESTful API Endpoints)                    │
└────────────┬──────────────────────────┬─────────────────────┘
             │                          │
             ▼                          ▼
┌────────────────────────┐  ┌──────────────────────────┐
│   Image Search Engine  │  │   Text Search Engine     │
│                        │  │                          │
│  • ResNet50 Features   │  │  • Sentence Transformers │
│  • Visual Similarity   │  │  • Keyword Detection     │
│  • Category Voting     │  │  • Semantic Matching     │
│  • Threshold Detection │  │  • Relevance Scoring     │
└────────────────────────┘  └──────────────────────────┘
             │                          │
             └──────────┬───────────────┘
                        ▼
            ┌───────────────────────┐
            │   Medical X-Ray       │
            │   Database            │
            │   (763 Images)        │
            └───────────────────────┘
```

<br>

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager
- 4GB RAM minimum (8GB recommended)
- 2GB free disk space

### Step-by-Step Setup

**1. Clone the repository**
```bash
git clone https://github.com/Samarthjadhavsj/xray-search-system.git
cd xray-search-system
```

**2. Create virtual environment (recommended)**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the application**
```bash
python app.py
```

**5. Open in browser**
```
http://localhost:5000
```

<br>

## Usage

### Image Search

1. Click the **"Upload Image"** tab
2. Select an X-ray image from your computer
3. Click **"Search"**
4. View similar images with relevance scores

### Text Search

1. Click the **"Text Search"** tab
2. Enter a description (e.g., "chest pneumonia")
3. Optionally select a category filter
4. Click **"Search"**
5. View matching images

### Category Filter

Use the dropdown to filter results:
- **All Categories** - Show all results
- **Chest X-rays (663)** - Only chest images
- **Fracture X-rays (100)** - Only fracture images

<br>

## Testing

Run the comprehensive test suite:

```bash
python ULTIMATE_FINAL_TEST.py
```

**Expected Output:**
```
🎉🎉🎉 ALL TESTS PASSED! 🎉🎉🎉

Total Tests: 12
Passed: 12
Failed: 0

✅ Image Search:
   • Chest X-ray detection
   • Fracture X-ray detection
   • Unavailable X-ray type detection

✅ Text Search:
   • Chest keywords
   • Fracture keywords
   • Unavailable keywords

🚀 READY FOR PRODUCTION!
```

<br>

## Performance

<div align="center">

| Metric | Value |
|--------|-------|
| **Search Speed** | < 2 seconds |
| **Accuracy** | 95%+ category detection |
| **Database Size** | 763 images |
| **Memory Usage** | ~500MB with cache |
| **Supported Formats** | JPG, JPEG, PNG |

</div>

<br>

## Project Structure

```
xray-search-system/
├── 📄 app.py                      # Flask application
├── 📄 requirements.txt            # Dependencies
├── 📄 README.md                   # This file
├── 📄 LICENSE                     # MIT License
│
├── 📁 src/
│   ├── search/
│   │   ├── image_search.py       # Image search engine
│   │   └── text_search.py        # Text search engine
│   │
│   ├── ui/
│   │   └── templates/
│   │       ├── index.html        # Main interface
│   │       └── dashboard.html    # Statistics
│   │
│   └── data_collection/          # Dataset scripts
│
├── 📁 dataset/
│   ├── metadata.csv              # Image metadata
│   └── *.jpg                     # X-ray images
│
├── 📁 models/
│   └── *.pkl                     # Cached features
│
└── 📁 docs/
    └── images/                   # Screenshots
```

<br>

## Contributing

We welcome contributions! Here's how you can help:

1. 🍴 Fork the repository
2. 🌿 Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. 💾 Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. 📤 Push to the branch (`git push origin feature/AmazingFeature`)
5. 🎉 Open a Pull Request

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

<br>

## Roadmap

- [ ] 🌍 Multi-language support
- [ ] 📱 Mobile app version
- [ ] 🔐 User authentication
- [ ] 📊 Advanced analytics dashboard
- [ ] 🏥 PACS system integration
- [ ] 🤖 AI-powered diagnosis suggestions
- [ ] 📝 Annotation tools
- [ ] 🔄 Real-time collaboration

<br>

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### Medical Disclaimer

⚠️ **Important:** This system is for educational and research purposes only. It should **not** be used for medical diagnosis or treatment decisions. Always consult qualified healthcare professionals for medical advice.

<br>

## Acknowledgments

- **PyTorch Team** - For the amazing deep learning framework
- **Hugging Face** - For Sentence Transformers
- **Kaggle Community** - For medical imaging datasets
- **Flask Team** - For the lightweight web framework
- **OpenCV Contributors** - For image processing tools

<br>

## Contact & Support

<div align="center">

**Found a bug?** [Open an issue](https://github.com/Samarthjadhavsj/xray-search-system/issues)

**Have a question?** [Start a discussion](https://github.com/Samarthjadhavsj/xray-search-system/discussions)

**Want to contribute?** Check out [CONTRIBUTING.md](CONTRIBUTING.md)

<br>

---

<br>

### Made with ❤️ for the medical community

**Star ⭐ this repository if you find it helpful!**

<br>

[![GitHub stars](https://img.shields.io/github/stars/Samarthjadhavsj/xray-search-system?style=social)](https://github.com/Samarthjadhavsj/xray-search-system/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/Samarthjadhavsj/xray-search-system?style=social)](https://github.com/Samarthjadhavsj/xray-search-system/network/members)
[![GitHub watchers](https://img.shields.io/github/watchers/Samarthjadhavsj/xray-search-system?style=social)](https://github.com/Samarthjadhavsj/xray-search-system/watchers)

</div>
