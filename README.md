# 🎓 APEAMCET College Predictor

A machine learning web application that predicts the most suitable college and branch for AP EAMCET students based on their rank and category.

---

## 📌 Features

- Predicts college & branch based on AP EAMCET rank and category
- Trained on real AP EAMCET college data
- Simple and clean web interface built with Streamlit
- Supports all reservation categories (OC, BC_A, BC_B, BC_C, BC_D, BC_E, SC, ST, etc.)

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core programming language |
| Pandas | Data loading and preprocessing |
| scikit-learn | Machine learning model (Random Forest) |
| Streamlit | Web application frontend |
| Pickle | Model serialization |

---

## 📁 Project Structure

```
apeamcet_predictor/
│
├── colleges.csv             # Dataset with rank, category, college, branch
├── model.py                 # Script to train and save the ML model
├── app.py                   # Streamlit web application
├── college_model.pkl        # Trained Random Forest model (auto-generated)
├── category_encoder.pkl     # Label encoder for category (auto-generated)
├── target_encoder.pkl       # Label encoder for college+branch (auto-generated)
├── requirements.txt         # Python dependencies
└── README.md                # Project documentation
```

---

## ⚙️ Installation & Setup

### 1. Clone or download the project

```bash
git clone https://github.com/your-username/apeamcet-predictor.git
cd apeamcet_predictor
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

- **Windows:**
  ```bash
  venv\Scripts\activate
  ```
- **Mac/Linux:**
  ```bash
  source venv/bin/activate
  ```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Train the model

```bash
python model.py
```

Expected output:
```
Model trained and saved successfully!
```

### 5. Run the application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## 🧠 How It Works

1. `model.py` reads `colleges.csv` and trains a **Random Forest Classifier**
2. The model takes **Rank** and **Category** as input features
3. It predicts the best-fit **College + Branch** combination
4. The trained model and encoders are saved as `.pkl` files
5. `app.py` loads these files and serves a Streamlit web interface for predictions

---

## 📊 Dataset

The dataset (`colleges.csv`) contains the following columns:

| Column | Description |
|--------|-------------|
| `Rank` | AP EAMCET rank of the student |
| `Category` | Reservation category (OC, BC_A, SC, ST, etc.) |
| `College` | Name of the engineering college |
| `Branch` | Engineering branch offered |

---

## 🚀 Usage

1. Enter your **AP EAMCET Rank**
2. Select your **Category** from the dropdown
3. Click **Predict**
4. The app displays the recommended **College & Branch**

---

## ⚠️ Troubleshooting

| Issue | Fix |
|-------|-----|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `FileNotFoundError: colleges.csv` | Ensure `colleges.csv` is in the project root |
| `streamlit: command not found` | Activate the virtual environment first |
| Port 8501 already in use | Run `streamlit run app.py --server.port 8502` |
| `.pkl` files missing | Run `python model.py` first to generate them |

---

## 📄 License

This project is open-source and free to use for educational purposes.

---

## 👨‍💻 Author

Built with ❤️ using Python, Pandas, scikit-learn, and Streamlit.
