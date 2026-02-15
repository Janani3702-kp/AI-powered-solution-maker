from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

app = Flask(__name__)
CORS(app)

# Initialize Gemini model
model = genai.GenerativeModel('gemini-pro')

@app.route('/api/explain-code', methods=['POST'])
def explain_code():
    """Explain code snippets with detailed analysis"""
    try:
        data = request.json
        code = data.get('code', '')
        language = data.get('language', 'auto-detect')
        
        prompt = f"""You are an expert programming tutor. Analyze and explain the following {language} code in detail:

```{language}
{code}
```

Provide:
1. **Overview**: What does this code do?
2. **Line-by-Line Breakdown**: Explain each significant line or block
3. **Key Concepts**: Important programming concepts used
4. **Time/Space Complexity**: If applicable
5. **Best Practices**: Any improvements or considerations

Make it clear and educational for learners."""

        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'explanation': response.text
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/simplify-concept', methods=['POST'])
def simplify_concept():
    """Simplify complex technical concepts"""
    try:
        data = request.json
        concept = data.get('concept', '')
        level = data.get('level', 'beginner')
        
        level_prompts = {
            'beginner': 'Explain like I\'m 10 years old, using simple analogies and everyday examples.',
            'intermediate': 'Explain with some technical details, assuming basic programming knowledge.',
            'advanced': 'Provide a comprehensive technical explanation with implementation details.'
        }
        
        prompt = f"""You are a master educator. Explain the concept of "{concept}" at a {level} level.

{level_prompts.get(level, level_prompts['beginner'])}

Structure your explanation:
1. **Simple Definition**: One-sentence summary
2. **Detailed Explanation**: Break it down clearly
3. **Real-World Analogy**: Relate it to something familiar
4. **Why It Matters**: Practical importance
5. **Example**: Simple code or scenario (if applicable)

Make it engaging and easy to understand."""

        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'explanation': response.text
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/chat-tutor', methods=['POST'])
def chat_tutor():
    """Interactive AI tutor for learning"""
    try:
        data = request.json
        message = data.get('message', '')
        context = data.get('context', [])
        
        # Build conversation context
        conversation = ""
        for msg in context[-5:]:  # Keep last 5 messages for context
            conversation += f"{msg['role']}: {msg['content']}\n"
        
        prompt = f"""You are an enthusiastic and patient AI tutor helping someone learn technology.

Previous conversation:
{conversation}

Student: {message}

Respond as a helpful tutor:
- Answer questions clearly and thoroughly
- Provide examples when helpful
- Encourage learning and curiosity
- Break down complex topics
- Suggest next steps or related topics to explore

Keep responses conversational and supportive."""

        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'response': response.text
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/generate-docs', methods=['POST'])
def generate_docs():
    """Generate documentation from code"""
    try:
        data = request.json
        code = data.get('code', '')
        language = data.get('language', 'auto-detect')
        
        prompt = f"""You are a technical documentation expert. Generate comprehensive documentation for this {language} code:

```{language}
{code}
```

Create professional documentation including:
1. **Function/Class Overview**: Purpose and functionality
2. **Parameters**: List all parameters with types and descriptions
3. **Return Value**: What it returns and type
4. **Usage Examples**: 2-3 practical examples
5. **Notes**: Any important considerations or edge cases

Format it in clean markdown suitable for README files."""

        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'documentation': response.text
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/debug-help', methods=['POST'])
def debug_help():
    """Provide debugging assistance"""
    try:
        data = request.json
        error = data.get('error', '')
        code = data.get('code', '')
        description = data.get('description', '')
        
        prompt = f"""You are an expert debugger helping solve a programming issue.

**Error/Issue**: {error}

**Code** (if provided):
```
{code}
```

**Description**: {description}

Provide debugging help:
1. **Root Cause**: What's likely causing this issue?
2. **Explanation**: Why does this error occur?
3. **Solution Steps**: Step-by-step fix instructions
4. **Code Fix**: Corrected code example (if applicable)
5. **Prevention**: How to avoid this in the future

Be specific and actionable."""

        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'help': response.text
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/learning-path', methods=['POST'])
def learning_path():
    """Generate personalized learning roadmap"""
    try:
        data = request.json
        topic = data.get('topic', '')
        current_level = data.get('currentLevel', 'beginner')
        goal = data.get('goal', '')
        
        prompt = f"""You are a learning path architect. Create a structured learning roadmap for:

**Topic**: {topic}
**Current Level**: {current_level}
**Goal**: {goal}

Create a comprehensive learning path:
1. **Prerequisites**: What to know before starting
2. **Phase 1 - Foundations**: Core concepts (2-3 weeks)
3. **Phase 2 - Intermediate**: Building on basics (3-4 weeks)
4. **Phase 3 - Advanced**: Deep dive topics (4-6 weeks)
5. **Phase 4 - Mastery**: Real projects and specialization (ongoing)

For each phase:
- Key topics to learn
- Recommended resources (courses, docs, tutorials)
- Practice projects
- Milestones to track progress

Make it actionable and motivating."""

        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'path': response.text
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/quiz-generate', methods=['POST'])
def quiz_generate():
    """Generate quiz questions from content"""
    try:
        data = request.json
        topic = data.get('topic', '')
        difficulty = data.get('difficulty', 'medium')
        num_questions = data.get('numQuestions', 5)
        
        prompt = f"""You are a quiz creator. Generate {num_questions} {difficulty} difficulty quiz questions about: {topic}

Create diverse question types:
- Multiple choice
- True/False
- Short answer
- Code completion (if applicable)

For each question provide:
1. The question
2. Answer options (for multiple choice)
3. Correct answer
4. Brief explanation of why the answer is correct

Format as JSON array:
[
  {{
    "question": "...",
    "type": "multiple_choice",
    "options": ["A", "B", "C", "D"],
    "correct": "A",
    "explanation": "..."
  }}
]

Make questions educational and thought-provoking."""

        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'quiz': response.text
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/analyze-codebase', methods=['POST'])
def analyze_codebase():
    """Analyze codebase structure and provide insights"""
    try:
        data = request.json
        files = data.get('files', [])
        structure = data.get('structure', '')
        
        prompt = f"""You are a senior software architect analyzing a codebase.

**Codebase Structure:**
{structure}

**Sample Files:**
{chr(10).join([f"- {f}" for f in files[:20]])}

Provide a comprehensive analysis:
1. **Architecture Overview**: High-level architecture pattern (MVC, microservices, etc.)
2. **Project Structure**: Organization and folder hierarchy
3. **Key Components**: Main modules and their responsibilities
4. **Technology Stack**: Identified frameworks, libraries, and tools
5. **Code Organization**: How code is structured and separated
6. **Entry Points**: Main files and starting points
7. **Dependencies**: Key dependencies and relationships
8. **Recommendations**: Suggestions for navigation and understanding
9. **Learning Path**: Where to start exploring this codebase

Make it beginner-friendly and actionable."""

        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'analysis': response.text
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/track-progress', methods=['POST'])
def track_progress():
    """Track and analyze learning progress"""
    try:
        data = request.json
        activity = data.get('activity', '')
        topic = data.get('topic', '')
        history = data.get('history', [])
        
        prompt = f"""You are a learning analytics expert tracking student progress.

**Current Activity:** {activity}
**Topic:** {topic}

**Recent Learning History:**
{chr(10).join([f"- {h}" for h in history[-10:]])}

Provide personalized feedback:
1. **Progress Summary**: What they've accomplished
2. **Strengths**: Areas where they're doing well
3. **Areas for Improvement**: Topics that need more practice
4. **Next Steps**: Recommended next learning activities
5. **Motivation**: Encouraging message and milestones reached
6. **Resources**: Suggested materials for current level
7. **Practice Suggestions**: Hands-on exercises to try

Be encouraging and specific."""

        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'feedback': response.text
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'DevLearn AI Backend is running'
    })

if __name__ == '__main__':
    print("🚀 DevLearn AI Backend Starting...")
    print("📡 Server running on http://localhost:5000")
    print("✨ All AI endpoints ready!")
    app.run(debug=True, port=5000)
