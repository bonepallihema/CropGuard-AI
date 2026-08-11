import os
import json
from pathlib import Path
from PIL import Image

import torch
import torch.nn as nn
import torchvision.models as models
from torchvision.models import MobileNet_V3_Small_Weights

import config
from utils.preprocessing import get_val_transforms, clean_disease_name

_MODEL_CACHE = None
_CLASS_MAPPING_CACHE = None
_DEVICE_CACHE = None

def load_model():
    """
    Loads the trained PyTorch MobileNetV3 Small model and class mappings.
    Returns: (model, idx_to_class, device)
    Raises FileNotFoundError if model checkpoint does not exist.
    """
    global _MODEL_CACHE, _CLASS_MAPPING_CACHE, _DEVICE_CACHE

    if _MODEL_CACHE is not None and _CLASS_MAPPING_CACHE is not None:
        return _MODEL_CACHE, _CLASS_MAPPING_CACHE, _DEVICE_CACHE

    if not config.MODEL_PATH.exists() or not config.CLASS_MAPPING_PATH.exists():
        raise FileNotFoundError(
            f"Model file not found at {config.MODEL_PATH}. "
            "Please run `python train.py --epochs 3` first."
        )

    # Read class mapping
    with open(config.CLASS_MAPPING_PATH, "r") as f:
        mapping_data = json.load(f)

    raw_idx_to_class = mapping_data.get("idx_to_class", {})
    idx_to_class = {int(k): v for k, v in raw_idx_to_class.items()}
    num_classes = mapping_data.get("num_classes", len(idx_to_class))

    # Initialize MobileNetV3 Small architecture
    try:
        model = models.mobilenet_v3_small(weights=None)
    except Exception:
        model = models.mobilenet_v3_small(pretrained=False)

    in_features = model.classifier[3].in_features
    model.classifier[3] = nn.Linear(in_features, num_classes)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    state_dict = torch.load(config.MODEL_PATH, map_location=device)
    model.load_state_dict(state_dict)
    model.to(device)
    model.eval()

    _MODEL_CACHE = model
    _CLASS_MAPPING_CACHE = idx_to_class
    _DEVICE_CACHE = device

    return model, idx_to_class, device


def predict_image(image_input, top_k=3):
    """
    Runs leaf image inference and returns prediction result dict.
    image_input: PIL.Image or path-like string
    """
    model, idx_to_class, device = load_model()

    if isinstance(image_input, (str, Path)):
        image = Image.open(image_input).convert("RGB")
    elif isinstance(image_input, Image.Image):
        image = image_input.convert("RGB")
    else:
        # File-like object (e.g. Streamlit UploadedFile)
        image = Image.open(image_input).convert("RGB")

    transform = get_val_transforms()
    input_tensor = transform(image).unsqueeze(0).to(device)

    with torch.no_grad():
        outputs = model(input_tensor)
        probabilities = torch.softmax(outputs, dim=1)[0]

    # Get top_k probabilities and indices
    top_probs, top_indices = torch.topk(probabilities, k=min(top_k, len(idx_to_class)))

    top_predictions = []
    for prob, idx in zip(top_probs.tolist(), top_indices.tolist()):
        raw_class_name = idx_to_class.get(idx, f"Class_{idx}")
        cleaned_info = clean_disease_name(raw_class_name)
        confidence_pct = round(prob * 100, 1)

        top_predictions.append({
            "class_raw": raw_class_name,
            "crop": cleaned_info["crop"],
            "disease": cleaned_info["disease"],
            "is_healthy": cleaned_info["is_healthy"],
            "confidence": confidence_pct,
            "formatted": cleaned_info["formatted"]
        })

    primary_prediction = top_predictions[0]
    confidence_val = primary_prediction["confidence"]
    is_low_confidence = confidence_val < 60.0

    return {
        "crop": primary_prediction["crop"],
        "disease": primary_prediction["disease"],
        "is_healthy": primary_prediction["is_healthy"],
        "confidence": confidence_val,
        "is_low_confidence": is_low_confidence,
        "raw_class": primary_prediction["class_raw"],
        "formatted": primary_prediction["formatted"],
        "top_predictions": top_predictions
    }


if __name__ == "__main__":
    print("Testing predict.py script...")
    try:
        model, mapping, dev = load_model()
        print(f"Model loaded successfully. Classes: {len(mapping)}, Device: {dev}")
    except Exception as e:
        print(f"Prediction load test notice: {e}")
