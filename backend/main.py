from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import torch
import torch.nn.functional as F
from torchvision import models, transforms
from PIL import Image
import io

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

print("🧠 Loading Model...")

device = torch.device("cpu") 

model = models.resnet18()
model.fc = torch.nn.Linear(model.fc.in_features, 2)

try:
    model.load_state_dict(torch.load("cifake_resnet18.pth", map_location=device))
    model.eval()
    print("Model successfully loaded!")
except FileNotFoundError:
    print("ERROR: Could not find 'cifake_resnet18.pth'. Please check your folder.")

loader = transforms.Compose([

    transforms.Resize(32),

    transforms.CenterCrop(32),
    
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

def degrade_image(image):
    buffer = io.BytesIO()
    image.save(buffer, format="JPEG", quality=50) 
    buffer.seek(0)
    return Image.open(buffer).convert("RGB")

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data)).convert("RGB")
        image = degrade_image(image)

        tensor = loader(image).unsqueeze(0).to(device)
        with torch.no_grad():
            outputs = model(tensor)
            probs = F.softmax(outputs, dim=1)
        
        conf_real = probs[0][0].item() * 100
        conf_fake = probs[0][1].item() * 100
        
        verdict = "REAL" if conf_real > conf_fake else "FAKE"
        confidence = max(conf_real, conf_fake)
        
        return {
            "verdict": verdict,
            "confidence": round(confidence, 2),
            "details": {"real": round(conf_real, 2), "fake": round(conf_fake, 2)}
        }

    except Exception as e:
        return {"error": str(e)}

# To run this: uvicorn main:app --reload