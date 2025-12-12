# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-01-XX

### 🎉 Initial Release

#### Added
- **Image Search Engine**
  - Upload X-ray images to find similar images
  - ResNet50 deep learning feature extraction
  - Traditional image features (histogram, edges, texture)
  - Visual similarity using cosine similarity
  - Category detection via visual voting
  - Similarity threshold for unavailable X-ray types

- **Text Search Engine**
  - Natural language search for X-ray images
  - Sentence Transformer embeddings
  - Keyword-based category detection
  - Relevance threshold filtering
  - Word boundary matching for accurate keyword detection

- **Web Interface**
  - Clean, modern UI design
  - Dual search modes (image and text)
  - Category filter dropdown
  - Real-time search results
  - Relevance score display
  - "No Results Found" messaging

- **Dataset**
  - 663 chest X-ray images (COVID-19, TB, pneumonia)
  - 100 fracture X-ray images
  - Metadata with categories and descriptions

- **Testing**
  - Comprehensive test suite (12 tests)
  - Image search tests
  - Text search tests
  - Unavailable X-ray type detection tests

#### Features
- ✅ Automatic category detection (chest vs fracture)
- ✅ Unavailable X-ray type detection (spine, dental, brain, etc.)
- ✅ Smart relevance filtering
- ✅ Category-based result boosting
- ✅ Cached feature extraction for fast searches

### Fixed

#### [1.0.0-rc2] - 2025-01-XX
- **Critical Bug**: Fixed feature normalization in image search
  - Issue: Query features normalized independently, causing all similarities to be 0
  - Solution: Store and reuse the same StandardScaler for queries
  - Impact: Fracture detection now works correctly

- **Bug**: Text search for "fracture" returned empty results
  - Issue: Word "fracture" contains "ct" substring, triggering brain scan filter
  - Solution: Implemented word boundary matching instead of substring matching
  - Impact: All fracture-related keywords now work correctly

- **Bug**: Spine/dental X-rays returning chest results
  - Issue: No similarity threshold check for dissimilar images
  - Solution: Added threshold (avg_top10 < 0.30 AND max < 0.45)
  - Impact: Unavailable X-ray types now return "Not Found"

#### [1.0.0-rc1] - 2025-01-XX
- Initial development version
- Basic image and text search functionality
- Dataset collection and preprocessing

### Technical Details

#### Image Search Algorithm
1. Extract features using ResNet50 + traditional methods
2. Normalize using stored StandardScaler
3. Compute cosine similarity
4. Check similarity threshold
5. Visual voting for category detection
6. Apply category boost (10x same, 0.1x other)
7. Return top 10 results

#### Text Search Algorithm
1. Encode query with Sentence Transformer
2. Check unavailable keywords (word boundary)
3. Detect category from keywords
4. Compute similarity with descriptions
5. Filter by relevance threshold (15%)
6. Filter by detected category
7. Return top 10 results

### Performance
- Image search: ~2-3 seconds per query
- Text search: ~1-2 seconds per query
- Feature caching: 763 images indexed
- Memory usage: ~500MB with cached features

### Known Limitations
- Only supports chest and fracture X-rays
- Requires good quality X-ray images
- English language only for text search
- Single image upload at a time

## [Unreleased]

### Planned Features
- [ ] Additional X-ray categories (spine, dental, hand, knee)
- [ ] Batch image upload
- [ ] User authentication
- [ ] Search history
- [ ] Export results to PDF
- [ ] Mobile app version
- [ ] Multi-language support
- [ ] Advanced filtering options

### Under Consideration
- [ ] Real-time image annotation
- [ ] Integration with PACS systems
- [ ] Collaborative features
- [ ] API for external applications
- [ ] Machine learning model fine-tuning

---

## Version History

- **1.0.0** - Initial stable release
- **1.0.0-rc2** - Release candidate with critical bug fixes
- **1.0.0-rc1** - First release candidate
- **0.1.0** - Development version

## Migration Guide

### From 0.x to 1.0.0
No migration needed - first stable release.

## Support

For questions about changes or upgrades, please:
- Check the [README.md](README.md)
- Open an issue on GitHub
- Contact the maintainers

---

**Note**: This project follows semantic versioning. Breaking changes will increment the major version.
