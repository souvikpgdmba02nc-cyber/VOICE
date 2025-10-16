# PyCharm Setup Guide - Voice Comparison App

## 🚀 Quick Start in PyCharm

### Method 1: Direct Run (Recommended)
1. **Open PyCharm**
2. **Open Project:** Navigate to `voice_comparison_app` folder
3. **Open `app.py`**
4. **Right-click** on `app.py` → **"Run 'app'"**
5. **Access:** `http://localhost:8501`

### Method 2: Terminal in PyCharm
1. **Open Terminal** in PyCharm (View → Tool Windows → Terminal)
2. **Run:** `python run_simple.py`
3. **Access:** `http://localhost:8501`

### Method 3: Configuration
1. **Run** → **Edit Configurations**
2. **Add New** → **Python**
3. **Script path:** `voice_comparison_app/app.py`
4. **Working directory:** `voice_comparison_app`
5. **Run** the configuration

## 📁 Project Structure
```
voice_comparison_app/
├── app.py              # ✅ Main application (CLEAN GRAPHS)
├── run_simple.py       # ✅ Simple launcher
├── requirements.txt    # ✅ Dependencies
├── README.md          # ✅ Documentation
├── CHANGELOG.md       # ✅ Change log
└── PYCHARM_SETUP.md   # ✅ This guide
```

## 🎯 Key Features (Updated)
- **Clean Graphs:** Only 8 key features shown (not cluttered)
- **Professional Styling:** Blue/purple color scheme
- **Realistic Similarity:** Different people get low scores (0.1-0.4)
- **PyCharm Compatible:** No emojis or special characters
- **File Size:** Up to 10MB audio files

## 🔧 Troubleshooting

### If Streamlit won't start:
1. **Try Method 1** (Direct Run in PyCharm)
2. **Check dependencies:** `pip install -r requirements.txt`
3. **Use run_simple.py** for SSL bypass

### If graphs look cluttered:
- **Fixed!** Now shows only 8 key features
- **Clean labels:** "RMS Energy" instead of "RMS_Energy"
- **Professional colors:** Blue and purple theme

## 📊 Expected Results

### Different People:
- **Similarity:** 0.1 - 0.4 (Low to No Match)
- **Interpretation:** "Different speakers"

### Same Person:
- **Similarity:** 0.6 - 0.9 (High to Very High Match)
- **Interpretation:** "Same speaker"

## ✅ Ready to Use!
The app is now professional, clean, and ready for PyCharm!
