# Backend - AI Interview Evaluator

FastAPI-based backend for evaluating technical interview answers using ML models.

## 📦 Dependencies

- **FastAPI**: Modern async web framework
- **Uvicorn**: ASGI server
- **Sentence Transformers**: Semantic similarity
- **scikit-learn**: ML models
- **NumPy & SciPy**: Numerical computing

## 🚀 Quick Start

```bash
# Setup virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env

# Run development server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## 📝 API Routes

### `/health` (GET)
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "models_loaded": true
}
```

### `/evaluate` (POST)
Evaluate an interview answer.

**Request:**
```json
{
  "role": "Backend Engineer",
  "question": "How do you handle database scaling?",
  "answer": "I would implement sharding and caching..."
}
```

**Response:**
```json
{
  "score": 8.5,
  "strengths": "good conceptual depth",
  "weakness": "needs specific examples",
  "ai_probability": 0.25,
  "ai_reason": "Response shows natural language patterns",
  "style_classification": "Human-like",
  "avatar_prompt": "Your answer demonstrates..."
}
```

### `/avatar-script` (POST)
Generate avatar script from evaluation.

## 🤖 ML Components

### InterviewEvaluator (`ml/evaluator.py`)
- Scores answers across 5 dimensions
- Uses semantic similarity for relevance
- Extracts linguistic features
- Generates personalized feedback

**Dimensions:**
- Technical Accuracy (25%)
- Conceptual Depth (25%)
- Clarity (20%)
- Relevance (15%)
- Completeness (15%)

### AIDetector (`ml/ai_detector.py`)
- Detects AI-generated content
- Classifies response style (ChatGPT-like, Gemini-like, Human-like)
- Analyzes 40+ linguistic patterns
- RandomForest classifier

**Detection Features:**
- Formal transition phrases
- Sentence length uniformity
- Vocabulary analysis
- Personal perspective markers
- Structural patterns

## 🔧 Configuration

Create `.env` file from `.env.example`:

```env
# Server
API_HOST=0.0.0.0
API_PORT=8000

# ML Settings
SEMANTIC_MODEL=all-MiniLM-L6-v2
AI_DETECTOR_THRESHOLD=0.6

# Vidnoz Integration
VIDNOZ_API_KEY=your_key
VIDNOZ_AVATAR_ID=your_id
```

## 🐳 Docker

```bash
# Build image
docker build -t ai-interviewer-backend .

# Run container
docker run -p 8000:8000 --env-file .env ai-interviewer-backend

# With docker-compose
docker-compose up backend
```

## 📊 Model Performance

- **Semantic Similarity**: Cosine similarity 0-1 (normalized)
- **AI Detection**: Probability 0-1
- **Scoring**: Weighted average 0-10
- **Confidence**: Based on feature extraction

## 🔄 Request Flow

```
Request
   ↓
Validate Input
   ↓
Extract Features
   ↓
Semantic Scoring
   ↓
AI Detection
   ↓
Generate Feedback
   ↓
Create Avatar Prompt
   ↓
Response JSON
```

## 🧪 Testing

```bash
# Run tests
pytest tests/

# With coverage
pytest --cov=.

# Specific test
pytest tests/test_evaluator.py -v
```

## 📈 Performance

- Response time: <500ms per evaluation
- Memory: ~2GB for ML models
- CPU: Can handle 10+ concurrent requests
- Scalable with load balancing

## 🔐 Security Best Practices

- Input validation on all endpoints
- CORS configured
- Non-root Docker user
- Environment variable management
- Rate limiting (add with FastAPI middleware)

## 🐛 Debugging

Enable debug logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

Check health endpoint:
```bash
curl http://localhost:8000/health
```

## 📚 Advanced Configuration

### Custom Semantic Model
```python
# In config.py or environment
SEMANTIC_MODEL=all-mpnet-base-v2  # More accurate but slower
```

### Adjust Scoring Weights
Edit `ml/evaluator.py`:
```python
weights = {
    "technical_accuracy": 0.3,  # Increase weight
    "conceptual_depth": 0.2,
    ...
}
```

### Fine-tune AI Detection
Modify thresholds in `ml/ai_detector.py`:
```python
AI_DETECTOR_THRESHOLD = 0.5  # Lower = more sensitive
```

## 🚀 Production Deployment

1. Set `PYTHONUNBUFFERED=1` environment variable
2. Use Gunicorn with Uvicorn workers:
   ```bash
   gunicorn main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker
   ```
3. Configure reverse proxy (Nginx)
4. Enable SSL/TLS
5. Monitor with error tracking (Sentry)

## 📞 Support

For issues, check:
- Backend logs
- `.env` configuration
- ML model downloads
- API endpoint responses

---

**Backend for AI Interview Evaluator**
