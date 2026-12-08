# SMS Spam Detection using Machine Learning

## About the Project
This project detects whether an SMS message is **Spam** or **Ham (Not Spam)** using Natural Language Processing and Machine Learning.

Users can enter a message through a web application and get an instant prediction.

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Flask
- HTML
- CSS
- JavaScript

## Dataset
- Dataset: SMS Spam Collection
- Total Messages: 5,572
- Categories: Spam and Ham

## Project Workflow
1. Data Loading
2. Data Preprocessing
3. Text Feature Extraction using TF-IDF
4. Model Building
5. Model Comparison
6. Cross-Validation
7. Final Model Selection
8. Model Saving
9. Web Application Development

## Machine Learning Models
Multiple machine learning models were trained and compared.

**Final Selected Model:** Linear Support Vector Classifier (LinearSVC)

## Model Performance

| Metric | Score |
|---|---:|
| Accuracy | 98.33% |
| Precision | 98.30% |
| Recall | 94.45% |
| F1-Score | 96.25% |

## How to Run

1. Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd SMS-Spam-Detection
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

## Author

**Sai Rajesh**

GitHub: https://github.com/esairajesh2-droid