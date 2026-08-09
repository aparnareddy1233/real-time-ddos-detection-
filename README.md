Real-Time DDoS Detection & Severity Analysis using LSTM

Overview

This project presents a real-time DDoS (Distributed Denial of Service) attack detection system using a deep learning model (LSTM). The system analyzes network traffic data and classifies it as normal or attack, and further determines the severity level (LOW, MEDIUM, HIGH, NONE).

A Flask-based web application is developed to display predictions along with real-time graphs for better visualization.

Objectives

Detect DDoS attacks in real-time
Classify traffic as Normal / Attack
Calculate attack probability (0–1)
Perform severity analysis
Visualize results using graphs


Technologies Used

Python
TensorFlow / Keras (LSTM Model)
Flask (Web Framework)
Pandas & NumPy (Data Processing)
Chart.js (Graph Visualization)
HTML, CSS, JavaScript



📂 Project Structure


ddos_project/
│
├── main.py                 # Train LSTM & save model
├── app.py                  # Flask web app
├── model.h5                # Saved trained model
│
├── parquet_data/           # Dataset files
│   ├── *.parquet
│
├── templates/
│   └── index.html          # Frontend UI
│
└── static/
    ├── style.css           # Styling
    └── script.js           # Graph logic



⚙️ Working of the System

1. Data Collection
Network traffic data is loaded from parquet files
2. Data Preprocessing
Handling missing values
Feature selection
Normalization / scaling
3. Model Training
LSTM model is trained using traffic data
Captures temporal patterns in network traffic
Model is saved as model.h5
4. Prediction
Random traffic sample is selected
Model predicts:
Attack Probability (0–1)
Class (Normal / Attack)
5. Severity Analysis
Based on probability:
< 0.4 → LOW
0.4 – 0.7 → MEDIUM

0.7 → HIGH

Normal → NONE
6. Visualization
Line Graph → Attack probability over last predictions
Bar Graph → Severity count

📊 Output Example
Status: DDoS ATTACK / NORMAL TRAFFIC
Severity: HIGH / MEDIUM / LOW / NONE
Attack Probability: 0.0 – 1.0


How to Run the Project
Step 1: Install Dependencies
pip install flask tensorflow pandas numpy pyarrow

Step 2: Train Model
python main.py

Step 3: Run Flask App
python app.py

Step 4: Open Browser
http://127.0.0.1:5000/



📈 Features

Real-time prediction
Deep learning-based detection
Severity classification
Interactive graphs
Simple web interface


📌 Future Enhancements

Live network packet capture
More advanced models (GRU, Transformer)
Alert system (email/SMS)
Dashboard improvements
