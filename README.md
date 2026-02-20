# 🥗 AI Calorie / Fitness Checker Buddy (MVP)

An AI-powered Streamlit web application that estimates meal calories using **Text Input** and **Voice Input**.

This project integrates speech recognition using OpenAI Whisper and calculates calories based on a built-in food database.

---

## 🚀 Features

- 📝 Text-based meal calorie estimation
- 🎤 Voice-based calorie detection (OpenAI Whisper)
- 📊 Automatic quantity detection (e.g., "2 eggs")
- 🔥 Instant calorie breakdown
- ⚡ Simple and interactive Streamlit UI

---

## 🧠 How It Works

1. User enters a meal description (e.g., `2 boiled eggs and latte`)
2. The app:
   - Detects food items from the internal calorie database
   - Extracts quantity using regex
   - Calculates total calories
3. Displays:
   - Individual food calories
   - Total calorie count

For voice input:
- Records 5 seconds of audio
- Converts speech to text using Whisper
- Processes the recognized text

---

## 🛠️ Tech Stack

- Python
- Streamlit
- OpenAI Whisper
- NumPy
- SciPy
- Regex
- SoundDevice

---

## 📂 Project Structure

Voice Input:
- Click "Record Voice"
- Speak clearly for 5 seconds
- App automatically processes speech

---

## 📌 Current Limitations (MVP Version)

- Uses a small internal calorie database
- Calories are per item (not per gram/ml)
- No persistent tracking
- No advanced food matching

---

## 🔮 Future Improvements

- Larger food dataset integration
- Per 100g / 100ml calorie calculation
- Daily calorie tracking
- BMI calculator
- Graphical progress dashboard
- Fuzzy food matching

---

## 👨‍💻 Author

**Shaik Ansar**  
AI/ML Intern    

---

⭐ This project was built as an AI/ML internship MVP demonstration.