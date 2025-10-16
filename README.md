# 🎤 Voice Comparison App

A complete Streamlit web application for comparing voice characteristics using AI-based audio analytics. The app allows users to upload a reference voice file and their own recorded voice file, then compares both voices and displays key audio analytics graphs and similarity scores.

## ✨ Features

- **Reference Voice Upload**: Upload reference audio files (.wav or .mp3, max 100KB)
- **Recorded Voice Upload**: Upload your recorded voice file (.wav or .mp3, max 100KB)
- **Audio Feature Extraction**: 
  - Root Mean Square (RMS)
  - Zero Crossing Rate (ZCR)
  - Spectral Centroid
  - Spectral Bandwidth
- **Similarity Analysis**: Cosine similarity scoring (0 to 1)
- **Visualizations**: 
  - Comparison bar charts
  - Waveform displays
  - Spectrogram visualizations
- **Download Support**: Export comparison charts as PNG
- **Mathematical Formulas**: Display LaTeX equations for all features
- **Modern UI**: Dark-themed, responsive design with progress indicators

## 🚀 Quick Start

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:
   ```bash
   streamlit run app.py
   ```

3. **Open in Browser**:
   The app will automatically open at `http://localhost:8501`

## 📋 Requirements

- Python 3.8+
- streamlit
- librosa
- numpy
- soundfile
- matplotlib
- streamlit-audiorecorder
- scipy

## 🎯 How to Use

1. **Upload Reference Voice**: 
   - Click "Choose a reference audio file"
   - Select a .wav or .mp3 file (max 100KB)
   - The app will automatically process and display the audio

2. **Upload Your Voice**:
   - Click "Choose your recorded voice file"
   - Select a .wav or .mp3 file of your voice (max 100KB)
   - The app will automatically process and display the audio

3. **Analyze**:
   - Click "🚀 Analyze Voice Similarity" button
   - View the similarity score and comparison charts
   - Download the comparison chart as PNG

4. **Reset**:
   - Click "🔄 Reset Application" to clear all data and start over

## 🔬 Technical Details

### Audio Processing
- All audio is processed in-memory (no external database)
- Automatic sample rate normalization to 22,050 Hz
- Audio clips are limited to 5 seconds for optimal processing
- Supports both mono and stereo audio (converted to mono)

### Feature Extraction
- **RMS**: Measures the energy/power of the audio signal
- **ZCR**: Indicates the rate of sign changes in the signal
- **Spectral Centroid**: Represents the "brightness" of the sound
- **Spectral Bandwidth**: Measures the spread of the spectrum

### Similarity Calculation
Uses cosine similarity to compare feature vectors:
```
similarity = (A · B) / (||A|| × ||B||)
```

## 📊 Mathematical Formulas

- **RMS**: `RMS = √((1/N) × Σ(y_i²))`
- **ZCR**: `ZCR = (1/(N-1)) × Σ[sign(y_i) ≠ sign(y_{i+1})]`
- **Spectral Centroid**: `C = (Σ f_k × S(k)) / (Σ S(k))`
- **Spectral Bandwidth**: `B = √(Σ(f_k - C)² × S(k))`

## 🎨 UI Features

- **Dark Theme**: Modern, professional appearance
- **Responsive Design**: Works on desktop and mobile
- **Progress Indicators**: Visual feedback during processing
- **Interactive Charts**: Hover effects and value labels
- **Audio Players**: Built-in audio playback for both files
- **Download Support**: Export visualizations as high-quality PNG

## 🔧 Troubleshooting

### Common Issues

1. **Audio Recording Not Working**:
   - Ensure microphone permissions are granted
   - Try refreshing the browser page
   - Check if another application is using the microphone

2. **File Upload Errors**:
   - Ensure file is .wav or .mp3 format
   - Check file size is under 100KB
   - Try converting audio to a different format

3. **Processing Errors**:
   - Ensure audio files are not corrupted
   - Try with shorter audio clips
   - Check that audio contains actual sound (not silence)

### Performance Tips

- Use shorter audio clips (2-5 seconds) for faster processing
- Ensure good audio quality for better feature extraction
- Close other browser tabs to free up memory

## 📁 Project Structure

```
voice_comparison_app/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── assets/            # Optional: sample audio files
└── README.md          # This file
```

## 🤝 Contributing

This is a complete, production-ready application. Feel free to:
- Add more audio features
- Implement different similarity metrics
- Add support for more audio formats
- Enhance the UI/UX

## 📄 License

This project is open source and available under the MIT License.

---

**Built with ❤️ using Streamlit, Librosa, and Python**
