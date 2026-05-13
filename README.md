# Chicken Disease Classification MLOps

End-to-end MLOps project for Chicken Disease Classification using TensorFlow, VGG16 Transfer Learning, Flask, and DVC.

---

# Project Overview

This project classifies chicken fecal images into:

- Healthy
- Coccidiosis

The project was built step-by-step manually for deep understanding of:

- TensorFlow workflows
- Transfer Learning
- VGG16 architecture
- Image preprocessing
- Data generators
- Modular ML pipelines
- Config-driven architecture
- DVC pipelines
- Flask deployment
- MLOps concepts

---

# Tech Stack

- Python
- TensorFlow / Keras
- VGG16
- Flask
- DVC
- Git
- HTML/CSS
- PowerShell
- VS Code

---

# Features

- Data ingestion pipeline
- Transfer learning with VGG16
- Config-driven architecture
- Modular training pipeline
- Evaluation pipeline
- Prediction pipeline
- Flask web app
- Interactive frontend
- DVC reproducible workflows
- Git version control

---

# Project Structure

```text
Chicken-Disease-Classification-MLOps/
│
├── config/
├── research/
├── src/cnnClassifier/
│   ├── components/
│   ├── config/
│   ├── constants/
│   ├── entity/
│   ├── pipeline/
│   └── utils/
│
├── static/
├── templates/
├── artifacts/
├── app.py
├── main.py
├── dvc.yaml
├── params.yaml
├── requirements.txt
└── setup.py
```

---

# ML Workflow

```text
Data Ingestion
→ Prepare Base Model
→ Training
→ Evaluation
→ Prediction
→ Flask Deployment
```

---

# Transfer Learning

The project uses:

- VGG16 pretrained on ImageNet
- Frozen convolutional layers
- Custom dense classification head
- Image augmentation
- TensorFlow ImageDataGenerator

---

# DVC Pipeline

DVC stages:

- Data Ingestion
- Prepare Base Model
- Training
- Evaluation

Run complete pipeline:

```bash
dvc repro
```

Visualize pipeline:

```bash
dvc dag
```

---

# Model Performance

Final Validation Accuracy:

```text
~88%
```

---

# Flask Application

The Flask app allows users to:

- Upload chicken fecal images
- Run TensorFlow predictions
- View disease classification results

Run locally:

```bash
python app.py
```

Open:

```text
http://127.0.0.1:8080
```

---

# Installation

Clone repository:

```bash
git clone https://github.com/Mashrur-Shakhawat-Sayan/Chicken-Disease-Classification-MLOps.git
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate environment:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run training pipeline:

```bash
python main.py
```

---

# Future Improvements

- Better frontend UI
- Docker containerization
- Cloud deployment
- GPU acceleration with WSL2
- MLflow integration
- Better model accuracy
- Multi-disease classification

---

# Author

Mashrur Shakhawat Sayan