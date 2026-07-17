import torch
import torch.nn as nn
from flask import Flask, render_template, request, jsonify
from transformers import BertTokenizer, BertModel
import os

app = Flask(__name__)

# Configuration
MODEL_NAME = 'bert-base-uncased'
MAX_LENGTH = 256
LABEL_COLUMNS = ['toxic', 'severe_toxic', 'obscene', 'threat', 'insult', 'identity_hate']

# Device setup
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"Using device: {device}")


# Model Definition
class ToxicCommentClassifier(nn.Module):
    def __init__(self, model_name, num_labels, dropout_rate=0.3):
        super(ToxicCommentClassifier, self).__init__()
        self.bert = BertModel.from_pretrained(model_name)
        self.dropout = nn.Dropout(dropout_rate)
        self.classifier = nn.Linear(self.bert.config.hidden_size, num_labels)
    
    def forward(self, input_ids, attention_mask):
        outputs = self.bert(
            input_ids=input_ids,
            attention_mask=attention_mask
        )
        pooled_output = outputs.pooler_output
        pooled_output = self.dropout(pooled_output)
        logits = self.classifier(pooled_output)
        return logits


# Load model and tokenizer
print("Loading tokenizer...")
tokenizer = BertTokenizer.from_pretrained(MODEL_NAME)

print("Loading model...")
model = ToxicCommentClassifier(MODEL_NAME, len(LABEL_COLUMNS))

# Load trained weights
model_path = 'best_toxic_classifier.pth'
if os.path.exists(model_path):
    model.load_state_dict(torch.load(model_path, map_location=device, weights_only=False))
    print(f"Loaded model weights from {model_path}")
elif os.path.exists('toxic_classifier_complete.pth'):
    checkpoint = torch.load('toxic_classifier_complete.pth', map_location=device, weights_only=False)
    model.load_state_dict(checkpoint['model_state_dict'])
    print("Loaded model weights from toxic_classifier_complete.pth")
else:
    print("WARNING: No trained model weights found! Using untrained model.")

model.to(device)
model.eval()
print("Model loaded successfully!")


def predict_toxicity(text):
    """Predict toxicity scores for a given text"""
    # Tokenize
    encoding = tokenizer.encode_plus(
        text,
        add_special_tokens=True,
        max_length=MAX_LENGTH,
        padding='max_length',
        truncation=True,
        return_attention_mask=True,
        return_tensors='pt'
    )
    
    input_ids = encoding['input_ids'].to(device)
    attention_mask = encoding['attention_mask'].to(device)
    
    # Predict
    with torch.no_grad():
        outputs = model(input_ids, attention_mask)
        probabilities = torch.sigmoid(outputs).cpu().numpy()[0]
    
    # Build response
    scores = {label: float(prob) for label, prob in zip(LABEL_COLUMNS, probabilities)}
    detected_categories = [label for label, prob in scores.items() if prob > 0.5]
    highest_category = max(scores, key=scores.get)
    highest_score = scores[highest_category]
    is_toxic = len(detected_categories) > 0
    
    return {
        'scores': scores,
        'is_toxic': is_toxic,
        'detected_categories': detected_categories,
        'highest_category': highest_category,
        'highest_score': highest_score,
        'verdict': 'TOXIC' if is_toxic else 'CLEAN'
    }


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'error': 'No text provided'}), 400
        
        text = data['text'].strip()
        
        if not text:
            return jsonify({'error': 'Empty text provided'}), 400
        
        if len(text) > 5000:
            return jsonify({'error': 'Text too long. Maximum 5000 characters.'}), 400
        
        # Get predictions
        predictions = predict_toxicity(text)
        
        return jsonify({
            'success': True,
            'predictions': predictions
        })
    
    except Exception as e:
        print(f"Error during prediction: {str(e)}")
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500


@app.route('/health')
def health():
    return jsonify({
        'status': 'healthy',
        'model': MODEL_NAME,
        'device': str(device),
        'categories': LABEL_COLUMNS
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
