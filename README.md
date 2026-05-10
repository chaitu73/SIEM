# Unified Threat Intelligence & AI-SIEM Platform

A real-time Security Information and Event Management (SIEM) system with AI-powered threat analysis and visual graph correlations.

## Features
- **Real-time Log Collection**: FastAPI-based receiver for firewall and system logs.
- **Threat Fusion Engine**: Detects Brute Force, DoS, and Web attacks.
- **AI Security Analyst**: Local LLM (Ollama) powered incident analysis.
- **Visual Correlations**: Network graph visualization of threats and IOCs.
- **Live Dashboard**: Interactive Streamlit UI for SOC monitoring.

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/<your-username>/fusion_System.git
   cd fusion_System
   ```

2. **Set up a Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Ollama (Optional for AI features)**:
   - Download from [ollama.com](https://ollama.com)
   - Pull the Llama3 model: `ollama pull llama3`

## Running the Platform

### 1. Start the Log Receiver (Backend)
The backend collects logs from various sources.
```bash
python log_receiver.py
```
*Runs on `http://localhost:8000`*

### 2. Start the Dashboard (Frontend)
The dashboard provides the visual interface for monitoring.
```bash
streamlit run dashboard.py
```
*Runs on `http://localhost:8501`*

### 3. Simulate Attacks (Testing)
To see the system in action, you can use the attack simulator or send manual logs.
```bash
# Example: Send a manual log via curl
curl -X POST "http://localhost:8000/api/log" -d "event_type=login&username=admin&status=failed"
```

## GitHub Upload Instructions

1. **Initialize Git (if not already)**:
   ```bash
   git init
   ```
2. **Add Files**:
   ```bash
   git add .
   ```
3. **Commit**:
   ```bash
   git commit -m "Initial commit: SIEM Fusion System"
   ```
4. **Create a repository on GitHub** and push:
   ```bash
   git remote add origin https://github.com/<your-username>/fusion_System.git
   git branch -M main
   git push -u origin main
   ```

---
Developed for Unified Threat Intelligence & AI-SIEM Fusion.
