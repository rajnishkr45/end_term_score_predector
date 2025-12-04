# 🎯 End-Term Score Predictor

A simple **Streamlit web app** that predicts a student's **end-term score** based on study habits, social media usage, sports activity, and lifestyle factors.

---

## 🚀 Features

✅ Clean and responsive Streamlit UI
✅ Predicts score based on multiple inputs (study hours, practice, revision, social media, etc.)
✅ Uses **trained ML model** with scaler & label encoders
✅ Mobile-friendly layout

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit** – For building the web app
* **Pandas, Scikit-learn** – For data preprocessing & prediction
* **Pickle** – For loading the trained ML model

---

## 📂 Project Structure

```
📁 project-folder/
│── trained_model.pkl        # Trained ML model
│── scaler.pkl               # StandardScaler object
│── label_encoders.pkl       # Label encoders for categorical features
│── app.py                   # Streamlit app code
│── README.md                # Project documentation
```

---

## ▶️ How to Run the App

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/rajnishkr45/student_score_predictor.git
cd end-term-score-predictor
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the App

```bash
streamlit run app.py
```

The app will open in your browser at **[http://localhost:8501](http://localhost:8501)**

---

## 📌 Requirements (`requirements.txt`)

```txt
streamlit
pandas
scikit-learn
```

---

## 🖥️ Input Fields

* **Gender** (Male/Female)
* **Relationship Status** (No Relationship / Good / Complicated)
* **Playing Sports?** (Yes/No)
* **Social Media Hours** (Slider)
* **Self Study Hours** (Slider)
* **Question Practice Hours** (Slider)
* **Revision Hours** (Slider)
* **Sleeping Hours** (Slider)

---

## 📊 Output

✅ **Predicted End-Term Score (in %)**

---

## ✨ Preview

```
🎯 End-Term Score Predictor
By - Ashish & Rajnish

[ Gender ]  [ Relationship ]  [ Playing Sports? ]
[ Social Media Hours Slider ]
[ Study Hours Sliders ]
[ Predict Score Button ]
```

---

## 📧 Authors

👨‍💻 **Ashish & Rajnish**
📌 Built with ❤️ using **Streamlit + ML**
