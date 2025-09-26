# Aana AI Starter Package

## Setup Instructions

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Obtain API keys for the following services (optional for now, needed for real functionality):
   - OpenWeatherMap
   - NewsAPI
   - Google Calendar API
   - Gmail API

3. Add your API keys in the respective modules inside the `modules/` folder.

4. Run the assistant:
   ```bash
   python aana.py
   ```

## Description

This starter package contains a basic voice assistant with modular skills:
- Weather
- News
- Calendar
- Email

Each module currently has placeholder functions. Replace them with real API calls for full functionality.
