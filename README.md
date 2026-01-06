# AI Image Detector

A full-stack web application that detects whether an image is real or AI-generated using a PyTorch ResNet-18 model. The project consists of a Python FastAPI backend and a React (TypeScript) frontend.

## Prerequisites
* **Python 3.8+**
* **Node.js 14+**

## Project Structure
* **backend/**: Contains the FastAPI server and the PyTorch model (`.pth` file).
* **frontend/**: Contains the React application built with Vite and TypeScript.

## Setup Instructions

This project requires two separate terminals running simultaneously: one for the backend server and one for the frontend interface.

### 1. Backend Setup (Python API)

Open your first terminal and navigate to the project root.

1. Navigate to the backend folder:
   cd backend

2. Create a virtual environment:
   python -m venv venv

3. Activate the virtual environment:
   # Windows
   .\venv\Scripts\Activate
   
   # Mac/Linux
   source venv/bin/activate

4. Install dependencies:
   pip install -r requirements.txt

5. Start the API server:
   uvicorn main:app --reload

The server will start at http://127.0.0.1:8000.

### 2. Frontend Setup (React App)

Open a new terminal window and navigate to the project root.

1. Navigate to the frontend folder:
   cd frontend

2. Install dependencies:
   npm install

3. Start the application:
   npm run dev

The application will start at http://localhost:5173.

## Usage

1. Ensure both the backend and frontend terminals are running.
2. Open your web browser to the localhost link provided by the frontend terminal (usually http://localhost:5173).
3. Click "Choose Image" to upload a .jpg or .png file.
4. Click "Analyze Now" to view the prediction results.