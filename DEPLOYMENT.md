# 🚀 Deployment Guide

Complete guide for deploying AI Interview Evaluator to various platforms.

## Table of Contents

1. [Local Development](#local-development)
2. [Docker](#docker)
3. [AWS](#aws)
4. [Google Cloud](#google-cloud)
5. [Azure](#azure)
6. [Heroku](#heroku)
7. [Railway](#railway)
8. [Production Checklist](#production-checklist)

---

## Local Development

### Prerequisites

- Python 3.11+
- Node.js 18+
- Git

### Setup

```bash
# Clone repository
git clone <repository-url>
cd ai-interviewer

# Run setup script
./setup.sh          # Linux/Mac
setup.bat          # Windows
```

### Manual Setup

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Access: http://localhost:5173

---

## Docker

### Docker Compose (Recommended)

```bash
# Build and run
docker-compose up --build

# Run in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

### Docker Build Individual Services

**Backend:**
```bash
cd backend
docker build -t ai-interviewer-backend .
docker run -p 8000:8000 --env-file .env ai-interviewer-backend
```

**Frontend:**
```bash
cd frontend
docker build -t ai-interviewer-frontend .
docker run -p 5173:5173 ai-interviewer-frontend
```

---

## AWS

### Option 1: EC2 + Docker

1. **Create EC2 Instance**
   - AMI: Ubuntu 22.04 LTS
   - Instance Type: t3.medium (minimum)
   - Security Groups: Allow ports 80, 443, 8000, 5173

2. **SSH into Instance**
   ```bash
   ssh -i your-key.pem ec2-user@your-instance-ip
   ```

3. **Install Docker**
   ```bash
   curl -fsSL https://get.docker.com -o get-docker.sh
   sudo sh get-docker.sh
   sudo usermod -aG docker $USER
   ```

4. **Deploy Application**
   ```bash
   git clone <repository-url>
   cd ai-interviewer
   docker-compose up -d
   ```

5. **Setup Nginx Reverse Proxy**
   ```bash
   sudo apt install nginx -y
   sudo nano /etc/nginx/sites-available/default
   ```
   
   Add:
   ```nginx
   upstream backend {
       server localhost:8000;
   }
   
   upstream frontend {
       server localhost:5173;
   }
   
   server {
       listen 80;
       server_name your-domain.com;
       
       location /api/ {
           proxy_pass http://backend/;
       }
       
       location / {
           proxy_pass http://frontend/;
       }
   }
   ```
   
   ```bash
   sudo systemctl restart nginx
   ```

### Option 2: ECS (Elastic Container Service)

1. **Create ECR Repositories**
   ```bash
   aws ecr create-repository --repository-name ai-interviewer-backend
   aws ecr create-repository --repository-name ai-interviewer-frontend
   ```

2. **Push Images**
   ```bash
   aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <your-account-id>.dkr.ecr.us-east-1.amazonaws.com
   
   docker build -t ai-interviewer-backend:latest backend/
   docker tag ai-interviewer-backend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/ai-interviewer-backend:latest
   docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/ai-interviewer-backend:latest
   ```

3. **Create ECS Cluster**
   - Type: EC2 or Fargate
   - Add task definitions
   - Create service

### Option 3: Lambda (Serverless)

Limited usefulness for this project due to:
- Long-running ML model initialization
- WebSocket requirements for updates
- Persistent connections

**Consider instead:** Fargate for better performance

---

## Google Cloud

### Option 1: Cloud Run (Containers)

**Backend:**
```bash
cd backend

# Create .env.production
echo "API_PORT=8080" > .env.production

# Deploy
gcloud run deploy ai-interviewer-backend \
  --source . \
  --platform managed \
  --region us-central1 \
  --memory 2Gi \
  --timeout 3600 \
  --set-env-vars "$(cat .env.production | tr '\n' ',')"
```

**Frontend:**
```bash
cd frontend

# Build
npm run build

# Deploy to Cloud Storage
gsutil -m cp -r dist/* gs://your-bucket/

# Create Cloud CDN
gcloud compute backend-buckets create ai-interviewer \
  --gcs-bucket-name=your-bucket
```

### Option 2: Compute Engine

Similar to AWS EC2:
1. Create VM instance
2. Install Docker
3. Deploy with docker-compose

```bash
gcloud compute instances create ai-interviewer \
  --image-family=ubuntu-2204-lts \
  --image-project=ubuntu-os-cloud \
  --machine-type=e2-medium \
  --zone=us-central1-a
```

---

## Azure

### Option 1: App Service (Containers)

```bash
# Create resource group
az group create --name ai-interviewer --location eastus

# Create container registry
az acr create --resource-group ai-interviewer \
  --name aiinterviewer \
  --sku Basic

# Push images
az acr build --registry aiinterviewer --image backend:latest backend/
az acr build --registry aiinterviewer --image frontend:latest frontend/

# Create App Service
az appservice plan create --name ai-interviewer-plan \
  --resource-group ai-interviewer \
  --sku B2 \
  --is-linux

az webapp create --resource-group ai-interviewer \
  --plan ai-interviewer-plan \
  --name ai-interviewer-backend \
  --deployment-container-image-name aiinterviewer.azurecr.io/backend:latest
```

### Option 2: AKS (Kubernetes)

```bash
# Create AKS cluster
az aks create --resource-group ai-interviewer \
  --name ai-interviewer-cluster \
  --node-count 3 \
  --vm-set-type VirtualMachineScaleSets

# Get credentials
az aks get-credentials --resource-group ai-interviewer \
  --name ai-interviewer-cluster

# Deploy
kubectl apply -f kubernetes/deployment.yaml
```

---

## Heroku

**Note:** Heroku free tier sunset. Use Render or Railway instead.

---

## Railway

Simple and modern deployment platform.

1. **Push to GitHub**
   ```bash
   git push origin main
   ```

2. **Connect on Railway**
   - Go to [Railway.app](https://railway.app)
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Authorize GitHub
   - Select this repository

3. **Configure Services**
   
   **Backend:**
   - `Dockerfile.backend`
   - Port: 8000
   - Environment: Copy from `.env.example`
   
   **Frontend:**
   - `Dockerfile.frontend`
   - Port: 5173
   - Environment: Copy from `.env.example`

4. **Add Database (Optional)**
   - Add PostgreSQL service
   - Link to backend service

5. **Domain**
   - Railway assigns auto domain
   - Add custom domain in settings

---

## Render

Another serverless option.

1. Create account on [Render.com](https://render.com)

2. **Deploy Backend**
   ```bash
   # New Web Service
   - Name: ai-interviewer-backend
   - Runtime: Python 3.11
   - Build command: pip install -r requirements.txt
   - Start command: uvicorn main:app --host 0.0.0.0 --port 8000
   - Environment: Copy from .env.example
   ```

3. **Deploy Frontend**
   ```bash
   # New Static Site
   - Name: ai-interviewer-frontend
   - Build command: npm install && npm run build
   - Publish directory: dist
   ```

---

## Production Checklist

### Security

- [ ] Use HTTPS/TLS everywhere
- [ ] Update `.env` with production secrets
- [ ] Disable debug mode
- [ ] Set CORS origins correctly
- [ ] Configure firewall rules
- [ ] Use strong API keys
- [ ] Implement rate limiting
- [ ] Setup web application firewall (WAF)

### Performance

- [ ] Enable gzip compression
- [ ] Configure caching headers
- [ ] Use CDN for static files
- [ ] Implement database connection pooling
- [ ] Setup monitoring and alerts
- [ ] Configure auto-scaling

### Monitoring

- [ ] Setup error tracking (Sentry)
- [ ] Configure logging (CloudWatch, Stackdriver)
- [ ] Setup uptime monitoring
- [ ] Configure performance monitoring
- [ ] Setup alerts for errors/downtime

### Maintenance

- [ ] Configure automated backups
- [ ] Setup CI/CD pipeline
- [ ] Document deployment process
- [ ] Create runbooks for incidents
- [ ] Regular security updates
- [ ] Dependency updates

### Scalability

- [ ] Use load balancing
- [ ] Setup horizontal auto-scaling
- [ ] Use managed databases
- [ ] Cache frequently accessed data
- [ ] Consider API rate limiting

---

## Environment Variables

### Backend Production

```env
# Server
API_HOST=0.0.0.0
API_PORT=8000

# Security
DEBUG=false
SECRET_KEY=your-secret-key

# ML
SEMANTIC_MODEL=all-MiniLM-L6-v2
AI_DETECTOR_THRESHOLD=0.6

# Vidnoz
VIDNOZ_API_KEY=prod_api_key
VIDNOZ_AVATAR_ID=prod_avatar_id

# Database
DATABASE_URL=postgresql://user:pass@host/db

# Monitoring
SENTRY_DSN=your-sentry-dsn
```

### Frontend Production

```env
VITE_API_URL=https://api.yourdomain.com
VITE_VIDNOZ_ENABLED=true
```

---

## SSL/TLS Certificates

### Using Let's Encrypt

```bash
# Using Certbot with Nginx
sudo certbot certonly --nginx -d yourdomain.com

# Auto-renewal
sudo systemctl enable certbot.timer
```

### Using Managed Certificates

- AWS Certificate Manager
- Google Cloud Certificate Manager
- Azure Managed Certificates

---

## Database Setup

### PostgreSQL

```bash
# Local
docker run -d --name postgres \
  -e POSTGRES_PASSWORD=password \
  -e POSTGRES_DB=ai_interviewer \
  -p 5432:5432 \
  postgres:15

# Connection string
DATABASE_URL=postgresql://postgres:password@localhost/ai_interviewer
```

### Managed Services

- AWS RDS
- Google Cloud SQL
- Azure Database for PostgreSQL
- Supabase (PostgreSQL hosted)

---

## Domain & DNS

1. Buy domain (Namecheap, GoDaddy, etc.)
2. Point DNS to your deployment:
   - Render → Custom domain records
   - Railway → Add domain
   - EC2 → Elastic IP + Route53
3. Setup SSL certificate
4. Verify DNS propagation

---

## Troubleshooting

### Port Already in Use
```bash
lsof -i :8000  # Find process
kill <PID>     # Kill process
```

### Container Won't Start
```bash
docker logs container_id  # View logs
docker inspect container_id  # Check config
```

### ML Models Not Loading
```bash
# Pre-download models in Dockerfile
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"
```

---

## Cost Estimation

**Monthly estimates (as of 2024):**

- AWS EC2 (t3.medium): $30
- Google Cloud Run: $10 (free tier)
- Render: $12
- Railway: $10 (pay-as-you-go)
- Azure App Service: $15
- Database: $15-50

**Recommended for starting:** Railway or Render ($20-30/month)

---

**Happy deploying! 🚀**
