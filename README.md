<div align="center">

# 🛡️ ToxiScan

### AI-Powered Toxic Comment Detection using BERT

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)](https://pytorch.org/)
[![BERT](https://img.shields.io/badge/BERT-base--uncased-green.svg)](https://huggingface.co/bert-base-uncased)
[![Flask](https://img.shields.io/badge/Flask-3.0+-black.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

<img src="static/logo.png" alt="ToxiScan Logo" width="200"/>

**Detect and classify toxic content with state-of-the-art deep learning**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [API](#-api-documentation) • [Model](#-model-architecture)

---

</div>

## 🌟 Features

- 🎯 **Multi-Label Classification** - Detects 6 types of toxicity simultaneously
- 🧠 **BERT-Powered** - Uses transformer-based architecture for context understanding
- ⚡ **Real-time Analysis** - Fast inference with optimized model
- 🎨 **Beautiful UI** - Modern, responsive web interface with glassmorphism design
- 🐳 **Docker Ready** - Easy deployment with containerization
- 📊 **Detailed Insights** - Category breakdown with confidence scores
- 🔧 **Production Ready** - Built with Flask and Gunicorn for scalability

## 🏷️ Toxicity Categories

ToxiScan classifies comments into **6 distinct categories**:

| Category | Description | Example |
|----------|-------------|---------|
| **🔴 Toxic** | General toxicity - rude, disrespectful | *"You are stupid"* |
| **⚠️ Severe Toxic** | Extremely hateful or aggressive | *"I will harm you"* |
| **🚫 Obscene** | Vulgar or profane language | *Contains explicit words* |
| **💀 Threat** | Threats of violence or harm | *"Watch your back"* |
| **😡 Insult** | Insulting or demeaning content | *"You're worthless"* |
| **👤 Identity Hate** | Attacks based on identity | *Discriminatory remarks* |

## 🚀 Tech Stack

### Machine Learning
- **PyTorch** - Deep learning framework
- **Transformers** - Hugging Face BERT implementation
- **Scikit-learn** - Metrics and evaluation

### Backend
- **Flask** - Web framework
- **Gunicorn** - WSGI HTTP server

### Frontend
- **Tailwind CSS** - Modern styling
- **Vanilla JavaScript** - Interactive UI

### Dataset
- **Jigsaw Toxic Comment** - ~160K labeled comments from Wikipedia

## 📦 Installation

### Prerequisites
```bash
Python 3.10+
CUDA (optional, for GPU acceleration)
```

### Clone Repository
```bash
git clone https://github.com/yourusername/toxiscan.git
cd toxiscan
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

### Download Dataset
Place `jigsaw-toxic-comment-train.csv` in the project root directory.

## 🎓 Training the Model

1. **Open the Jupyter Notebook**
```bash
jupyter notebook toxic_comment_classifier.ipynb
```

2. **Run all cells** to:
   - Load and explore the dataset
   - Preprocess data
   - Train BERT model (3 epochs, ~2-3 hours on GPU)
   - Evaluate performance
   - Save trained model as `best_toxic_classifier.pth`

3. **Monitor Training**
   - Training AUC: ~0.98
   - Validation AUC: ~0.96
   - Check loss curves and metrics

## 🎮 Usage

### Run Flask App
```bash
python app.py
```

Access the application at **http://localhost:5000**

### Using the Web Interface

1. **Enter Comment** - Type or paste text in the input field
2. **Analyze** - Click "Analyze Content" button
3. **View Results** - See toxicity scores for all 6 categories
4. **Interpret** - Check verdict (TOXIC/CLEAN) and highest category

### Quick Test Examples
The UI includes 4 pre-loaded examples:
- 🔴 Toxic comment
- 🟢 Positive message
- 🔵 Neutral statement
- 🟠 Rude comment

## 🐳 Docker Deployment

### Build Image
```bash
docker build -t toxiscan:latest .
```

### Run Container
```bash
docker run -d -p 5000:5000 --name toxiscan toxiscan:latest
```

### Docker Compose (Optional)
```yaml
version: '3.8'
services:
  toxiscan:
    build: .
    ports:
      - "5000:5000"
    restart: unless-stopped
```

## 📡 API Documentation

### Predict Endpoint

**POST** `/predict`

#### Request
```json
{
  "text": "Your comment here"
}
```

#### Response
```json
{
  "success": true,
  "predictions": {
    "scores": {
      "toxic": 0.8234,
      "severe_toxic": 0.1234,
      "obscene": 0.6789,
      "threat": 0.0456,
      "insult": 0.7890,
      "identity_hate": 0.0234
    },
    "is_toxic": true,
    "detected_categories": ["toxic", "obscene", "insult"],
    "highest_category": "toxic",
    "highest_score": 0.8234,
    "verdict": "TOXIC"
  }
}
```

#### Error Response
```json
{
  "error": "Error message here"
}
```

### Health Check

**GET** `/health`

#### Response
```json
{
  "status": "healthy",
  "model": "bert-base-uncased",
  "device": "cuda",
  "categories": ["toxic", "severe_toxic", "obscene", "threat", "insult", "identity_hate"]
}
```

## 🧠 Model Architecture

### Base Model
- **BERT-base-uncased** (110M parameters)
- Pre-trained on Wikipedia and BookCorpus
- 12 transformer layers, 768 hidden size

### Custom Classifier Head
```
BERT Encoder (768)
    ↓
Dropout (0.3)
    ↓
Linear Layer (768 → 6)
    ↓
Sigmoid Activation
```

### Training Configuration
- **Optimizer**: AdamW (lr=2e-5, weight_decay=0.01)
- **Loss**: BCEWithLogitsLoss with class weights
- **Scheduler**: Linear warmup (10% steps)
- **Batch Size**: 16
- **Max Length**: 256 tokens
- **Epochs**: 3

### Performance Metrics
| Metric | Score |
|--------|-------|
| **Mean AUC** | 0.96 |
| **Toxic AUC** | 0.98 |
| **Severe Toxic AUC** | 0.99 |
| **Obscene AUC** | 0.99 |
| **Threat AUC** | 0.98 |
| **Insult AUC** | 0.98 |
| **Identity Hate AUC** | 0.98 |

## 📊 Dataset Information

### Jigsaw Toxic Comment Dataset
- **Source**: Kaggle / Civil Comments
- **Total Comments**: ~160,000
- **Labels**: Multi-label (6 binary classes)
- **Class Distribution**:
  - Toxic: 9.57%
  - Severe Toxic: 0.88%
  - Obscene: 5.43%
  - Threat: 0.31%
  - Insult: 5.06%
  - Identity Hate: 0.95%

### Handling Class Imbalance
- **Positive class weights** applied to rare categories
- Weighted BCEWithLogitsLoss
- Evaluation using ROC-AUC (robust to imbalance)

## 🎨 UI Features

- **Glassmorphism Design** - Modern, elegant interface
- **Gradient Animations** - Smooth, cinematic effects
- **Real-time Character Counter** - Input feedback
- **Progress Bars** - Visual category scores
- **Color-coded Results** - Easy interpretation
  - 🔴 Red: High toxicity (>60%)
  - 🟡 Yellow: Medium (40-60%)
  - 🟢 Green: Low (<40%)
- **Responsive Layout** - Mobile-friendly
- **Dark Theme** - Eye-friendly design

## 🔧 Configuration

### Environment Variables
```bash
FLASK_ENV=production
MODEL_PATH=best_toxic_classifier.pth
MAX_TEXT_LENGTH=5000
DEVICE=cuda  # or cpu
```

### Model Parameters (Tunable)
```python
MAX_LENGTH = 256        # Token limit
BATCH_SIZE = 16         # Training batch size
EPOCHS = 3              # Training epochs
LEARNING_RATE = 2e-5    # Optimizer learning rate
DROPOUT_RATE = 0.3      # Classifier dropout
THRESHOLD = 0.5         # Classification threshold
```

## 📝 Project Structure

```
ToxiScan New Model/
├── 📄 app.py                           # Flask application
├── 📓 toxic_comment_classifier.ipynb   # Training notebook
├── 💾 best_toxic_classifier.pth        # Trained model weights
├── 💾 toxic_classifier_complete.pth    # Full checkpoint
├── 📊 jigsaw-toxic-comment-train.csv   # Dataset
├── 📋 requirements.txt                 # Python dependencies
├── 🐳 Dockerfile                       # Docker configuration
├── 📖 README.md                        # Documentation
├── templates/
│   └── 🎨 index.html                   # Web interface
└── static/
    └── 🖼️ logo.png                      # Logo image
```

## 🚦 Getting Started - Quick Guide

1. **Clone & Setup**
   ```bash
   git clone <repo-url>
   cd "ToxiScan New Model"
   pip install -r requirements.txt
   ```

2. **Train Model**
   ```bash
   jupyter notebook toxic_comment_classifier.ipynb
   # Run all cells
   ```

3. **Run Application**
   ```bash
   python app.py
   ```

4. **Open Browser**
   ```
   http://localhost:5000
   ```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

<table>
  <tr>
    <td align="center">
      <a href="https://www.linkedin.com/in/Tushar-Surti/">
        <img src="https://img.shields.io/badge/LinkedIn-Tushar%20Surti-blue?style=for-the-badge&logo=linkedin" alt="Tushar Surti"/>
      </a>
      <br />
      <b>Tushar Surti</b>
    </td>
    <td align="center">
      <a href="https://neel-portfolio-nu.vercel.app/">
        <img src="https://img.shields.io/badge/Portfolio-Neel%20Shah-green?style=for-the-badge&logo=vercel" alt="Neel Shah"/>
      </a>
      <br />
      <b>Neel Shah</b>
    </td>
    <td align="center">
      <a href="https://www.linkedin.com/">
        <img src="https://img.shields.io/badge/LinkedIn-Sumant%20Patil-blue?style=for-the-badge&logo=linkedin" alt="Sumant Patil"/>
      </a>
      <br />
      <b>Sumant Patil</b>
    </td>
  </tr>
</table>

## 🙏 Acknowledgments

- [Jigsaw/Conversation AI](https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge) for the dataset
- [Hugging Face](https://huggingface.co/) for BERT implementation
- [Google Research](https://github.com/google-research/bert) for BERT architecture
- Community contributors and testers

## 📧 Support

For support, questions, or feedback:
- 📫 Open an issue on GitHub
- 💬 Contact the authors via LinkedIn
- 🌟 Star the repository if you find it helpful!

---

<div align="center">

**Made with ❤️ and 🧠 by the ToxiScan Team**

[![Star on GitHub](https://img.shields.io/github/stars/yourusername/toxiscan.svg?style=social)](https://github.com/yourusername/toxiscan)
[![Follow on GitHub](https://img.shields.io/github/followers/yourusername.svg?style=social&label=Follow)](https://github.com/yourusername)

</div>
