import streamlit as st
import whisper
import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
import tempfile
import re
import os


@st.cache_resource
def load_model():
    return whisper.load_model("base")

model = load_model()


calorie_database = {
    "boiled egg": 78,
    "egg": 78,
    "tomato": 18,
    "latte": 150,
    "cappuccino": 120,
    "chicken": 400,
    "apple": 95,
    "banana": 105,
    "rice": 200,
    "roti": 120,
    "dal": 180,
    "burger": 300,
    "pizza": 285,
    "milk": 100,
    "coffee": 80,
    "tea": 30,
    "mutton": 250,
    "beef": 250,
    "fish": 200,
    "carrot": 25,
    "broccoli": 55,
    "salad": 150,
    "pasta": 220,
}

def parse_food_input(text):
    text = text.lower()
    items_found = []
    total_calories = 0

    for food in calorie_database:
        # Match singular or plural (egg / eggs)
        food_pattern = food + "s?"  

        # Match formats:
        # 1) 2 egg
        # 2) egg 2
        # 3) 2 eggs
        # 4) eggs 2
        pattern = rf'(\d+)\s*{food_pattern}|{food_pattern}\s*(\d+)'

        match = re.search(pattern, text)

        if match:
            quantity = int(match.group(1) or match.group(2))
        elif re.search(food_pattern, text):
            quantity = 1
        else:
            continue

        calories = calorie_database[food] * quantity
        items_found.append((food, quantity, calories))
        total_calories += calories

    return items_found, total_calories



st.set_page_config(page_title="AI Calorie Checker", page_icon="🥗")

st.title("🥗 AI Calorie / Fitness Checker Buddy")
st.markdown("Estimate your meal calories using **Text or Voice Input**")



st.subheader("📝 Text Input")

text_input = st.text_input(
    "Enter your meal (Example: 2 boiled eggs and latte)",
    placeholder="Type your meal and press Enter..."
)

if text_input.strip() != "":
    items, total = parse_food_input(text_input)

    st.write("### 🔎 Recognized Text:")
    st.write(text_input)

    if items:
        st.write("### 🍽 Meal Summary:")
        st.write("You are having:")

        for food, qty, cal in items:
            st.write(f"👉 {food.title()} (x{qty}) → {cal} kcal")

        st.success(f"🔥 Total Estimated Calories: {total} kcal")
    else:
        st.error("No food items recognized from database.")

        st.write("### 🔎 Recognized Text:")
        st.write(text_input)

        if items:
            st.write("### 🍽 Meal Summary:")
            st.write("You are having:")

            for food, qty, cal in items:
                st.write(f"👉 {food.title()} (x{qty}) → {cal} kcal")

            st.success(f"🔥 Total Estimated Calories: {total} kcal")
        else:
            st.error("No food items recognized from database.")
            st.error("No food items recognized from database.")


st.subheader("🎤 Voice Input (5 Seconds Recording)")

if st.button("Record Voice"):
    st.info("Recording for 5 seconds...")

    fs = 44100
    seconds = 5

    recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
    sd.wait()

    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_audio:
        write(temp_audio.name, fs, recording)
        temp_path = temp_audio.name

    # Transcribe using Whisper
    result = model.transcribe(temp_path)
    recognized_text = result["text"]

    st.write("### 🎙 Recognized Speech:")
    st.write(recognized_text)

    items, total = parse_food_input(recognized_text)

    if items:
        st.write("### 📊 Calories Breakdown:")
        for food, qty, cal in items:
            st.write(f"• {food.title()} (x{qty}) → {cal} kcal")

        st.success(f"🔥 Total Calories: {total} kcal")
    else:
        st.error("No food items recognized from database.")

    # Safe file delete
    try:
        os.remove(temp_path)
    except Exception:
        pass



st.markdown("---")
st.caption("Built by Ansar AI/ML Intern | Calorie Checker MVP Demo")