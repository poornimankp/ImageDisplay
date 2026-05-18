import streamlit as st
from PIL import Image
from datetime import date

# Title
st.title("Welcome to Paradise Hotel")

# Load image from computer folder
image = Image.open("img.png")

# Display image
st.image(image, caption="Paradise Hotel", use_container_width=True)

# Welcome message
st.write("Enjoy your stay with us!")

# Calendar selection
st.subheader("Select Your Stay Dates")

check_in = st.date_input("Select Check-in Date", date.today())

check_out = st.date_input("Select Check-out Date", date.today())

# Display selected dates
if check_out > check_in:
    total_days = (check_out - check_in).days

    st.success("Your stay has been selected!")
    st.write("Check-in Date:", check_in)
    st.write("Check-out Date:", check_out)
    st.write("Total Stay:", total_days, "night(s)")
else:
    st.warning("Check-out date must be after check-in date.")