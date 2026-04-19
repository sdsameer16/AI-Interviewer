# Frontend - AI Interview Evaluator

Modern React + Vite frontend for the AI Interview Evaluator system.

## 🎨 Tech Stack

- **Vite**: Lightning-fast build tool
- **React 18**: UI library
- **Tailwind CSS**: Utility-first styling
- **Axios**: HTTP client
- **React Hot Toast**: Toast notifications
- **Lucide React**: Icon library

## 🚀 Quick Start

```bash
# Install dependencies
npm install

# Create .env file
cp .env.example .env

# Start dev server
npm run dev

# Open http://localhost:5173
```

## 📂 Project Structure

```
src/
├── main.jsx              # Entry point
├── App.jsx               # Main app component
├── index.css             # Global styles
└── components/
    ├── InterviewEvaluator.jsx    # Main container
    ├── EvaluationForm.jsx        # Input form
    ├── EvaluationResult.jsx      # Results display
    ├── VoiceRecorder.jsx         # Voice input
    └── AvatarResponse.jsx        # Avatar response
```

## 🎯 Components

### InterviewEvaluator
Main container managing app state and API communication.

**State:**
- `step`: Current UI step (input, result, avatar)
- `evaluation`: Evaluation result data
- `formData`: User input data

### EvaluationForm
Form for entering role, question, and answer.

**Props:**
- `onSubmit`: Submit handler
- `loading`: Loading state
- `initialData`: Pre-filled data

### VoiceRecorder
Record and transcribe voice input.

**Features:**
- Browser MediaRecorder API
- Mock transcription (ready for Speech-to-Text or Whisper API)
- Audio playback

### EvaluationResult
Display evaluation scores and feedback.

**Props:**
- `evaluation`: Evaluation object
- `formData`: Question and answer data
- `onViewAvatar`: Avatar view handler
- `onReset`: Reset handler

### AvatarResponse
Display avatar video response.

**Props:**
- `prompt`: Feedback prompt for avatar
- `onBack`: Back handler

## 🔧 Configuration

Create `.env` file:

```env
VITE_API_URL=http://localhost:8000
VITE_VIDNOZ_ENABLED=false
```

## 📦 Build & Deploy

### Development
```bash
npm run dev
```

### Production Build
```bash
npm run build
# Output: dist/
```

### Preview Build
```bash
npm run preview
```

## 🐳 Docker

```bash
# Build image
docker build -t ai-interviewer-frontend .

# Run container
docker run -p 5173:5173 ai-interviewer-frontend

# With docker-compose
docker-compose up frontend
```

## 🎨 Styling

Uses Tailwind CSS with custom configuration:
- Primary color: `#3B82F6`
- Secondary color: `#10B981`
- Danger color: `#EF4444`

### Add Custom Colors
Edit `tailwind.config.js`:
```javascript
theme: {
  extend: {
    colors: {
      accent: '#your-color',
    }
  }
}
```

## 🔄 API Integration

All API calls go through `InterviewEvaluator.jsx`:

```javascript
const response = await axios.post(`${API_BASE_URL}/evaluate`, {
  role: formData.role,
  question: formData.question,
  answer: formData.answer
})
```

**Base URL:** `http://localhost:8000` (configurable via `.env`)

## 🎬 Voice Integration

### Current Implementation
- Browser MediaRecorder API
- Mock transcription (3-second delay)

### Production Options
1. **Web Speech API**: Browser-native, free
2. **Whisper API**: High accuracy, requires backend
3. **Vidnoz Speech**: Integrated with avatar generation

### Enable Web Speech API
```javascript
const recognition = new webkitSpeechRecognition()
recognition.start()
```

## 📊 UI Features

### Score Display
- Color-coded badges (green/blue/yellow/red)
- Score scale 0-10
- Visual progress bar

### AI Detection
- Probability percentage
- Style classification
- Detailed analysis

### Real-time Notifications
- Toast messages (top-right)
- Success/error states
- Loading indicators

## 🚀 Production Deployment

### AWS S3 + CloudFront
```bash
# Build
npm run build

# Upload to S3
aws s3 sync dist/ s3://your-bucket/
```

### Vercel
```bash
npm install -g vercel
vercel
```

### Netlify
```bash
npm install -g netlify-cli
netlify deploy
```

### Docker
```bash
docker build -t ai-interviewer-frontend .
docker run -p 80:5173 ai-interviewer-frontend
```

## 🔐 Security

- Environment variables for sensitive data
- CORS handled by backend
- Input validation in forms
- XSS protection via React
- HTTPS recommended in production

## 📚 Advanced Customization

### Add Analytics
```bash
npm install react-ga
```

### Add Authentication
```bash
npm install @auth0/auth0-react
```

### Add State Management
```bash
# Already using Zustand internally, extend if needed
npm install zustand
```

## 🧪 Testing

```bash
# Install testing library
npm install @testing-library/react @testing-library/jest-dom vitest

# Run tests
npm test
```

## 🐛 Debugging

### VSCode Debug Configuration
Create `.vscode/launch.json`:
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "type": "chrome",
      "request": "launch",
      "name": "Launch Chrome",
      "url": "http://localhost:5173",
      "webRoot": "${workspaceFolder}/frontend"
    }
  ]
}
```

### React DevTools
Install browser extension for component inspection.

## 📈 Performance Optimization

### Code Splitting
Vite handles this automatically via dynamic imports.

### Image Optimization
Use Lucide React for icons (SVG) - zero image files.

### Lazy Loading
```javascript
const AvatarResponse = React.lazy(() => import('./components/AvatarResponse'))
```

## 🎯 Next Steps

1. **Enable Speech-to-Text**: Implement Web Speech API or Whisper
2. **Add Vidnoz**: Set API credentials for avatar videos
3. **Analytics**: Track user interactions
4. **Authentication**: Protect your evaluation history
5. **Database**: Save evaluations for users

---

**Frontend for AI Interview Evaluator**
