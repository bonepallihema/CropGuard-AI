import re
from pathlib import Path
from typing import Dict, List, Tuple, Optional

from PIL import Image
from torchvision import transforms


def get_train_transforms():
    return transforms.Compose([
        transforms.Resize((256, 256)),
        transforms.RandomResizedCrop(224, scale=(0.8, 1.0), ratio=(3.0/4.0, 4.0/3.0)),
        transforms.RandomHorizontalFlip(p=0.5),
        transforms.RandomRotation(degrees=15),
        transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2, hue=0.1),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])


def get_val_transforms():
    return transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])


def _is_image_file(path: Path) -> bool:
    return path.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}


def find_dataset_directory() -> Tuple[Optional[Path], Dict[str, List[Path]]]:
    root = Path(__file__).resolve().parent.parent
    candidates = [
        root / "data" / "dataset",
        root / "dataset",
        root / "New Plant Diseases Dataset(Augmented)",
        root / "New Plant Diseases Dataset(Augmented)" / "New Plant Diseases Dataset(Augmented)",
        root / "New Plant Diseases Dataset(Augmented)" / "train",
    ]

    def scan_directory(base_dir: Path) -> Optional[Dict[str, List[Path]]]:
        if not base_dir.exists() or not base_dir.is_dir():
            return None

        classes = {}
        for class_dir in sorted(base_dir.iterdir()):
            if not class_dir.is_dir():
                continue
            image_files = [p for p in sorted(class_dir.rglob("*")) if _is_image_file(p)]
            if image_files:
                classes[class_dir.name] = image_files

        return classes if classes else None

    for candidate in candidates:
        classes = scan_directory(candidate)
        if classes:
            return candidate, classes

    # Try one-level nested directories automatically.
    for subdir in root.iterdir():
        if subdir.is_dir():
            classes = scan_directory(subdir)
            if classes:
                return subdir, classes

    return None, {}


def clean_disease_name(label: str) -> dict:
    if not isinstance(label, str):
        label = str(label)

    parts = label.split("___", 1)
    crop = parts[0].replace("_", " ").title().strip() if parts else "Unknown"
    disease_part = parts[1] if len(parts) > 1 else "Unknown"
    disease_clean = disease_part.replace("_", " ").strip()

    is_healthy = disease_clean.lower() == "healthy"
    disease_name = "Healthy" if is_healthy else disease_clean.title()

    formatted = f"{crop} — {disease_name}" if crop else disease_name

    return {
        "crop": crop,
        "disease": disease_name,
        "is_healthy": is_healthy,
        "formatted": formatted,
    }
