# 🌱 CropGuard AI — AI Crop Doctor & Climate Advisory

**CropGuard AI** is a complete, runnable deep-learning agricultural assistant built with **PyTorch** and **Streamlit**. It converts real-world leaf photos and live location-based weather data into an actionable, farmer-friendly crop health action plan.

---

## 🏗 System Architecture

```text
Leaf Image
    ↓
MobileNetV3 Small (PyTorch Transfer Learning)
    ↓
Disease Prediction & AI Confidence
    ↓
Open-Meteo Weather API (Geocoding & Forecast)
    ↓
Rule-Based Agronomic Advisory Engine
    ↓
Farmer Action Plan & Safe Spraying Window
```

---

## ⚡ Quick Start

### 1. Installation

Install required dependencies:

```bash
pip install -r requirements.txt
```

### 2. Dataset Location

Place your leaf images in one of the following locations:
- `data/dataset/<class_folder_name>/`
- `New Plant Diseases Dataset(Augmented)/<class_folder_name>/`

The dataset is automatically discovered by `train.py`.

### 3. Model Training

Train the PyTorch MobileNetV3 Small classifier (default: 3 epochs):

```bash
python train.py --epochs 3
```

*(You can customize epochs with `python train.py --epochs 5`)*

### 4. Launch Streamlit Application

Run the interactive dashboard locally:

```bash
streamlit run app.py
```

### 5. Deploying CropGuard AI

You can deploy this app using Docker or any container hosting platform that supports Streamlit.

#### Docker deployment

1. Build the image:

```bash
docker build -t cropguard-ai .
```

2. Run the container:

```bash
docker run -p 8501:8501 cropguard-ai
```

3. Open the app at `http://localhost:8501`.

#### Streamlit Community Cloud or container platform

- Push the repository to GitHub.
- Use `streamlit run app.py` as the startup command.
- Ensure the `models/` directory remains in the deployed repository with `crop_disease_model.pth` and `class_mapping.json`.

> Note: This app requires internet access for live weather data via the Open-Meteo API, or enable Demo Weather Mode if offline.

---

## 🛠 Key Features

1. **AI Leaf Pathology**: Identifies crop diseases across 38 classes with top predictions and confidence scores.
2. **Disease Name Cleaning**: Formats raw dataset labels into farmer-friendly titles (e.g. `Tomato___Early_blight` $\rightarrow$ `Tomato — Early Blight`).
3. **Keyless Weather Integration**: Retrieves temperature, humidity, rain probability, and wind speeds for any city via Open-Meteo API.
4. **Climate-Aware Advisory**: Generates immediate action items, prevention measures, weather risk warnings, and safe treatment spraying windows.
5. **Demo Weather Mode**: Sidebar fallback toggle ensuring the app works offline or when network requests fail.
6. **Quick-Start Checkpoint**: Loads existing `models/crop_disease_model.pth` instantly without re-training.

---

## 🛡 Disclaimer

*This AI application provides agronomic advisory aid based on computer vision and localized weather data. For severe or rapidly spreading crop damage, consult a certified local agricultural extension officer.*
