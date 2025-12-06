from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import cv2
import numpy as np
import pandas as pd
from werkzeug.utils import secure_filename
from datetime import datetime
import json

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load flower dataset
try:
    flower_df = pd.read_csv('flowers_species_dataset.csv')
    print(f"Loaded dataset with {len(flower_df)} flowers")
except Exception as e:
    print(f"Error loading dataset: {e}")
    # Create a minimal dataset if file not found
    flower_df = pd.DataFrame({
        'Name': ['Rose', 'Lily', 'Tulip', 'Sunflower', 'Orchid', 'Daisy', 'Marigold', 'Lavender'],
        'Description': [
            'A woody perennial flowering plant with fragrant blooms',
            'A bulbous plant having trumpet-shaped flowers',
            'A spring-blooming perennial with colorful cup-shaped flowers',
            'A large annual forb of the genus Helianthus',
            'A diverse and widespread family of flowering plants',
            'A small European flowering plant with white petals',
            'A genus of herbaceous flowering plants',
            'A flowering plant genus in the mint family'
        ]
    })

# Enhanced flower database with more information
flower_database = {
    'Rose': {
        'description': 'Roses are perennial flowering plants known for their beautiful, fragrant blooms and thorny stems. They come in various colors including red, pink, white, and yellow.',
        'uses': [
            'Ornamental gardening and landscaping',
            'Perfume and essential oil production',
            'Medicinal purposes (rose water for skin)',
            'Culinary uses (rose petals in desserts)',
            'Symbolic purposes (love, friendship)'
        ],
        'common_diseases': [
            'Black Spot Fungus - causes black spots on leaves',
            'Powdery Mildew - white powdery coating on leaves',
            'Rose Rust - orange pustules on undersides of leaves',
            'Botrytis Blight - gray mold on buds and flowers'
        ],
        'disease_treatments': [
            'Apply fungicide spray every 7-10 days',
            'Improve air circulation around plants',
            'Remove and destroy infected leaves',
            'Water at base to avoid wetting foliage'
        ]
    },
    'Lily': {
        'description': 'Lilies are herbaceous flowering plants growing from bulbs, known for their large, prominent flowers and pleasant fragrance.',
        'uses': [
            'Ornamental gardening and cut flowers',
            'Symbolic in weddings and ceremonies',
            'Some species have medicinal properties',
            'Landscaping and border plants'
        ],
        'common_diseases': [
            'Botrytis Blight - causes spots on leaves and flowers',
            'Basal Rot - affects bulbs causing rot',
            'Virus Diseases - causes mosaic patterns on leaves'
        ],
        'disease_treatments': [
            'Remove infected plant parts immediately',
            'Use well-draining soil to prevent bulb rot',
            'Apply appropriate fungicides',
            'Control aphids to prevent virus spread'
        ]
    },
    'Tulip': {
        'description': 'Tulips are spring-blooming perennial plants with bright, cup-shaped flowers. They are widely cultivated for their beautiful, symmetrical blooms.',
        'uses': [
            'Ornamental gardening and landscaping',
            'Cut flower industry',
            'Horticultural displays and gardens',
            'Symbol of perfect love'
        ],
        'common_diseases': [
            'Tulip Fire - causes distorted growth and spots',
            'Bulb Rot - fungal infection affecting bulbs',
            'Tulip Breaking Virus - causes color breaking in petals'
        ],
        'disease_treatments': [
            'Remove and destroy infected plants',
            'Rotate planting locations annually',
            'Use disease-free bulbs',
            'Avoid overwatering'
        ]
    },
    'Sunflower': {
        'description': 'Sunflowers are tall annual plants known for their large, bright yellow flowers that follow the sun. They produce edible seeds and oil.',
        'uses': [
            'Edible seeds and cooking oil production',
            'Ornamental gardening',
            'Bird feed and wildlife attraction',
            'Phytoremediation (soil cleaning)'
        ],
        'common_diseases': [
            'Downy Mildew - yellow spots on upper leaf surfaces',
            'Sclerotinia Stem Rot - causes wilting and stem rot',
            'Rust - orange-brown pustules on leaves'
        ],
        'disease_treatments': [
            'Practice crop rotation',
            'Use resistant varieties',
            'Apply fungicides when necessary',
            'Ensure proper spacing for air circulation'
        ]
    },
    'Orchid': {
        'description': 'Orchids are a diverse and widespread family of flowering plants with often colorful and fragrant blooms. They are known for their complex flowers.',
        'uses': [
            'Ornamental and decorative purposes',
            'Perfume industry',
            'Vanilla production (Vanilla orchid)',
            'Medicinal uses in traditional medicine'
        ],
        'common_diseases': [
            'Bacterial Brown Spot - water-soaked lesions on leaves',
            'Fungal Crown Rot - rot at the base of plant',
            'Virus Infections - causes color breaking and deformities'
        ],
        'disease_treatments': [
            'Improve air circulation',
            'Avoid overhead watering',
            'Use sterile cutting tools',
            'Apply appropriate bactericides/fungicides'
        ]
    },
    'Daisy': {
        'description': 'Daisies are simple yet charming flowers with white petals and yellow centers. They are known for their resilience and cheerful appearance.',
        'uses': [
            'Ornamental gardening and ground cover',
            'Cut flowers for arrangements',
            'Medicinal properties in traditional medicine',
            'Lawn alternatives in some varieties'
        ],
        'common_diseases': [
            'Powdery Mildew - white fungal growth on leaves',
            'Leaf Spot - circular brown spots on foliage',
            'Root Rot - from overwatering or poor drainage'
        ],
        'disease_treatments': [
            'Water at base to keep foliage dry',
            'Improve soil drainage',
            'Apply fungicide if necessary',
            'Remove affected leaves promptly'
        ]
    },
    'Marigold': {
        'description': 'Marigolds are bright, cheerful annual flowers known for their vibrant orange, yellow, and red blooms. They are easy to grow and maintain.',
        'uses': [
            'Companion planting to deter pests',
            'Ornamental gardening and borders',
            'Medicinal properties in traditional medicine',
            'Natural dye production'
        ],
        'common_diseases': [
            'Botrytis Blight - gray mold on flowers and leaves',
            'Alternaria Leaf Spot - dark spots with concentric rings',
            'Powdery Mildew - white powdery coating'
        ],
        'disease_treatments': [
            'Space plants properly for air circulation',
            'Avoid overhead watering',
            'Remove infected plant material',
            'Use appropriate fungicides'
        ]
    },
    'Lavender': {
        'description': 'Lavender is a fragrant herb with purple flowers, known for its calming scent and medicinal properties. It is drought-tolerant and loves sunny locations.',
        'uses': [
            'Aromatherapy and essential oils',
            'Culinary uses in desserts and drinks',
            'Medicinal purposes (calming, antiseptic)',
            'Ornamental gardening and borders'
        ],
        'common_diseases': [
            'Root Rot - from overwatering or poor drainage',
            'Septoria Leaf Spot - circular spots on leaves',
            'Alfalfa Mosaic Virus - causes yellow mottling'
        ],
        'disease_treatments': [
            'Ensure excellent drainage',
            'Avoid overwatering',
            'Prune to improve air circulation',
            'Remove and destroy infected plants'
        ]
    }
}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_color_features(image_path):
    """Extract color-based features from flower image"""
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError("Could not read image")
    
    # Resize for consistent feature extraction
    img = cv2.resize(img, (224, 224))
    
    # Convert to different color spaces
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Calculate color histograms
    hist_bgr = cv2.calcHist([img], [0, 1, 2], None, [8, 8, 8], [0, 256, 0, 256, 0, 256])
    hist_hsv = cv2.calcHist([hsv], [0, 1, 2], None, [8, 8, 8], [0, 180, 0, 256, 0, 256])
    
    # Normalize histograms
    hist_bgr = cv2.normalize(hist_bgr, hist_bgr).flatten()
    hist_hsv = cv2.normalize(hist_hsv, hist_hsv).flatten()
    
    # Calculate mean and std of color channels
    mean_bgr = np.mean(img, axis=(0, 1))
    std_bgr = np.std(img, axis=(0, 1))
    mean_hsv = np.mean(hsv, axis=(0, 1))
    std_hsv = np.std(hsv, axis=(0, 1))
    
    # Combine all features
    features = np.concatenate([
        hist_bgr,
        hist_hsv,
        mean_bgr,
        std_bgr,
        mean_hsv,
        std_hsv
    ])
    
    return features

def extract_health_features(image_path):
    """Extract health-related features from flower image"""
    img = cv2.imread(image_path)
    if img is None:
        raise ValueError("Could not read image")
    
    img = cv2.resize(img, (224, 224))
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Health indicators
    # 1. Brown spots detection (indicating disease/dryness)
    brown_lower = np.array([10, 50, 20])
    brown_upper = np.array([20, 255, 200])
    brown_mask = cv2.inRange(hsv, brown_lower, brown_upper)
    brown_percentage = np.sum(brown_mask > 0) / (img.shape[0] * img.shape[1])
    
    # 2. Yellowing detection (nutrient deficiency)
    yellow_lower = np.array([20, 50, 50])
    yellow_upper = np.array([30, 255, 255])
    yellow_mask = cv2.inRange(hsv, yellow_lower, yellow_upper)
    yellow_percentage = np.sum(yellow_mask > 0) / (img.shape[0] * img.shape[1])
    
    # 3. Edge clarity (leaf health)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    edge_density = np.sum(edges > 0) / (img.shape[0] * img.shape[1])
    
    # 4. Overall color vibrancy
    saturation = np.mean(hsv[:, :, 1])
    value = np.mean(hsv[:, :, 2])
    
    # 5. Color uniformity
    color_std = np.std(img, axis=(0, 1))
    color_uniformity = 1 / (1 + np.mean(color_std))
    
    health_features = np.array([
        brown_percentage,
        yellow_percentage,
        edge_density,
        saturation,
        value,
        color_uniformity
    ])
    
    return health_features

def classify_flower_simple(image_path):
    """Simple flower classification based on color features"""
    try:
        features = extract_color_features(image_path)
        
        # Simple classification based on color characteristics
        # In a real implementation, this would use a trained model
        mean_color = np.mean(cv2.imread(image_path), axis=(0, 1))
        
        # Simple rules based on average color (for demonstration)
        if mean_color[2] > 150:  # High red - likely rose, tulip
            flowers = ['Rose', 'Tulip', 'Peony']
        elif mean_color[1] > 150:  # High green - likely lily, orchid
            flowers = ['Lily', 'Orchid', 'Daffodil']
        elif mean_color[0] > 150:  # High blue - likely lavender, iris
            flowers = ['Lavender', 'Iris', 'Violet']
        else:
            flowers = ['Daisy', 'Marigold', 'Sunflower']
        
        # Select a flower and get description
        flower_name = np.random.choice(flowers)
        
        # Get detailed information from database
        if flower_name in flower_database:
            flower_info = flower_database[flower_name]
            description = flower_info['description']
        else:
            flower_data = flower_df[flower_df['Name'] == flower_name]
            if len(flower_data) > 0:
                description = flower_data.iloc[0]['Description']
            else:
                description = f"A beautiful {flower_name} flower"
        
        confidence = np.random.uniform(0.75, 0.95)
        
        return flower_name, description, confidence
        
    except Exception as e:
        print(f"Classification error: {e}")
        # Fallback to random selection
        random_flower = flower_df.sample(n=1).iloc[0]
        return random_flower['Name'], random_flower['Description'], 0.5

def detect_specific_diseases(health_features, flower_species):
    """Detect specific diseases based on health features and flower species"""
    brown_percentage, yellow_percentage, edge_density, saturation, value, color_uniformity = health_features
    
    detected_diseases = []
    disease_treatments = []
    
    # Disease detection logic
    if brown_percentage > 0.15:
        if flower_species == 'Rose':
            detected_diseases.append("Black Spot Fungus")
            disease_treatments.append("Apply rose fungicide and remove affected leaves")
        elif flower_species == 'Lily':
            detected_diseases.append("Botrytis Blight")
            disease_treatments.append("Improve air circulation and apply fungicide")
        else:
            detected_diseases.append("Fungal Leaf Spot")
            disease_treatments.append("Apply broad-spectrum fungicide")
    
    if yellow_percentage > 0.2:
        detected_diseases.append("Nutrient Deficiency")
        disease_treatments.append("Apply balanced fertilizer and check soil pH")
    
    if edge_density < 0.005:
        detected_diseases.append("Physical Damage or Viral Infection")
        disease_treatments.append("Inspect for pests and consider antiviral treatment")
    
    if saturation < 40:
        detected_diseases.append("Chlorosis (Lack of Chlorophyll)")
        disease_treatments.append("Apply iron supplement and check watering practices")
    
    return detected_diseases, disease_treatments

def assess_flower_health(image_path, flower_species):
    """Assess flower health based on extracted features"""
    try:
        health_features = extract_health_features(image_path)
        
        brown_percentage, yellow_percentage, edge_density, saturation, value, color_uniformity = health_features
        
        # Health assessment logic
        health_score = 100
        
        # Deduct points for issues
        if brown_percentage > 0.1:
            health_score -= brown_percentage * 50
        if yellow_percentage > 0.1:
            health_score -= yellow_percentage * 40
        if edge_density < 0.01:
            health_score -= 20
        if saturation < 50:
            health_score -= 15
        if color_uniformity < 0.3:
            health_score -= 10
        
        # Detect specific diseases
        detected_diseases, disease_treatments = detect_specific_diseases(health_features, flower_species)
        
        # Determine health status
        if health_score >= 80 and not detected_diseases:
            status = "Healthy"
            details = "Flower appears vibrant and healthy with good color distribution. No diseases detected."
        elif health_score >= 60:
            status = "Moderately Healthy"
            details = "Minor issues detected. Flower shows some signs of stress but is generally healthy."
        else:
            status = "Unhealthy"
            details = "Significant health issues detected. Requires immediate attention."
        
        # Add disease information if any detected
        if detected_diseases:
            details += f" Detected issues: {', '.join(detected_diseases)}"
        
        confidence = max(0.7, min(0.95, health_score / 100))
        
        return status, details, confidence, health_score, detected_diseases, disease_treatments
        
    except Exception as e:
        print(f"Health assessment error: {e}")
        return "Unknown", "Unable to assess health due to image quality issues.", 0.5, 50, [], []

def get_flower_uses(flower_species):
    """Get uses for the identified flower species"""
    if flower_species in flower_database:
        return flower_database[flower_species]['uses']
    else:
        return [
            "Ornamental gardening and landscaping",
            "Cut flowers for arrangements",
            "General decorative purposes"
        ]

def get_common_diseases(flower_species):
    """Get common diseases for the identified flower species"""
    if flower_species in flower_database:
        return flower_database[flower_species]['common_diseases']
    else:
        return [
            "General fungal infections",
            "Nutrient deficiencies",
            "Pest-related damage"
        ]

def get_disease_prevention(flower_species):
    """Get disease prevention tips for the identified flower species"""
    if flower_species in flower_database:
        return flower_database[flower_species]['disease_treatments']
    else:
        return [
            "Maintain proper watering schedule",
            "Ensure good air circulation",
            "Use well-draining soil",
            "Monitor for pests regularly"
        ]

def get_care_suggestions(flower_species, health_status, health_details, health_score, detected_diseases):
    """Generate personalized care suggestions"""
    suggestions = []
    
    # General care tips
    suggestions.append("💧 Water when top inch of soil is dry. Avoid overwatering.")
    suggestions.append("☀️ Provide adequate sunlight (4-6 hours daily for most flowers).")
    suggestions.append("🌱 Use well-draining soil to prevent root rot.")
    
    # Species-specific care
    species_care = {
        'Rose': ["✂️ Prune regularly to encourage new growth", "🌿 Apply rose fertilizer during growing season"],
        'Orchid': ["💦 Water once a week or when potting mix is dry", "💨 Provide high humidity and indirect light"],
        'Sunflower': ["🔆 Needs full sun (6-8 hours daily)", "💧 Water deeply but infrequently"],
        'Lily': ["💧 Keep soil consistently moist", "☀️ Provide partial to full sunlight"],
        'Tulip': ["🌱 Plant bulbs in well-draining soil", "💧 Water moderately during growth period"],
        'Lavender': ["🏜️ Prefers dry, well-drained soil", "✂️ Prune after flowering to maintain shape"],
        'Daisy': ["💧 Water regularly but avoid soggy soil", "🌸 Deadhead spent flowers to encourage blooming"],
        'Marigold': ["🌵 Drought tolerant once established", "🌿 Pinch back young plants to encourage bushiness"]
    }
    
    if flower_species in species_care:
        suggestions.extend(species_care[flower_species])
    
    # Disease-specific suggestions
    if detected_diseases:
        suggestions.append("🦠 Treat detected diseases with appropriate fungicides or treatments")
        suggestions.append("🔍 Monitor plant closely for disease progression")
    
    # Health-specific suggestions
    if health_status != "Healthy":
        if "browning" in health_details.lower():
            suggestions.append("💧 Reduce watering frequency and improve drainage")
            suggestions.append("🍄 Apply fungicide if fungal infection is suspected")
        
        if "yellowing" in health_details.lower():
            suggestions.append("🌿 Apply balanced fertilizer to address nutrient deficiency")
            suggestions.append("📊 Check soil pH and adjust if necessary")
        
        if health_score < 60:
            suggestions.append("🔄 Consider repotting with fresh soil")
            suggestions.append("🚫 Isolate from other plants to prevent disease spread")
    
    # Seasonal advice
    current_month = datetime.now().month
    if current_month in [12, 1, 2]:
        suggestions.append("❄️ Reduce watering during winter months")
    elif current_month in [6, 7, 8]:
        suggestions.append("🔥 Increase watering frequency during hot summer months")
    
    return suggestions

@app.route('/')
def index():
    """Serve the main HTML page"""
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Florasense - Flower Detection</title>
        <style>
            body { 
                font-family: Arial, sans-serif; 
                margin: 0;
                padding: 20px;
                background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
                min-height: 100vh;
            }
            .container { 
                max-width: 1200px; 
                margin: 0 auto; 
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            header {
                text-align: center;
                padding: 20px 0;
                background: linear-gradient(90deg, #4CAF50, #2E7D32);
                color: white;
                border-radius: 10px;
                margin-bottom: 30px;
            }
            .upload-area { 
                border: 2px dashed #4CAF50; 
                padding: 40px; 
                text-align: center; 
                margin: 20px 0; 
                border-radius: 10px;
                cursor: pointer;
            }
            .result { 
                background: #f9f9f9; 
                padding: 20px; 
                margin: 20px 0; 
                border-radius: 5px; 
                border-left: 4px solid #4CAF50;
            }
            .btn {
                background: #4CAF50;
                color: white;
                border: none;
                padding: 12px 25px;
                border-radius: 5px;
                cursor: pointer;
                font-size: 1rem;
            }
            .health-indicator {
                display: inline-block;
                padding: 5px 15px;
                border-radius: 20px;
                color: white;
                font-weight: bold;
            }
            .healthy { background: #4CAF50; }
            .moderate { background: #FF9800; }
            .unhealthy { background: #F44336; }
        </style>
    </head>
    <body>
        <div class="container">
            <header>
                <h1>🌺 Florasense - Flower Detection & Health Analysis</h1>
                <p>Upload a flower image to identify the species and check its health</p>
            </header>
            
            <div class="upload-area" id="upload-area">
                <p>📷 Drag & drop your flower image here or click to browse</p>
                <button class="btn" onclick="document.getElementById('imageInput').click()">Browse Files</button>
                <input type="file" id="imageInput" style="display: none;" accept="image/*">
            </div>
            
            <div id="image-preview-container" style="display: none;">
                <img id="image-preview" style="max-width: 300px; max-height: 300px; margin: 20px 0;">
                <br>
                <button class="btn" onclick="analyzeFlower()">Analyze Flower</button>
            </div>
            
            <div id="loading" style="display: none; text-align: center;">
                <div style="border: 4px solid #f3f3f3; border-top: 4px solid #4CAF50; border-radius: 50%; width: 40px; height: 40px; animation: spin 1s linear infinite; margin: 0 auto;"></div>
                <p>Analyzing your flower...</p>
            </div>
            
            <div id="results"></div>
        </div>
        
        <script>
            let currentImageFile = null;
            
            // Setup drag and drop
            const uploadArea = document.getElementById('upload-area');
            const imageInput = document.getElementById('imageInput');
            
            uploadArea.addEventListener('dragover', (e) => {
                e.preventDefault();
                uploadArea.style.backgroundColor = '#E8F5E9';
            });
            
            uploadArea.addEventListener('dragleave', () => {
                uploadArea.style.backgroundColor = '';
            });
            
            uploadArea.addEventListener('drop', (e) => {
                e.preventDefault();
                uploadArea.style.backgroundColor = '';
                if (e.dataTransfer.files.length > 0) {
                    handleFileSelect(e.dataTransfer.files[0]);
                }
            });
            
            imageInput.addEventListener('change', (e) => {
                if (e.target.files.length > 0) {
                    handleFileSelect(e.target.files[0]);
                }
            });
            
            function handleFileSelect(file) {
                if (!file.type.match('image.*')) {
                    alert('Please select an image file');
                    return;
                }
                
                currentImageFile = file;
                const reader = new FileReader();
                
                reader.onload = function(e) {
                    document.getElementById('image-preview').src = e.target.result;
                    document.getElementById('image-preview-container').style.display = 'block';
                    document.getElementById('results').innerHTML = '';
                };
                
                reader.readAsDataURL(file);
            }
            
            function analyzeFlower() {
                if (!currentImageFile) {
                    alert('Please select an image first');
                    return;
                }
                
                document.getElementById('loading').style.display = 'block';
                
                const formData = new FormData();
                formData.append('image', currentImageFile);
                
                fetch('/analyze', {
                    method: 'POST',
                    body: formData
                })
                .then(response => response.json())
                .then(data => {
                    document.getElementById('loading').style.display = 'none';
                    
                    if (data.success) {
                        displayResults(data);
                    } else {
                        alert('Error: ' + data.error);
                    }
                })
                .catch(error => {
                    document.getElementById('loading').style.display = 'none';
                    console.error('Error:', error);
                    alert('Error analyzing image');
                });
            }
            
            function displayResults(data) {
                const healthClass = data.health.status === 'Healthy' ? 'healthy' : 
                                  data.health.status === 'Moderately Healthy' ? 'moderate' : 'unhealthy';
                
                let diseasesHTML = '';
                if (data.diseases.detected.length > 0) {
                    diseasesHTML = `
                        <h3>🦠 Detected Diseases:</h3>
                        <ul>
                            ${data.diseases.detected.map(disease => `<li>${disease}</li>`).join('')}
                        </ul>
                        <h3>💊 Recommended Treatments:</h3>
                        <ul>
                            ${data.diseases.treatments.map(treatment => `<li>${treatment}</li>`).join('')}
                        </ul>
                    `;
                } else {
                    diseasesHTML = `<div style="background: #E8F5E9; padding: 15px; border-radius: 5px; text-align: center;">
                        <h3>✅ No Diseases Detected</h3>
                        <p>Your flower appears to be healthy and disease-free!</p>
                    </div>`;
                }
                
                const resultsHTML = `
                    <div class="result">
                        <h2>🌸 Flower Identification</h2>
                        <p><strong>Species:</strong> ${data.species}</p>
                        <p><strong>Description:</strong> ${data.description}</p>
                        <p><strong>Confidence:</strong> ${(data.confidence * 100).toFixed(1)}%</p>
                    </div>
                    
                    <div class="result">
                        <h2>💊 Health Analysis</h2>
                        <p><strong>Status:</strong> <span class="health-indicator ${healthClass}">${data.health.status}</span></p>
                        <p><strong>Health Score:</strong> ${data.health.score}/100</p>
                        <p><strong>Details:</strong> ${data.health.details}</p>
                    </div>
                    
                    <div class="result">
                        <h2>🦠 Disease Analysis</h2>
                        ${diseasesHTML}
                        <h3>📋 Common Diseases for ${data.species}:</h3>
                        <ul>
                            ${data.diseases.common.map(disease => `<li>${disease}</li>`).join('')}
                        </ul>
                    </div>
                    
                    <div class="result">
                        <h2>🌿 Uses & Benefits</h2>
                        <ul>
                            ${data.uses.map(use => `<li>${use}</li>`).join('')}
                        </ul>
                    </div>
                    
                    <div class="result">
                        <h2>💡 Care Suggestions</h2>
                        <ul>
                            ${data.care_suggestions.map(suggestion => `<li>${suggestion}</li>`).join('')}
                        </ul>
                    </div>
                `;
                
                document.getElementById('results').innerHTML = resultsHTML;
            }
            
            // CSS for spinner animation
            const style = document.createElement('style');
            style.textContent = `
                @keyframes spin {
                    0% { transform: rotate(0deg); }
                    100% { transform: rotate(360deg); }
                }
            `;
            document.head.appendChild(style);
        </script>
    </body>
    </html>
    """

@app.route('/analyze', methods=['POST'])
def analyze_flower():
    try:
        print("Received analysis request...")
        
        if 'image' not in request.files:
            return jsonify({'success': False, 'error': 'No image file provided'})
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No selected file'})
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            print(f"File saved: {filepath}")
            
            # Classify flower species
            print("Classifying flower species...")
            flower_species, description, species_confidence = classify_flower_simple(filepath)
            
            # Assess health and detect diseases
            print("Assessing flower health...")
            health_status, health_details, health_confidence, health_score, detected_diseases, disease_treatments = assess_flower_health(filepath, flower_species)
            
            # Get additional information
            print("Detecting diseases...")
            flower_uses = get_flower_uses(flower_species)
            common_diseases = get_common_diseases(flower_species)
            disease_prevention = get_disease_prevention(flower_species)
            
            # Get care suggestions
            care_suggestions = get_care_suggestions(flower_species, health_status, health_details, health_score, detected_diseases)
            
            # Prepare response
            response_data = {
                'success': True,
                'species': flower_species,
                'description': description,
                'confidence': species_confidence,
                'health': {
                    'status': health_status,
                    'details': health_details,
                    'confidence': health_confidence,
                    'score': health_score
                },
                'diseases': {
                    'detected': detected_diseases,
                    'treatments': disease_treatments,
                    'common': common_diseases,
                    'prevention': disease_prevention
                },
                'uses': flower_uses,
                'care_suggestions': care_suggestions
            }
            
            print(f"Analysis complete: {flower_species} - {health_status}")
            
            # Clean up
            try:
                os.remove(filepath)
            except:
                pass
            
            return jsonify(response_data)
        else:
            return jsonify({'success': False, 'error': 'Invalid file type. Please upload PNG, JPG, or JPEG.'})
    
    except Exception as e:
        print(f"Error during analysis: {str(e)}")
        return jsonify({'success': False, 'error': f'Analysis error: {str(e)}'})

if __name__ == '__main__':
    print("Starting Florasense Server...")
    print("Enhanced Flower Detection & Health Analysis System")
    print("Now with disease detection, cures, and flower uses!")
    print("Access the application at: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)