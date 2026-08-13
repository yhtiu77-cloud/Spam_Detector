# Spam Detector

A simple web app built with Flask that detects whether a text message is spam or ham (not spam).

## How it works
Enter any text message and the app will tell you if it's spam or not. The model is trained on a real SMS spam dataset using scikit-learn's Naive Bayes classifier and CountVectorizer for text processing.

## Technologies
- Python / Flask (web framework)
- scikit-learn (ML model + text vectorization)
- pandas (data loading and preprocessing)
- pickle (saving and loading the trained model)
- HTML + CSS (interface)

## How to run locally
1. Install dependencies: `pip install flask scikit-learn pandas`
2. Run the training script first to generate the model files
3. Run `python main.py` and open the URL shown in the terminal

## Live Demo
https://spam-detector-upoc.onrender.com  (note: wait 30-35 seconds if the server is not working.)


## License
MIT
