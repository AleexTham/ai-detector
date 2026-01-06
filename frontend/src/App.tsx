import { useState } from 'react'
import axios from 'axios'
import './App.css'

// 1. Define the shape of the data we expect from Python
interface PredictionResult {
  verdict: string;
  confidence: number;
  details: {
    real: number;
    fake: number;
  };
}

function App() {
  // 2. Add types to our State
  const [selectedFile, setSelectedFile] = useState<File | null>(null)
  const [preview, setPreview] = useState<string | null>(null)
  const [result, setResult] = useState<PredictionResult | null>(null)
  const [loading, setLoading] = useState<boolean>(false)

  // 3. Typed Event Handlers
  const handleFileChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0]
    if (file) {
      setSelectedFile(file)
      setPreview(URL.createObjectURL(file))
      setResult(null)
    }
  }

  const handleUpload = async () => {
    if (!selectedFile) return

    setLoading(true)
    const formData = new FormData()
    formData.append('file', selectedFile)

    try {
      // We tell Axios that the response data matches our 'PredictionResult' interface
      const response = await axios.post<PredictionResult>('http://127.0.0.1:8000/predict', formData)
      setResult(response.data)
    } catch (error) {
      console.error("Error:", error)
      alert("Could not connect to the Python server. Is it running?")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app-container">
      <header>
        <h1>🕵️ AI Deepfake Detector</h1>
        <p>Upload an image to test if it's Real or AI-Generated</p>
      </header>
      
      <div className="upload-section">
        <input 
          type="file" 
          id="file-upload" 
          className="hidden-input"
          onChange={handleFileChange} 
          accept="image/*" 
        />
        <label htmlFor="file-upload" className="upload-btn">
          {selectedFile ? "📸 Change Image" : "📂 Choose Image"}
        </label>
      </div>

      {preview && (
        <div className="preview-card">
          <img src={preview} alt="Preview" className="image-preview" />
          
          {!result && (
            <button onClick={handleUpload} disabled={loading} className="analyze-btn">
              {loading ? "⏳ Analyzing..." : "🔍 Analyze Now"}
            </button>
          )}
        </div>
      )}

      {result && (
        <div className={`result-card ${result.verdict.toLowerCase()}`}>
          <h2>VERDICT: {result.verdict}</h2>
          <div className="confidence-meter">
            <p>Confidence: <strong>{result.confidence}%</strong></p>
            <div className="bar-bg">
              <div 
                className="bar-fill" 
                style={{width: `${result.confidence}%`}}
              ></div>
            </div>
          </div>
          <div className="details">
            <small>Real Probability: {result.details.real}%</small>
            <small>Fake Probability: {result.details.fake}%</small>
          </div>
        </div>
      )}
    </div>
  )
}

export default App