# 🚀 Deployment Guide - Sustainable AI Model Optimizer

## 📦 Deployment Options

### Option 1: Local Development (Recommended untuk Testing)

```bash
# Clone/download project
cd sustainable-ai-optimizer

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run locally
streamlit run app.py

# Access at http://localhost:8501
```

**Pros**:
- ✅ Full control
- ✅ Fast iteration
- ✅ No deployment cost
- ✅ Privacy (data stays local)

**Cons**:
- ❌ Not accessible remotely
- ❌ Requires Python setup
- ❌ Single user only

---

### Option 2: Streamlit Community Cloud (Free Hosting)

**Step 1: Prepare Repository**
```bash
# Ensure all files are ready
git init
git add .
git commit -m "Initial commit"

# Push to GitHub (private repo recommended)
git remote add origin https://github.com/yourusername/sustainable-ai-optimizer.git
git push -u origin main
```

**Step 2: Deploy to Streamlit Cloud**
1. Go to https://streamlit.io/cloud
2. Sign in with GitHub
3. Click "New app"
4. Select your repository
5. Set:
   - Main file: `app.py`
   - Python version: 3.10+
6. Click "Deploy"

**Step 3: Configure Secrets (if needed)**
```toml
# .streamlit/secrets.toml (for API keys, etc.)
# Do NOT commit this file!

[credentials]
api_key = "your-api-key"
```

**Pros**:
- ✅ Free hosting (for public repos)
- ✅ Auto-deploy on git push
- ✅ HTTPS included
- ✅ Easy sharing

**Cons**:
- ❌ Public by default
- ❌ Resource limits
- ❌ Cold start delays
- ❌ No custom domain (free tier)

**URL**: `https://yourusername-sustainable-ai-optimizer.streamlit.app`

---

### Option 3: Docker Container (Production Ready)

**Step 1: Create Dockerfile**
```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app files
COPY . .

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health || exit 1

# Run app
ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

**Step 2: Build & Run**
```bash
# Build image
docker build -t sustainable-ai-optimizer .

# Run container
docker run -p 8501:8501 sustainable-ai-optimizer

# Access at http://localhost:8501
```

**Step 3: Docker Compose (Optional)**
```yaml
# docker-compose.yml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8501:8501"
    environment:
      - PYTHONUNBUFFERED=1
    volumes:
      - ./data:/app/data
    restart: unless-stopped
```

```bash
# Run with docker-compose
docker-compose up -d
```

**Pros**:
- ✅ Consistent environment
- ✅ Easy scaling
- ✅ Production-grade
- ✅ Portable

**Cons**:
- ❌ Requires Docker knowledge
- ❌ Resource overhead
- ❌ Complex setup

---

### Option 4: Cloud Platform (AWS/GCP/Azure)

#### AWS Deployment (EC2 + Load Balancer)

**Step 1: Launch EC2 Instance**
```bash
# Amazon Linux 2 or Ubuntu 20.04+
# Instance type: t3.medium (2 vCPU, 4 GB RAM)

# SSH into instance
ssh -i your-key.pem ec2-user@your-ip

# Install Docker
sudo yum update -y
sudo yum install docker -y
sudo service docker start
sudo usermod -a -G docker ec2-user

# Install docker-compose
sudo curl -L "https://github.com/docker/compose/releases/download/1.29.2/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

**Step 2: Deploy Application**
```bash
# Clone repository
git clone https://github.com/yourusername/sustainable-ai-optimizer.git
cd sustainable-ai-optimizer

# Run with docker-compose
docker-compose up -d

# Check logs
docker-compose logs -f
```

**Step 3: Configure Security Group**
- Allow inbound: Port 8501 (or 80/443 with reverse proxy)
- Source: 0.0.0.0/0 (or restrict to your IP)

**Step 4: Setup HTTPS (Optional)**
```bash
# Install Nginx
sudo yum install nginx -y

# Configure as reverse proxy
sudo nano /etc/nginx/conf.d/streamlit.conf
```

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

```bash
# Install Certbot for SSL
sudo yum install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com

# Restart Nginx
sudo systemctl restart nginx
```

**Pros**:
- ✅ Full control
- ✅ Custom domain
- ✅ HTTPS
- ✅ Scalable

**Cons**:
- ❌ Cost (~$20-50/month)
- ❌ Complex setup
- ❌ Maintenance required

---

### Option 5: Heroku (Quick Deploy)

**Step 1: Create Heroku Files**

```
# Procfile
web: sh setup.sh && streamlit run app.py
```

```bash
# setup.sh
mkdir -p ~/.streamlit/

echo "\
[server]\n\
headless = true\n\
port = $PORT\n\
enableCORS = false\n\
\n\
" > ~/.streamlit/config.toml
```

**Step 2: Deploy**
```bash
# Install Heroku CLI
brew install heroku/brew/heroku  # Mac
# or download from https://devcenter.heroku.com/articles/heroku-cli

# Login
heroku login

# Create app
heroku create your-app-name

# Deploy
git push heroku main

# Open app
heroku open
```

**Pros**:
- ✅ Simple deployment
- ✅ Free tier available
- ✅ Auto-scaling
- ✅ HTTPS included

**Cons**:
- ❌ Cold starts (free tier)
- ❌ Resource limits
- ❌ Cost (paid tiers)

---

## 🔒 Security Best Practices

### 1. Environment Variables
```python
# Don't hardcode secrets!
# Use environment variables or Streamlit secrets

import os
import streamlit as st

# Method 1: Environment variables
api_key = os.getenv('API_KEY')

# Method 2: Streamlit secrets
api_key = st.secrets.get('api_key')
```

### 2. HTTPS Only
- Always use HTTPS in production
- Use Let's Encrypt for free SSL certificates
- Redirect HTTP to HTTPS

### 3. Rate Limiting
```python
# Add rate limiting for API endpoints
from streamlit_extras.stateful_button import button

if button("Analyze", key="analyze_btn"):
    # Rate limit check
    last_request = st.session_state.get('last_request_time', 0)
    if time.time() - last_request < 5:  # 5 seconds cooldown
        st.warning("Please wait before submitting again")
    else:
        # Process request
        st.session_state.last_request_time = time.time()
```

### 4. Input Validation
```python
# Validate all user inputs
def validate_params(params):
    if params < 1 or params > 10000:
        raise ValueError("Parameters must be between 1 and 10000")
    return params
```

### 5. File Upload Security
```python
# Limit file sizes
MAX_FILE_SIZE = 200 * 1024 * 1024  # 200 MB

# Validate file types
ALLOWED_EXTENSIONS = {'.pth', '.h5', '.pkl', '.onnx'}

def validate_file(uploaded_file):
    if uploaded_file.size > MAX_FILE_SIZE:
        raise ValueError("File too large")
    
    ext = Path(uploaded_file.name).suffix
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError("Invalid file type")
```

---

## 📊 Monitoring & Analytics

### 1. Application Monitoring
```python
# Add logging
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Log important events
logger.info(f"Analysis started by {user_name}")
logger.info(f"Energy saving achieved: {energy_saving:.2f}%")
```

### 2. Error Tracking (Sentry)
```bash
pip install sentry-sdk
```

```python
import sentry_sdk

sentry_sdk.init(
    dsn="your-sentry-dsn",
    traces_sample_rate=1.0,
)
```

### 3. Usage Analytics (Google Analytics)
```python
# Add to app.py
import streamlit.components.v1 as components

# Google Analytics tracking
ga_code = """
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_TRACKING_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_TRACKING_ID');
</script>
"""
components.html(ga_code, height=0)
```

---

## 🔄 CI/CD Pipeline (GitHub Actions)

```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.10'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        pytest tests/
    
    - name: Deploy to Streamlit Cloud
      run: |
        # Auto-deploy via webhook or Streamlit CLI
        streamlit deploy
```

---

## 📈 Scaling Strategies

### Horizontal Scaling
```yaml
# docker-compose.yml (multiple instances)
version: '3.8'

services:
  app1:
    build: .
    ports:
      - "8501:8501"
  
  app2:
    build: .
    ports:
      - "8502:8501"
  
  nginx:
    image: nginx:latest
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
```

### Load Balancing (Nginx)
```nginx
upstream streamlit_backend {
    least_conn;
    server app1:8501;
    server app2:8501;
}

server {
    listen 80;
    
    location / {
        proxy_pass http://streamlit_backend;
    }
}
```

---

## 💰 Cost Estimation

### Cloud Hosting Costs (Monthly)

| Option | Cost | Users | Features |
|--------|------|-------|----------|
| Streamlit Cloud (Free) | $0 | 1-100 | Basic, Public |
| Heroku Hobby | $7 | 100-1k | HTTPS, Custom domain |
| AWS t3.medium | $30 | 1k-10k | Full control |
| AWS t3.large | $60 | 10k-50k | High performance |
| Kubernetes Cluster | $100+ | 50k+ | Enterprise |

---

## ✅ Deployment Checklist

- [ ] All dependencies installed
- [ ] Environment variables configured
- [ ] Secrets properly secured
- [ ] HTTPS enabled (production)
- [ ] Error tracking setup
- [ ] Monitoring configured
- [ ] Backups automated
- [ ] Documentation updated
- [ ] Security audit completed
- [ ] Performance tested
- [ ] Load testing done
- [ ] CI/CD pipeline ready

---

## 🆘 Troubleshooting

### Problem: App won't start
```bash
# Check logs
streamlit run app.py --logger.level debug

# Or with Docker
docker logs <container-id>
```

### Problem: Out of memory
```python
# Increase memory limit
# Add to .streamlit/config.toml
[server]
maxUploadSize = 200
maxMessageSize = 200
```

### Problem: Slow performance
```python
# Add caching
@st.cache_data
def expensive_computation(data):
    # Your code
    return result
```

---

## 📞 Support

For deployment issues:
- Email: aryhharyanto@proton.me
- Subject: [Deployment Help] Your Issue

---

**Happy Deploying! 🚀**
