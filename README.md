# 🌸 FloraSense

### Flower Recognition and Health Analysis using Machine Learning

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-FF6F00?logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Latest-5C3EE8?logo=opencv&logoColor=white)](https://opencv.org/)
[![Flask](https://img.shields.io/badge/Flask-Latest-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](#license)

An intelligent deep learning web application that identifies **flower species** and analyzes **plant health** from uploaded images using **Convolutional Neural Networks (CNN)**, **TensorFlow**, and **OpenCV**. FloraSense delivers instant species predictions alongside disease detection, health analysis, and plant care recommendations.

---

## Table of Contents

- [Overview](#overview)
- [How It Works](#how-it-works)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [AI Processing Pipeline](#ai-processing-pipeline)
- [Application Modules](#application-modules)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Dataset](#dataset)
  - [Environment Setup](#environment-setup)
  - [Running the App](#running-the-app)
- [Key Capabilities](#key-capabilities)
- [Roadmap](#roadmap)
- [Author](#author)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

FloraSense lets users upload a flower image and instantly receive AI-powered predictions covering flower species identification, plant health status, and possible disease symptoms — along with practical care recommendations based on the result.

---

## How It Works

| Step | Module | Description |
|:---:|---|---|
| 1 | 📷 Image Upload | User uploads a flower image through the web interface |
| 2 | 🖼 Image Preprocessing | Image is resized, normalized, and enhanced using OpenCV |
| 3 | 🧠 CNN Prediction | Deep learning model identifies the flower species |
| 4 | 🌿 Health Analysis | Plant health is evaluated using extracted image features |
| 5 | 🦠 Disease Detection | Detects possible plant diseases or unhealthy conditions |
| 6 | 💡 Recommendation Engine | Provides treatment suggestions and plant care tips |
| 7 | 📊 Prediction Result | Displays flower name, confidence score, health status, and recommendations |

---

## Features

| Category | Feature | Description |
|---|---|---|
| 🤖 AI Model | CNN-Based Classification | Identifies multiple flower species with high accuracy |
| 🌿 Plant Health | Health Analysis | Detects healthy and unhealthy plant conditions |
| 🦠 Disease Detection | Disease Prediction | Identifies common plant diseases from images |
| 📷 Image Processing | OpenCV Pipeline | Image enhancement and preprocessing pipeline |
| 📊 Prediction | Confidence Score | Displays prediction confidence percentage |
| 💡 Recommendations | Plant Care | Suggests treatments and maintenance tips |
| 💻 Web Application | Interactive UI | User-friendly interface for image uploads |
| 💾 Model Storage | Saved Models | Uses trained TensorFlow / Scikit-learn models for predictions |

---

## Tech Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Flask |
| Deep Learning | TensorFlow, Keras |
| Computer Vision | OpenCV |
| Machine Learning | Scikit-learn |
| Data Analysis | NumPy, Pandas |
| Model Storage | Joblib |
| Visualization | Matplotlib |
| IDE | Visual Studio Code |
| Version Control | Git & GitHub |

---

## AI Processing Pipeline

| Stage | Description |
|---|---|
| Image Acquisition | Upload flower image |
| Image Preprocessing | Resize, normalize, and clean image |
| Feature Extraction | Extract color and texture features |
| CNN Classification | Predict flower species |
| Health Evaluation | Analyze plant condition |
| Disease Detection | Detect disease symptoms |
| Recommendation Engine | Generate care suggestions |
| Result Display | Show prediction with confidence score |

---

## Application Modules

| Module | Purpose |
|---|---|
| Image Upload | Accept user images |
| Image Processing | Enhance image quality |
| CNN Model | Flower classification |
| Disease Detection | Identify unhealthy plants |
| Health Analyzer | Evaluate plant condition |
| Recommendation Engine | Plant care guidance |
| Prediction Dashboard | Display results |

---

## Project Structure

```text
FloraSense/
│
├── trained_models/            # Saved trained models (CNN / SVM / Random Forest)
├── uploads/                    # User-uploaded images at runtime
├── flower_dataset.xlsx         # Flower training dataset
├── app.py                      # Flask application (main entry point)
├── home.html                   # Home page template
├── login.html                  # Login page template
├── register.html               # Registration page template
├── requirements.txt             # Project dependencies
├── LICENSE
└── README.md
```

> 💡 `.venv/`, `venv/`, `__pycache__/`, and `.git/` are local environment/version-control folders and are excluded from version-controlled project contents (see `.gitignore`).

---

## Getting Started

### Prerequisites

Make sure you have the following installed before you begin:

- [Python](https://www.python.org/downloads/) 3.11+
- [pip](https://pip.pypa.io/en/stable/installation/) (bundled with Python)
- (Optional) [MongoDB](https://www.mongodb.com/try/download/community) if persistence is enabled

### Installation

```bash
git clone https://github.com/your-username/FloraSense.git
cd FloraSense
python -m venv venv
```

Activate the virtual environment:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Dataset

FloraSense is trained on a custom flower dataset rather than an external source. The training data is provided as two Excel files included in the project:

| File | Description |
|---|---|
| `flower_dataset.xlsx` | Primary dataset used for model training |
| `flowers_species_dataset.xlsx` | Reference dataset mapping flower species labels and metadata |

Corresponding flower images used during training/testing are stored in the `flower_images/` folder, and trained model artifacts (CNN / SVM / Random Forest) are saved under `trained_models/`.

> 💡 If you want to retrain the model on a different or larger dataset, replace the contents of `flower_images/` and update `flower_dataset.xlsx` / `flowers_species_dataset.xlsx` with your new data, keeping the same column structure.

### Environment Setup

| Requirement | Version / Details |
|---|---|
| Python | 3.11+ |
| TensorFlow | 2.x |
| OpenCV | Latest stable version |
| Flask | Latest version |
| MongoDB | Optional (if used) |

### Running the App

```bash
python app.py
```

Then open your browser and navigate to:

```
http://127.0.0.1:5000
```

---

## Key Capabilities

| Capability | Description |
|---|---|
| Deep Learning | CNN-based image classification |
| High Accuracy | Optimized trained model |
| Fast Prediction | Real-time inference |
| Image Validation | Accepts supported image formats |
| Health Analysis | Plant condition monitoring |
| Disease Detection | Automatic identification |
| User-Friendly Interface | Simple web application |

---

## Roadmap

Planned enhancements for future versions:

- [ ] 🌱 Expand dataset coverage to more flower species
- [ ] 🤖 Replace CNN with Vision Transformer (ViT) models
- [ ] ☁️ Cloud deployment (AWS / Azure / Render)
- [ ] 📱 Mobile application (Android & iOS)
- [ ] 🌍 Multi-language interface support
- [ ] 📊 Analytics dashboard with prediction history
- [ ] 🌿 Intelligent plant recommendation system
- [ ] 📸 Real-time camera-based flower detection

---

## Author

| Field | Details |
|---|---|
| **Name** | Raviteja |
| **Degree** | B.Tech – Computer Science & Engineering |
| **Role** | Python Developer • AI/ML Enthusiast • Software Engineer |
| **GitHub** | [@raviteja-99](https://github.com/raviteja-99) |

---

## Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m "Add your feature"`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

---

## License

This project is licensed under the terms specified in the [LICENSE](LICENSE) file included in this repository.

---

⭐ **If you found this project useful, don't forget to star this repository on GitHub!**
