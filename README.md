# Weather App

A command-line weather app built with Python that fetches real-time weather data
using the OpenWeatherMap API. Enter any city and instantly see the current conditions.

---

## ⚠️ Warning

This app requires an API key. Never share your `.env` file or commit it to GitHub.
Your API key is private — treat it like a password.

---

## Example Output

```
Enter city name (or 'quit' to exit): london

--- Weather in London, GB ---
Temperature: 14.2°C  (Feels like 12.8°C)
Condition:   Overcast clouds
Humidity:    82%
Wind Speed:  5.1 m/s
```

---

## Requirements

- Python 3.7+
- A free OpenWeatherMap account
- The following libraries (see setup below):
  - `requests`
  - `python-dotenv`

---

## Setup

### 1. Get a free API key

- Go to [openweathermap.org](https://openweathermap.org) and create a free account
- After signing in, go to **API Keys** in your account dashboard
- Copy your key — note that new keys take a few minutes to activate

### 2. Create your `.env` file

In the project folder, create a file called `.env` and add this line:

```
API_KEY=your_key_here
```

Replace `your_key_here` with your actual key. No quotes needed.

### 3. Install dependencies

```bash
pip install requests python-dotenv
```

Or if you have a `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
python weather.py
```

---

## Project Structure

```
weather_app/
│
├── weather.py        # Main script
├── .env              # Your API key — never share or upload this
├── .gitignore        # Should include .env
└── requirements.txt  # Optional: list of dependencies
```

---

## .gitignore

Make sure your `.gitignore` includes at least:

```
.env
__pycache__/
```

This prevents your API key from being accidentally pushed to GitHub.

---

## How It Works

1. Loads your API key from `.env` using `python-dotenv`
2. Asks the user to enter a city name
3. Sends a GET request to the OpenWeatherMap Current Weather endpoint
4. Parses the JSON response and displays the weather
5. Loops until the user types `quit` or `exit`

---

## Error Handling

| Situation                  | What happens                                      |
|----------------------------|---------------------------------------------------|
| No internet connection     | Prints a connection error and asks for next city  |
| Request takes too long     | Times out after 5 seconds with a clear message    |
| City not found             | Prints "City not found" and asks again            |
| Invalid API key            | Prints a 401 error and tells you to check `.env`  |
| Too many requests          | Prints a 429 error and tells you to wait          |
| Missing API key in `.env`  | Prints an error and exits immediately             |
| Blank city input           | Asks again without making any API call            |

---

## Supported Units

The app uses **metric units** by default:

- Temperature in °C
- Wind speed in m/s

To switch to imperial (°F, mph), change `"units": "metric"` to `"units": "imperial"` in `weather.py`
and update the display labels accordingly.

---

## Limitations

- Only shows **current weather** — no forecast
- Searches by city name only — ambiguous names (e.g. "Springfield") return whichever the API picks first
- Requires an active internet connection
- Free API tier has a rate limit of 60 calls per minute

---

## Possible Future Improvements

- [ ] 5-day forecast using the `/forecast` endpoint
- [ ] Let the user toggle between Celsius and Fahrenheit
- [ ] Search history for the current session
- [ ] Favourite cities saved to a JSON file
- [ ] Accept city name directly from the command line: `python weather.py london`

---

## License

This project is open source and free to use under the MIT License.

---

## Author

Built as a beginner Python project to practice working with REST APIs,
JSON parsing, environment variables, and error handling.
