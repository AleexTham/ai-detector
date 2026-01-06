import torch
import sys
import platform

def print_status():
    print("="*40)
    print("      SYSTEM DIAGNOSTICS      ")
    print("="*40)
    
    print(f"Python:       {sys.version.split()[0]}")
    print(f"OS:           {platform.system()} {platform.release()}")

    print(f"PyTorch:      {torch.__version__}")
    
    if torch.cuda.is_available():
        device_name = torch.cuda.get_device_name(0)
        total_memory = torch.cuda.get_device_properties(0).total_memory / 1e9
        print(f"SUCCESS: GPU DETECTED!")
        print(f"   Device:    {device_name}")
        print(f"   VRAM:      {total_memory:.2f} GB")
        print(f"   CUDA Ver:  {torch.version.cuda}")
    else:
        print("\FAILURE: No GPU detected.")
        print("   Running on CPU (Training will be slow).")
        print("   Did you run the specific pip install command?")

if __name__ == "__main__":
    print_status()