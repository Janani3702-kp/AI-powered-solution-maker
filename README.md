# 🚀 DevLearn AI

**An AI-powered platform to help you learn faster, work smarter, and become more productive with technology.**

DevLearn AI combines multiple AI-powered tools to enhance your learning and development experience, from explaining complex code to generating personalized learning paths.

---

## ✨ Features

### 💻 Code Explainer
- Paste any code snippet and get detailed explanations
- Line-by-line breakdowns
- Complexity analysis and best practices
- Supports multiple programming languages

### 🧠 Concept Simplifier
- Break down complex technical concepts
- Multiple difficulty levels (Beginner, Intermediate, Advanced)
- Real-world analogies and examples
- Clear, educational explanations

### 💬 AI Tutor
- Interactive chat-based learning assistant
- Ask questions about any technical topic
- Context-aware responses
- Personalized learning guidance

### 📚 Documentation Generator
- Auto-generate professional documentation from code
- Includes parameters, return values, and usage examples
- Clean markdown formatting
- Saves time on documentation tasks

### 🐛 Debug Helper
- Get help fixing bugs and understanding errors
- Paste error messages or describe issues
- Step-by-step troubleshooting
- Prevention tips

### 🗺️ Learning Path Generator
- Create personalized learning roadmaps
- Structured phases with milestones
- Resource recommendations
- Tailored to your current level and goals

### 📝 Quiz Generator
- Generate practice quizzes on any topic
- Multiple question types
- Adjustable difficulty
- Instant feedback and explanations

### 🔍 Codebase Structure Analyzer
- Understand complex codebases quickly
- AI-powered architecture analysis
- Identify key components and entry points
- Get navigation recommendations
- Perfect for hackathons and new projects

### 📊 Learning Progress Tracker
- Track your learning journey
- Get personalized feedback
- Identify strengths and improvement areas
- Receive tailored next steps
- Stay motivated with progress insights

---

## 🛠️ Tech Stack

- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Backend**: Python Flask
- **AI**: Google Gemini API
- **Design**: Modern dark theme with glassmorphism effects

---

## 📋 Prerequisites

- Python 3.8 or higher
- Google Gemini API key ([Get one here](https://makersuite.google.com/app/apikey))
- Modern web browser

---

## 🚀 Installation & Setup

### 1. Clone or Download the Project

Navigate to the project directory:
```bash
cd Bharat
```

### 2. Backend Setup

Navigate to the Backend folder:
```bash
cd Backend
```

Install Python dependencies:
```bash
pip install -r requirements.txt
```

Create a `.env` file (copy from `.env.example`):
```bash
copy .env.example .env
```

Edit the `.env` file and add your Gemini API key:
```
GEMINI_API_KEY=your_actual_api_key_here
```

### 3. Start the Backend Server

Run the Flask server:
```bash
python app.py
```

You should see:
```
🚀 DevLearn AI Backend Starting...
📡 Server running on http://localhost:5000
✨ All AI endpoints ready!
```

### 4. Open the Frontend

Open a new terminal/command prompt and navigate to the Frontend folder:
```bash
cd Frontend
```

Open `index.html` in your web browser:
- **Option 1**: Double-click `index.html`
- **Option 2**: Use a live server (recommended for development)
- **Option 3**: Right-click → Open with → Your browser

---

## 🎯 Usage

1. **Start the backend server** (must be running for AI features to work)
2. **Open the frontend** in your browser
3. **Choose a tool** from the navigation tabs
4. **Enter your input** and click the action button
5. **Get AI-powered results** instantly!

### Example Workflows

**Learning a New Concept:**
1. Go to "Concept Simplifier"
2. Enter "Machine Learning"
3. Select your level (e.g., Beginner)
4. Get a clear, simple explanation

**Understanding Code:**
1. Go to "Code Explainer"
2. Paste your code snippet
3. Select the programming language
4. Get detailed explanations

**Getting Unstuck:**
1. Go to "AI Tutor"
2. Ask your question in the chat
3. Have a conversation with the AI
4. Get personalized guidance

---

## 🎨 Design Features

- **Premium Dark Theme**: Sophisticated dark background with vibrant gradients
- **Glassmorphism**: Frosted glass effects on cards and panels
- **Smooth Animations**: Fade-ins, slide-ups, and hover effects
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Modern Typography**: Clean, readable Inter font family

---

## 📁 Project Structure

```
Bharat/
├── Backend/
│   ├── app.py              # Flask server with API endpoints
│   ├── requirements.txt    # Python dependencies
│   ├── .env.example        # Environment template
│   └── .env               # Your API key (create this)
│
└── Frontend/
    ├── index.html         # Main HTML structure
    ├── style.css          # Premium styling
    └── script.js          # Frontend logic & API calls
```

---

## 🔧 Troubleshooting

### Backend won't start
- Make sure Python 3.8+ is installed: `python --version`
- Install dependencies: `pip install -r requirements.txt`
- Check if port 5000 is available

### "Failed to connect to server" error
- Ensure the backend is running on `http://localhost:5000`
- Check the browser console for errors
- Verify CORS is enabled (already configured in `app.py`)

### API errors
- Verify your Gemini API key is correct in `.env`
- Check your API quota/limits
- Ensure you have internet connection

### Features not working
- Open browser developer tools (F12)
- Check the Console tab for errors
- Verify the backend terminal shows no errors

---

## 🌟 Tips for Best Experience

1. **Keep the backend running** while using the frontend
2. **Use specific questions** in the AI Tutor for better responses
3. **Provide context** in the Debug Helper for more accurate solutions
4. **Try different difficulty levels** in Concept Simplifier
5. **Experiment with various topics** to explore the AI's capabilities

---

## 📝 API Endpoints

The backend provides these endpoints:

- `POST /api/explain-code` - Code explanation
- `POST /api/simplify-concept` - Concept simplification
- `POST /api/chat-tutor` - Interactive tutoring
- `POST /api/generate-docs` - Documentation generation
- `POST /api/debug-help` - Debugging assistance
- `POST /api/learning-path` - Learning roadmap creation
- `POST /api/quiz-generate` - Quiz generation
- `POST /api/analyze-codebase` - Codebase structure analysis
- `POST /api/track-progress` - Learning progress tracking
- `GET /api/health` - Health check

---

## 🤝 Contributing

This is a learning and productivity tool built to help developers and learners. Feel free to:
- Report bugs or issues
- Suggest new features
- Improve the UI/UX
- Add new AI-powered tools

---

## 📄 License

This project is open source and available for educational purposes.

---

## 🙏 Acknowledgments

- **Google Gemini AI** for powering the intelligent features
- **Inter Font** by Rasmus Andersson
- Built with ❤️ for learners and developers

---

## 📞 Support

If you encounter any issues or have questions:
1. Check the Troubleshooting section above
2. Review the browser console for errors
3. Ensure all setup steps were followed correctly

---

**Happy Learning! 🚀**

Built with AI to help you learn smarter and build better.
