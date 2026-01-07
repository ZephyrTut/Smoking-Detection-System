# YOLO Models Directory

This directory is used to store YOLOv8 model files.

## Model Files

Place your trained YOLOv8 model file here:
- `best.pt` - Main model file for smoking detection

## Getting the Model

### Option 1: Use Pre-trained Model
If you don't have a custom trained model, the system will automatically download and use the YOLOv8n pre-trained model.

### Option 2: Custom Trained Model
1. Train your model using Ultralytics YOLOv8
2. Copy your `best.pt` file to this directory
3. Update `.env` if using a different filename:
   ```
   YOLO_MODEL_PATH=models/your_model.pt
   ```

## Training Your Own Model

For training a custom smoking detection model:

```python
from ultralytics import YOLO

# Load a pretrained model
model = YOLO('yolov8n.pt')

# Train the model on your dataset
results = model.train(
    data='smoking.yaml',  # Your dataset config
    epochs=100,
    imgsz=640,
    batch=16,
    name='smoking_detection'
)

# Export the model
model.export(format='pt')
```

## Dataset Format

Prepare your dataset in YOLO format:
```
dataset/
├── images/
│   ├── train/
│   └── val/
├── labels/
│   ├── train/
│   └── val/
└── smoking.yaml
```

Example `smoking.yaml`:
```yaml
path: ./dataset
train: images/train
val: images/val

names:
  0: smoking
```
