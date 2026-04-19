# 👨‍💻 Development Guide

Guide for developers working on AI Interview Evaluator.

## Setup for Development

### Clone & Setup

```bash
# Clone the repository
git clone <repository-url>
cd ai-interviewer

# Run automated setup
./setup.sh          # Linux/Mac
setup.bat          # Windows

# Or manual setup (see README.md)
```

### IDE Setup

#### VS Code (Recommended)

**Extensions:**
```json
{
  "recommendations": [
    "ms-python.python",
    "ms-python.vscode-pylance",
    "esbenp.prettier-vscode",
    "dbaeumer.vscode-eslint",
    "ms-vscode.makefile-tools"
  ]
}
```

**Settings (.vscode/settings.json):**
```json
{
  "python.formatting.provider": "black",
  "[python]": {
    "editor.formatOnSave": true,
    "editor.defaultFormatter": "ms-python.python"
  },
  "[javascript]": {
    "editor.formatOnSave": true,
    "editor.defaultFormatter": "esbenp.prettier-vscode"
  }
}
```

#### PyCharm

- Open project
- Configure Python interpreter (venv)
- Mark `backend` as Sources Root
- Install packages: File → Settings → Project → Python Packages

---

## Project Structure Deep Dive

```
ai-interviewer/
├── backend/                    # FastAPI backend
│   ├── main.py                # Entry point & routes
│   ├── config.py              # Settings & configuration
│   ├── ml/
│   │   ├── __init__.py
│   │   ├── evaluator.py       # Interview evaluation logic
│   │   └── ai_detector.py     # AI detection & classification
│   ├── requirements.txt       # Python dependencies
│   ├── Dockerfile             # Docker configuration
│   ├── .env.example           # Environment template
│   └── README.md              # Backend documentation
├── frontend/                  # React + Vite frontend
│   ├── src/
│   │   ├── main.jsx           # App entry point
│   │   ├── App.jsx            # Root component
│   │   ├── index.css          # Global styles
│   │   ├── App.css            # App styles
│   │   └── components/
│   │       ├── InterviewEvaluator.jsx     # Main container
│   │       ├── EvaluationForm.jsx        # Input form
│   │       ├── EvaluationResult.jsx      # Results display
│   │       ├── VoiceRecorder.jsx         # Voice input
│   │       └── AvatarResponse.jsx        # Avatar video
│   ├── index.html             # HTML template
│   ├── package.json           # Node dependencies
│   ├── vite.config.js         # Vite config
│   ├── tailwind.config.js     # Tailwind config
│   ├── postcss.config.js      # PostCSS config
│   ├── Dockerfile             # Docker configuration
│   ├── .env.example           # Environment template
│   └── README.md              # Frontend documentation
├── docker-compose.yml         # Multi-service Docker config
├── .gitignore                 # Git ignore rules
├── .github/
│   └── workflows/             # CI/CD pipelines
│       ├── backend-tests.yml
│       ├── frontend-build.yml
│       └── docker-build.yml
├── setup.sh / setup.bat       # Setup scripts
├── README.md                  # Main documentation
├── DEPLOYMENT.md              # Deployment guides
├── VIDNOZ_SETUP.md            # Vidnoz integration guide
└── DEVELOPMENT.md             # This file
```

---

## Coding Standards

### Python (Backend)

**Style Guide:** PEP 8

```bash
# Install linters
pip install black flake8 isort

# Format code
black backend/
isort backend/

# Check style
flake8 backend/
```

**Type Hints:**
```python
from typing import Dict, List, Optional

def score_answer(
    role: str,
    question: str,
    answer: str
) -> Dict[str, float]:
    """Type-hinted functions are required"""
    pass
```

**Docstrings:**
```python
def calculate_score(text: str, criteria: Dict) -> float:
    """
    Calculate evaluation score.
    
    Args:
        text: The text to evaluate
        criteria: Evaluation criteria dict
    
    Returns:
        Score between 0 and 10
    
    Raises:
        ValueError: If text is empty
    """
    if not text:
        raise ValueError("Text cannot be empty")
    # Implementation...
```

### JavaScript/React (Frontend)

**Style Guide:** Prettier + ESLint

```bash
# Format code
npm run format

# Lint code
npm run lint
```

**Component Structure:**
```jsx
import React, { useState } from 'react'

/**
 * Description of what this component does
 * 
 * @component
 * @example
 * return (<MyComponent initialValue={5} />)
 */
const MyComponent = ({ initialValue = 0 }) => {
  const [state, setState] = useState(initialValue)
  
  // Component logic here
  
  return (
    // JSX here
  )
}

export default MyComponent
```

**Props Validation:**
```jsx
import PropTypes from 'prop-types'

MyComponent.propTypes = {
  initialValue: PropTypes.number,
  onSubmit: PropTypes.func.isRequired,
}

MyComponent.defaultProps = {
  initialValue: 0,
}
```

---

## API Development

### Adding New Endpoints

1. **Define Pydantic Model** (backend/main.py):
```python
from pydantic import BaseModel

class NewRequest(BaseModel):
    param1: str
    param2: int
```

2. **Create Endpoint** (backend/main.py):
```python
@app.post("/new-endpoint")
async def new_endpoint(request: NewRequest):
    """Endpoint description"""
    try:
        # Implementation
        return {"result": "success"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

3. **Test Endpoint**:
```bash
curl -X POST http://localhost:8000/new-endpoint \
  -H "Content-Type: application/json" \
  -d '{"param1": "value", "param2": 123}'
```

### API Documentation

Auto-generated via FastAPI:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## ML Model Development

### Adding New Features to Evaluator

Edit `backend/ml/evaluator.py`:

```python
def _score_new_dimension(self, answer: str, features: Dict) -> float:
    """Score a new evaluation dimension"""
    score = 5  # Base score
    
    # Add logic
    if "keyword" in answer.lower():
        score += 2
    
    return min(10, score)
```

Update dimension scores:
```python
return {
    "technical_accuracy": self._score_technical_accuracy(...),
    "conceptual_depth": self._score_conceptual_depth(...),
    "my_new_dimension": self._score_new_dimension(...),  # Add here
}
```

### Improving AI Detection

Edit `backend/ml/ai_detector.py`:

Add to `AI_INDICATORS`:
```python
AI_INDICATORS = {
    "new_pattern": [
        "phrase1", "phrase2", "phrase3"
    ]
}
```

Add detection logic in `_calculate_ai_score()`:
```python
if any(phrase.lower() in text_lower for phrase in self.AI_INDICATORS["new_pattern"]):
    score += 0.1
```

---

## Frontend Development

### Component Lifecycle

```jsx
// 1. Initialization
const [state, setState] = useState(defaultValue)

// 2. Side effects
useEffect(() => {
  // Run after render
  return () => {
    // Cleanup before unmount
  }
}, [dependencies])

// 3. Event handlers
const handleEvent = (e) => {
  // Handle user interactions
}

// 4. Conditional rendering
return (
  loading ? <Spinner /> :
  error ? <Error /> :
  <Content />
)
```

### Adding New Components

1. Create component file:
```jsx
// frontend/src/components/NewComponent.jsx
const NewComponent = ({ prop1, prop2 }) => {
  return <div>Component</div>
}
export default NewComponent
```

2. Import in parent:
```jsx
import NewComponent from './NewComponent'
```

3. Use in JSX:
```jsx
<NewComponent prop1="value" prop2={value} />
```

---

## Testing

### Backend Tests

```bash
cd backend

# Install test dependencies
pip install pytest pytest-cov pytest-asyncio

# Create test file
touch tests/test_evaluator.py
```

**Example test:**
```python
import pytest
from ml.evaluator import InterviewEvaluator

@pytest.fixture
def evaluator():
    return InterviewEvaluator()

def test_score_answer(evaluator):
    result = evaluator.score_answer(
        role="Engineer",
        question="What is OOP?",
        answer="Object-oriented programming is..."
    )
    assert result["score"] >= 0
    assert result["score"] <= 10
    assert "strengths" in result
```

**Run tests:**
```bash
# All tests
pytest

# With coverage
pytest --cov=. --cov-report=html

# Specific test
pytest tests/test_evaluator.py::test_score_answer -v
```

### Frontend Tests

```bash
cd frontend

# Install test dependencies
npm install @testing-library/react @testing-library/jest-dom vitest

# Create test file
touch src/components/__tests__/EvaluationForm.test.jsx
```

**Example test:**
```jsx
import { render, screen } from '@testing-library/react'
import EvaluationForm from '../EvaluationForm'

describe('EvaluationForm', () => {
  it('renders form fields', () => {
    render(<EvaluationForm onSubmit={jest.fn()} />)
    expect(screen.getByPlaceholderText(/Enter the interview question/)).toBeInTheDocument()
  })
})
```

**Run tests:**
```bash
npm test
```

---

## Debugging

### Backend Debugging

**Using pdb:**
```python
import pdb; pdb.set_trace()  # Breakpoint
```

**Using logging:**
```python
import logging
logger = logging.getLogger(__name__)
logger.info("Debug message")
logger.error("Error message")
```

**VS Code Debug:**
```json
{
  "name": "Python: FastAPI",
  "type": "python",
  "request": "launch",
  "program": "${workspaceFolder}/backend/main.py",
  "console": "integratedTerminal"
}
```

### Frontend Debugging

**Browser DevTools:**
- F12 or Right-click → Inspect
- Console tab for errors
- React DevTools extension

**VS Code Debugger:**
```json
{
  "type": "chrome",
  "request": "launch",
  "name": "Launch Chrome",
  "url": "http://localhost:5173",
  "webRoot": "${workspaceFolder}/frontend"
}
```

---

## Common Development Tasks

### Add New ML Model

1. Save model file to `backend/ml/models/`
2. Create loader in `backend/ml/evaluator.py`
3. Integrate into evaluation flow

### Modify Evaluation Criteria

1. Edit `backend/ml/evaluator.py` → `_load_rubric()`
2. Update dimension scoring methods
3. Adjust weights in `_calculate_final_score()`
4. Test with sample answers

### Add Frontend Feature

1. Create component in `frontend/src/components/`
2. Add state management if needed
3. Integrate with API in main component
4. Add styling with Tailwind CSS
5. Test responsiveness

### Update Dependencies

**Python:**
```bash
# List outdated packages
pip list --outdated

# Update package
pip install --upgrade package-name

# Update requirements.txt
pip freeze > requirements.txt
```

**Node:**
```bash
# Check for updates
npm outdated

# Update package
npm update package-name

# Update all
npm update
```

---

## Git Workflow

### Branching Strategy

```
main (production-ready)
├── develop (development)
│   ├── feature/user-auth
│   ├── feature/new-model
│   ├── bugfix/login-issue
│   └── docs/update-readme
```

### Making Changes

```bash
# Create feature branch
git checkout -b feature/my-feature

# Make changes and commit
git add .
git commit -m "feat: add new feature"

# Push to remote
git push origin feature/my-feature

# Create Pull Request
# → Get reviewed
# → Merge to develop
# → Eventually merge to main
```

### Commit Convention

```
feat: Add new feature
fix: Fix bug
docs: Update documentation
style: Format code
refactor: Restructure code
test: Add tests
chore: Update dependencies
```

---

## Performance Optimization

### Backend

- Cache ML models in memory
- Use async/await for I/O operations
- Implement database connection pooling
- Add response caching headers
- Use compression (gzip)

### Frontend

- Code splitting with dynamic imports
- Lazy load components
- Memoize expensive computations
- Optimize re-renders with useCallback/useMemo
- Use production builds

---

## Security Practices

- Always validate input
- Use environment variables for secrets
- Sanitize user data
- Implement CSRF protection
- Use HTTPS in production
- Keep dependencies updated
- Use security headers (CORS, CSP)
- Regular security audits

---

## Resources

### Documentation
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [React Docs](https://react.dev/)
- [Vite Docs](https://vitejs.dev/)
- [Tailwind CSS](https://tailwindcss.com/)
- [scikit-learn](https://scikit-learn.org/)

### Tools
- [PostMan](https://www.postman.com/) - API testing
- [GitHub Copilot](https://github.com/features/copilot) - AI coding assistant
- [ChatGPT](https://chat.openai.com/) - General questions
- [StackOverflow](https://stackoverflow.com/) - Community Q&A

---

## Getting Help

1. Check documentation (README.md, DEPLOYMENT.md)
2. Search StackOverflow
3. Check project issues
4. Ask in discussions
5. Create new issue if bug

---

**Happy coding! 🎉**
