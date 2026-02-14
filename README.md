# SMS Spam Detection App

A machine learning-powered web application that classifies SMS messages as spam or legitimate (ham) using natural language processing techniques.

## 🚀 Features

- **Real-time SMS Classification**: Enter any SMS message and get instant prediction
- **NLP Preprocessing**: Advanced text preprocessing using NLTK including tokenization, stemming, and stopword removal
- **Machine Learning Model**: Pre-trained model using vectorization techniques for accurate spam detection
- **Streamlit Interface**: Clean and intuitive web interface for easy use

## 📋 Prerequisites

Before running this application, make sure you have the following installed:

- Python 3.7+
- pip (Python package manager)

## 🛠️ Installation

1. **Clone or download the project files** to your local machine

2. **Install required dependencies**:
   ```bash
   pip install streamlit nltk scikit-learn
   ```

3. **Download NLTK data** (required for text preprocessing):
   ```python
   import nltk
   nltk.download('punkt')
   nltk.download('stopwords')
   ```

## 📁 Project Structure

```
├── display.py          # Main Streamlit application
├── spam_model.pkl      # Pre-trained machine learning model
├── vectorizer.pkl      # Pre-trained text vectorizer
└── README.md          # Project documentation
```

## 🏃‍♂️ Running the Application

1. **Navigate to the project directory**:
   ```bash
   cd path/to/your/project
   ```

2. **Run the Streamlit app**:
   ```bash
   streamlit run display.py
   ```

3. **Open your browser** and go to the URL displayed in the terminal (usually `http://localhost:8501`)

## 🔧 How It Works

### Text Preprocessing Pipeline:
1. **Lowercasing**: Convert all text to lowercase
2. **Tokenization**: Break text into individual words using NLTK
3. **Alphanumeric Filtering**: Keep only alphanumeric tokens
4. **Stopword Removal**: Remove common English stopwords
5. **Stemming**: Reduce words to their root form using Porter Stemmer

### Prediction Process:
1. User enters SMS message in the text input
2. Message goes through the preprocessing pipeline
3. Preprocessed text is vectorized using the trained vectorizer
4. Machine learning model predicts whether it's spam (1) or ham (0)
5. Result is displayed to the user

## 📊 Model Details

- **Algorithm**: The model uses a machine learning classifier (SVM)
- **Vectorizer**: Text is converted to numerical features using techniques like Count Vectorization
- **Training Data**: Model was trained on SMS spam datasets containing both spam and legitimate messages

## 🤝 Usage

1. Launch the application using the commands above
2. Enter your SMS message in the text input field
3. Click the "Predict" button
4. View the result - either "Spam" or "Not Spam"

## 📝 Dependencies

- `streamlit` - Web application framework
- `nltk` - Natural Language Toolkit for text processing
- `scikit-learn` - Machine learning library (used for model and vectorizer)
- `pickle` - Python serialization (for loading saved models)

## 🔄 Model Training

The `spam_model.pkl` and `vectorizer.pkl` files contain pre-trained models. To retrain the models:

1. Prepare your SMS dataset with spam/ham labels
2. Implement the same preprocessing pipeline
3. Train a classifier using scikit-learn
4. Save the model and vectorizer using pickle

## 📄 License

This project is open-source. Feel free to modify and distribute according to your needs.

## 🤖 Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests.

## 📞 Support

If you encounter any issues or have questions about this project, please open an issue in the repository.
