import os
import sys
import json
import argparse
import random
from pathlib import Path
from PIL import Image

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
import torchvision.models as models
from torchvision.models import MobileNet_V3_Small_Weights

import config
from utils.preprocessing import get_train_transforms, get_val_transforms, find_dataset_directory

# Custom PyTorch Dataset from file paths
class PlantLeafDataset(Dataset):
    def __init__(self, samples, transform=None):
        """
        samples: list of (image_path, class_index)
        """
        self.samples = samples
        self.transform = transform

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        img_path, label = self.samples[idx]
        image = Image.open(img_path).convert("RGB")
        if self.transform:
            image = self.transform(image)
        return image, label


def create_model(num_classes: int):
    """Creates a MobileNetV3 Small transfer learning model."""
    try:
        model = models.mobilenet_v3_small(weights=MobileNet_V3_Small_Weights.DEFAULT)
    except Exception:
        # Fallback for older torchvision versions
        model = models.mobilenet_v3_small(pretrained=True)

    # Replace final classification layer
    in_features = model.classifier[3].in_features
    model.classifier[3] = nn.Linear(in_features, num_classes)
    return model


import sys
import io

# Force UTF-8 stdout encoding for Windows console compatibility
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

def train_model(epochs=3, batch_size=32, lr=1e-3, max_samples_per_class=300):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("==================================================")
    print("CropGuard AI - Deep Learning Training Pipeline")
    print(f"Using device: {device} ({torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU'})")
    print("==================================================")

    # 1. Discover Dataset
    dataset_root, class_images_map = find_dataset_directory()
    if not class_images_map:
        print("[Error] Could not find any valid leaf images in dataset paths!")
        sys.exit(1)

    # 2. Build Class Mapping preserving specified order where possible
    discovered_classes = list(class_images_map.keys())
    
    ordered_classes = []
    for std_cls in config.CLASS_NAMES:
        if std_cls in discovered_classes:
            ordered_classes.append(std_cls)
    for d_cls in sorted(discovered_classes):
        if d_cls not in ordered_classes:
            ordered_classes.append(d_cls)

    class_to_idx = {cls_name: i for i, cls_name in enumerate(ordered_classes)}
    idx_to_class = {i: cls_name for i, cls_name in enumerate(ordered_classes)}
    num_classes = len(ordered_classes)

    # 3. Create Train / Validation Splits (80/20)
    train_samples = []
    val_samples = []
    total_images_found = 0

    random.seed(42)
    for cls_name in ordered_classes:
        imgs = class_images_map.get(cls_name, [])
        total_images_found += len(imgs)
        if max_samples_per_class and len(imgs) > max_samples_per_class:
            imgs = random.sample(imgs, max_samples_per_class)
        
        random.shuffle(imgs)
        split_idx = int(0.8 * len(imgs))
        
        c_idx = class_to_idx[cls_name]
        for img_path in imgs[:split_idx]:
            train_samples.append((str(img_path), c_idx))
        for img_path in imgs[split_idx:]:
            val_samples.append((str(img_path), c_idx))

    print(f"\n--- Dataset Summary ---")
    print(f"Dataset Root: {dataset_root}")
    print(f"Number of Classes: {num_classes}")
    print(f"Total Discovered Images: {total_images_found}")
    print(f"Training Samples (80%): {len(train_samples)}")
    print(f"Validation Samples (20%): {len(val_samples)}")
    print(f"-----------------------\n")

    # 4. Create DataLoaders
    train_dataset = PlantLeafDataset(train_samples, transform=get_train_transforms())
    val_dataset = PlantLeafDataset(val_samples, transform=get_val_transforms())

    num_workers = 0  # Safe default for Windows
    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True, num_workers=num_workers)
    val_loader = DataLoader(val_dataset, batch_size=batch_size, shuffle=False, num_workers=num_workers)

    # 5. Initialize Model, Criterion, Optimizer
    model = create_model(num_classes).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=lr)

    # 6. Training Loop
    best_val_acc = 0.0
    best_model_state = None

    config.MODEL_DIR.mkdir(parents=True, exist_ok=True)

    for epoch in range(1, epochs + 1):
        model.train()
        running_loss = 0.0
        correct_train = 0
        total_train = 0

        for images, labels in train_loader:
            images, labels = images.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            running_loss += loss.item() * images.size(0)
            _, preds = torch.max(outputs, 1)
            correct_train += torch.sum(preds == labels.data).item()
            total_train += labels.size(0)

        epoch_train_loss = running_loss / total_train if total_train > 0 else 0.0
        epoch_train_acc = (correct_train / total_train) * 100 if total_train > 0 else 0.0

        # Validation Phase
        model.eval()
        val_loss = 0.0
        correct_val = 0
        total_val = 0

        with torch.no_grad():
            for images, labels in val_loader:
                images, labels = images.to(device), labels.to(device)
                outputs = model(images)
                loss = criterion(outputs, labels)

                val_loss += loss.item() * images.size(0)
                _, preds = torch.max(outputs, 1)
                correct_val += torch.sum(preds == labels.data).item()
                total_val += labels.size(0)

        epoch_val_loss = val_loss / total_val if total_val > 0 else 0.0
        epoch_val_acc = (correct_val / total_val) * 100 if total_val > 0 else 0.0

        print(f"Epoch {epoch}/{epochs}")
        print(f"Train Loss: {epoch_train_loss:.4f} | Train Acc: {epoch_train_acc:.2f}%")
        print(f"Validation Loss: {epoch_val_loss:.4f}")
        print(f"Validation Accuracy: {epoch_val_acc:.2f}%\n")

        if epoch_val_acc >= best_val_acc:
            best_val_acc = epoch_val_acc
            best_model_state = model.state_dict()

    print(f"==================================================")
    print(f"Best Validation Accuracy: {best_val_acc:.2f}%")

    # 7. Save Model & Class Mapping
    torch.save(best_model_state or model.state_dict(), config.MODEL_PATH)
    print(f"Model saved to: {config.MODEL_PATH}")

    class_mapping_data = {
        "class_to_idx": class_to_idx,
        "idx_to_class": {str(k): v for k, v in idx_to_class.items()},
        "num_classes": num_classes,
        "best_val_acc": best_val_acc
    }
    with open(config.CLASS_MAPPING_PATH, "w") as f:
        json.dump(class_mapping_data, f, indent=4)
    print(f"Class mapping saved to: {config.CLASS_MAPPING_PATH}")
    print(f"==================================================")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train CropGuard AI MobileNetV3 Disease Classifier")
    parser.add_argument("--epochs", type=int, default=config.DEFAULT_EPOCHS, help="Number of training epochs (default: 3)")
    parser.add_argument("--batch-size", type=int, default=config.DEFAULT_BATCH_SIZE, help="Batch size for training")
    parser.add_argument("--lr", type=float, default=config.DEFAULT_LR, help="Learning rate (default: 1e-3)")
    parser.add_argument("--max-samples", type=int, default=config.MAX_SAMPLES_PER_CLASS, help="Max images per class for rapid training")

    args = parser.parse_args()
    train_model(epochs=args.epochs, batch_size=args.batch_size, lr=args.lr, max_samples_per_class=args.max_samples)
