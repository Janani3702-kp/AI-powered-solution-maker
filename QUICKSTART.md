# 🚀 Quick Start Guide - DevLearn AI

## Get Started in 3 Steps!

### Step 1: Get Your API Key
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

### Step 2: Setup Backend
```bash
# Navigate to Backend folder
cd C:\Users\JANAN\OneDrive\Desktop\Bharat\Backend

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env

# Edit .env file and paste your API key:
# GEMINI_API_KEY=your_actual_api_key_here

# Start the server
python app.py
```

You should see:
```
🚀 DevLearn AI Backend Starting...
📡 Server running on http://localhost:5000
✨ All AI endpoints ready!
```

### Step 3: Open Frontend
1. Open a new terminal/command prompt
2. Navigate to: `C:\Users\JANAN\OneDrive\Desktop\Bharat\Frontend`
3. Double-click `index.html` OR right-click → Open with → Your browser

---

## 🎯 Try These First!

### Test Code Explainer
1. Click "Code Explainer" tab
2. Paste this code:
```python
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)
```
3. Click "Explain Code"
4. Get detailed explanation!

### Chat with AI Tutor
1. Click "AI Tutor" tab
2. Ask: "How do I learn Python?"
3. Have a conversation!

### Simplify a Concept
1. Click "Concept Simplifier"
2. Enter: "Machine Learning"
3. Select: Beginner
4. Get simple explanation!

---

## ⚠️ Troubleshooting

**Backend won't start?**
- Check Python version: `python --version` (need 3.8+)
- Reinstall dependencies: `pip install -r requirements.txt`

**"Failed to connect to server"?**
- Make sure backend is running (Step 2)
- Check if you see the "Server running" message

**API errors?**
- Verify your API key in `.env` file
- Check you have internet connection
- Ensure API key is valid

---

## 📚 Full Documentation

See [README.md](file:///C:/Users/JANAN/OneDrive/Desktop/Bharat/README.md) for complete documentation.

---

**Happy Learning! 🎉**
