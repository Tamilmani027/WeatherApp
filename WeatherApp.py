import requests
import streamlit as st	

def get_weather(user_input):
	api_key="652e0ab8ca9d6b68c3fddd1a60fd48ce"
	weather_data=requests.get(f"http://api.openweathermap.org/data/2.5/weather?q={user_input}&appid={api_key}&units=metric")
	if weather_data.json()['cod']=='404':
		print("City not found")
	else:
		weather=weather_data.json()['weather'][0]['main']
		temp=weather_data.json()['main']['temp']


		
st.title("Weather App 🌤️")
city = st.text_input("Enter city name")
if city:
    data = get_weather(city)
    st.write(f"Temperature: {data['main']['temp']}°C")
    st.write(f"Weather: {data['weather'][0]['description'].title()}")
