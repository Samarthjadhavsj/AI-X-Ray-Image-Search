# 📸 Screenshot Guide

## Required Screenshots

To complete the README, you need to add these screenshots to the `docs/images/` folder:

### 1. **main-interface.png**
- **What to capture**: The main search page showing both tabs (Upload Image and Text Search)
- **Recommended size**: 1200x800px
- **Tips**: 
  - Show the clean, modern interface
  - Include the category dropdown
  - Make sure the UI looks professional

### 2. **image-search-demo.png**
- **What to capture**: Results after uploading a chest X-ray
- **Recommended size**: 1200x800px
- **Tips**:
  - Upload a chest X-ray image
  - Show the search results with similar chest X-rays
  - Include relevance scores
  - Show at least 6-8 results

### 3. **text-search-demo.png**
- **What to capture**: Results after searching "bone fracture"
- **Recommended size**: 1200x800px
- **Tips**:
  - Type "bone fracture" in the text search
  - Show the fracture X-ray results
  - Include relevance scores
  - Show the search query in the input field

### 4. **category-detection.png**
- **What to capture**: The category dropdown filter in action
- **Recommended size**: 1200x800px
- **Tips**:
  - Show the dropdown menu expanded
  - Highlight the three options:
    - All Categories
    - Chest X-rays (663)
    - Fracture X-rays (100)

## How to Take Screenshots

### Windows
1. Open the application in browser (http://localhost:5000)
2. Press `Windows + Shift + S` for Snipping Tool
3. Select the area to capture
4. Save to `docs/images/` folder

### macOS
1. Open the application in browser (http://localhost:5000)
2. Press `Cmd + Shift + 4` then `Space` to capture window
3. Or press `Cmd + Shift + 4` to select area
4. Save to `docs/images/` folder

### Linux
1. Open the application in browser (http://localhost:5000)
2. Use `gnome-screenshot` or `flameshot`
3. Save to `docs/images/` folder

## Screenshot Checklist

- [ ] main-interface.png (Main page)
- [ ] image-search-demo.png (Image search results)
- [ ] text-search-demo.png (Text search results)
- [ ] category-detection.png (Category filter)

## Tips for Great Screenshots

1. **Clean Browser**: Remove bookmarks bar, close unnecessary tabs
2. **Full Screen**: Use F11 for full-screen browser view
3. **Good Lighting**: If capturing X-rays, ensure they're visible
4. **Consistent Size**: Try to keep all screenshots similar dimensions
5. **Professional Look**: Make sure UI looks polished

## Optional Screenshots

You can also add:
- **no-results.png** - Showing "No Results Found" message
- **dashboard.png** - Statistics dashboard (if available)
- **mobile-view.png** - Mobile responsive view

## After Adding Screenshots

1. Place all images in `docs/images/` folder
2. Verify the README displays them correctly
3. Commit and push to GitHub:
   ```bash
   git add docs/images/
   git commit -m "Add screenshots to README"
   git push
   ```

## Image Optimization (Optional)

To reduce file size:
- Use PNG for UI screenshots (better quality)
- Use JPG for X-ray images (smaller size)
- Compress images using tools like:
  - TinyPNG (https://tinypng.com/)
  - ImageOptim (macOS)
  - GIMP (all platforms)

## Need Help?

If you need help taking or editing screenshots:
1. Use browser developer tools (F12) to adjust viewport
2. Use online tools like Canva for adding annotations
3. Use Photoshop/GIMP for professional editing

---

**Once you add the screenshots, your README will look amazing!** 🎉
