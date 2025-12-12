from flask import Flask, render_template, request, jsonify, send_from_directory
from pathlib import Path
import os
from src.search.text_search import TextSearchEngine
from src.search.image_search import ImageSearchEngine

app = Flask(__name__, template_folder='src/ui/templates')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Initialize search engines
text_engine = None
image_engine = None

def init_engines():
    global text_engine, image_engine
    try:
        text_engine = TextSearchEngine()
        image_engine = ImageSearchEngine()
        print("Search engines initialized successfully")
    except Exception as e:
        print(f"Warning: Could not initialize search engines: {e}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/api/stats')
def get_stats():
    """Get dataset statistics"""
    try:
        metadata = pd.read_csv('dataset/metadata.csv')
        
        # Count real vs sample images
        real_sources = ['Kaggle', 'GitHub']
        real_count = sum(1 for src in metadata['source_url'] if any(r in str(src) for r in real_sources))
        
        stats = {
            'total': len(metadata),
            'real_images': real_count,
            'sample_images': len(metadata) - real_count,
            'by_category': metadata['category'].value_counts().to_dict(),
            'by_source': metadata.groupby(metadata['source_url'].str.contains('Kaggle|GitHub|TB|COVID', na=False, regex=True))['image_name'].count().to_dict()
        }
        
        # Clean up source names
        source_counts = {}
        for _, row in metadata.iterrows():
            source = str(row['source_url'])
            if 'Kaggle' in source or 'COVID' in source or 'TB' in source:
                if 'COVID' in source:
                    key = 'COVID-19 Dataset'
                elif 'TB' in source:
                    key = 'Tuberculosis Dataset'
                elif 'Fracture' in source:
                    key = 'Fracture Dataset'
                else:
                    key = 'Kaggle Datasets'
            elif 'GitHub' in source:
                key = 'GitHub Medical'
            else:
                key = 'Sample Images'
            source_counts[key] = source_counts.get(key, 0) + 1
        
        stats['by_source'] = source_counts
        
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/export/<format>')
def export_results(format):
    """Export search results"""
    try:
        metadata = pd.read_csv('dataset/metadata.csv')
        
        if format == 'csv':
            return metadata.to_csv(index=False), 200, {
                'Content-Type': 'text/csv',
                'Content-Disposition': 'attachment; filename=xray_dataset.csv'
            }
        elif format == 'json':
            return jsonify(metadata.to_dict('records'))
        else:
            return jsonify({'error': 'Invalid format'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/dataset/<path:filename>')
def serve_image(filename):
    return send_from_directory('dataset', filename)

@app.route('/api/search/text', methods=['POST'])
def search_text():
    try:
        data = request.get_json()
        query = data.get('query', '')
        category = data.get('category', '')
        
        if not query:
            return jsonify({'error': 'Query is required'}), 400
        
        if text_engine is None:
            return jsonify({'error': 'Search engine not initialized'}), 500
        
        results = text_engine.search(query, top_k=10)
        
        # Filter by category if specified
        if category:
            results = [r for r in results if r.get('category', '').lower() == category.lower()]
        
        return jsonify(results)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/search/image', methods=['POST'])
def search_image():
    temp_path = None
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image uploaded'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No image selected'}), 400
        
        # Save uploaded image temporarily with unique name
        import uuid
        upload_dir = Path('uploads')
        upload_dir.mkdir(exist_ok=True)
        unique_filename = f"{uuid.uuid4()}_{file.filename}"
        temp_path = upload_dir / unique_filename
        file.save(temp_path)
        
        if image_engine is None:
            return jsonify({'error': 'Search engine not initialized'}), 500
        
        results = image_engine.search(str(temp_path), top_k=10)
        
        # Clean up
        try:
            if temp_path and temp_path.exists():
                temp_path.unlink()
        except Exception as cleanup_error:
            print(f"Warning: Could not delete temp file: {cleanup_error}")
        
        return jsonify(results)
    
    except Exception as e:
        # Try to clean up on error
        try:
            if temp_path and temp_path.exists():
                temp_path.unlink()
        except:
            pass
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    init_engines()
    app.run(debug=True, host='0.0.0.0', port=5000)
