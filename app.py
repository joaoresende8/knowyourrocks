from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from werkzeug.utils import secure_filename
import os
from PIL import Image
import io
import base64
from database import init_db, search_minerals, get_mineral_by_id, get_all_minerals, get_quiz_questions

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Configure upload folder
UPLOAD_FOLDER = 'static/images/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/search')
def search():
    """Search page"""
    query = request.args.get('query', '')
    mineral_type = request.args.get('type', '')
    color = request.args.get('color', '')
    hardness_min = request.args.get('hardness_min', '')
    hardness_max = request.args.get('hardness_max', '')
    
    minerals = []
    if query or mineral_type or color or hardness_min or hardness_max:
        minerals = search_minerals(
            query=query if query else None,
            mineral_type=mineral_type if mineral_type else None,
            color=color if color else None,
            hardness_min=float(hardness_min) if hardness_min else None,
            hardness_max=float(hardness_max) if hardness_max else None
        )
    
    return render_template('search.html', minerals=minerals, 
                         query=query, mineral_type=mineral_type, 
                         color=color, hardness_min=hardness_min, 
                         hardness_max=hardness_max)

@app.route('/mineral/<int:mineral_id>')
def mineral_detail(mineral_id):
    """Mineral detail page"""
    mineral = get_mineral_by_id(mineral_id)
    if mineral is None:
        flash('Mineral not found!', 'error')
        return redirect(url_for('search'))
    return render_template('mineral.html', mineral=mineral)

@app.route('/compare')
def compare():
    """Compare minerals page"""
    mineral1_id = request.args.get('mineral1', '')
    mineral2_id = request.args.get('mineral2', '')
    
    mineral1 = None
    mineral2 = None
    
    if mineral1_id:
        mineral1 = get_mineral_by_id(int(mineral1_id))
    if mineral2_id:
        mineral2 = get_mineral_by_id(int(mineral2_id))
    
    all_minerals = get_all_minerals()
    return render_template('compare.html', mineral1=mineral1, mineral2=mineral2, 
                         all_minerals=all_minerals)

@app.route('/classifier')
def classifier():
    """Mineral classifier page"""
    return render_template('classifier.html')

@app.route('/upload', methods=['POST'])
def upload_image():
    """Handle image upload for classification"""
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'})
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'})
    
    if file and allowed_file(file.filename):
        # Read the image
        img = Image.open(file.stream)
        
        # Convert to RGB if necessary
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Resize for analysis
        img = img.resize((100, 100))
        
        # Simple color analysis (this is a basic approach)
        colors = img.getcolors(maxcolors=10000)
        if colors:
            # Get dominant colors
            dominant_colors = sorted(colors, key=lambda x: x[0], reverse=True)[:3]
            
            # Simple classification based on color
            classification_result = classify_by_color(dominant_colors)
            
            return jsonify({
                'result': classification_result,
                'dominant_colors': [f'RGB{rgb}' for count, rgb in dominant_colors[:3]]
            })
    
    return jsonify({'error': 'Invalid file type'})

def classify_by_color(dominant_colors):
    """Simple classification based on dominant colors"""
    # This is a very basic classification system
    # In a real application, you'd use machine learning
    
    for count, rgb in dominant_colors:
        r, g, b = rgb
        
        # Simple color-based classification
        if r > 200 and g > 200 and b > 200:
            return {
                'name': 'Quartz',
                'confidence': 'Medium',
                'reason': 'Light/clear appearance suggests quartz'
            }
        elif r > 150 and g > 100 and b < 100:
            return {
                'name': 'Pyrite',
                'confidence': 'Medium',
                'reason': 'Yellow/brass color suggests pyrite'
            }
        elif r < 100 and g < 100 and b < 100:
            return {
                'name': 'Mica',
                'confidence': 'Medium',
                'reason': 'Dark color suggests mica'
            }
        elif r > 200 and g > 200 and b < 100:
            return {
                'name': 'Calcite',
                'confidence': 'Medium',
                'reason': 'White/light color suggests calcite'
            }
    
    return {
        'name': 'Unknown',
        'confidence': 'Low',
        'reason': 'Color pattern not recognized'
    }

@app.route('/quiz')
def quiz():
    """Quiz page"""
    questions = get_quiz_questions()
    return render_template('quiz.html', questions=questions)

@app.route('/check_quiz', methods=['POST'])
def check_quiz():
    """Check quiz answers"""
    questions = get_quiz_questions()
    score = 0
    total = len(questions)
    results = []
    
    for i, question in enumerate(questions):
        user_answer = request.form.get(f'question_{i}')
        correct = user_answer == str(question['correct'])
        if correct:
            score += 1
        results.append({
            'question': question['question'],
            'user_answer': question['options'][int(user_answer)] if user_answer else 'No answer',
            'correct_answer': question['options'][question['correct']],
            'correct': correct,
            'explanation': question['explanation']
        })
    
    percentage = (score / total) * 100
    
    return render_template('quiz_results.html', 
                         score=score, total=total, percentage=percentage, 
                         results=results)

if __name__ == '__main__':
    # Initialize database
    init_db()
    app.run(debug=True) 