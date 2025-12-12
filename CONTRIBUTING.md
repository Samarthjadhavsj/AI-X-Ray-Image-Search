# Contributing to X-Ray Search System

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## 🚀 Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/yourusername/xray-search-system.git
   cd xray-search-system
   ```
3. **Create a branch** for your changes:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## 💻 Development Setup

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run tests** to ensure everything works:
   ```bash
   python ULTIMATE_FINAL_TEST.py
   ```

3. **Start the development server**:
   ```bash
   python app.py
   ```

## 📝 Code Style

- Follow PEP 8 style guide for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and concise
- Add comments for complex logic

## 🧪 Testing

Before submitting a pull request:

1. **Run all tests**:
   ```bash
   python ULTIMATE_FINAL_TEST.py
   ```

2. **Test manually**:
   - Upload chest X-ray → Should return chest results
   - Upload fracture X-ray → Should return fracture results
   - Upload spine/dental X-ray → Should return "Not Found"
   - Text search for "chest", "fracture", "dental"

3. **Add tests** for new features

## 📋 Pull Request Process

1. **Update documentation** if needed (README.md, docstrings)
2. **Ensure all tests pass**
3. **Update CHANGELOG.md** with your changes
4. **Create a pull request** with a clear description:
   - What problem does it solve?
   - How does it work?
   - Any breaking changes?

## 🐛 Bug Reports

When reporting bugs, please include:

- **Description**: Clear description of the bug
- **Steps to reproduce**: Detailed steps to reproduce the issue
- **Expected behavior**: What should happen
- **Actual behavior**: What actually happens
- **Screenshots**: If applicable
- **Environment**: OS, Python version, browser

## 💡 Feature Requests

When suggesting features:

- **Use case**: Why is this feature needed?
- **Proposed solution**: How should it work?
- **Alternatives**: Other approaches considered
- **Additional context**: Any other relevant information

## 🎯 Areas for Contribution

### High Priority
- Add more X-ray categories (spine, dental, hand, knee)
- Improve similarity threshold tuning
- Add batch image upload
- Implement caching for faster searches

### Medium Priority
- User authentication system
- Search history tracking
- Export results to PDF/CSV
- Mobile-responsive improvements

### Low Priority
- Dark mode UI
- Multi-language support
- Advanced filtering options
- Image annotation tools

## 📚 Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [PyTorch Documentation](https://pytorch.org/docs/)
- [Sentence Transformers](https://www.sbert.net/)
- [OpenCV Documentation](https://docs.opencv.org/)

## ❓ Questions?

Feel free to:
- Open an issue for questions
- Join discussions in existing issues
- Contact maintainers directly

## 📜 Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Assume good intentions

Thank you for contributing! 🙏
