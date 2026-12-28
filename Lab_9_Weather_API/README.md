# Lab 9: Automate Weather Data Retrieval with API

## Features
- OpenWeatherMap REST API integration
- JSON parsing and city validation
- HTTP and network error handling
- Multi-city weather table and summary statistics
- Celsius, Fahrenheit and Kelvin conversion
- Export weather results to a text file

## Setup
Activate virtual environment and install:
`pip install -r requirements.txt`

Create `.env` and add:
`OPENWEATHER_API_KEY=your_real_api_key`

Never commit the real API key.

## Run
`python weather_app_final.py`

## Tests
`python -m unittest discover -s . -p 'test_*.py' -v`
