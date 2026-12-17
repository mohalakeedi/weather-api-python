import logging
import os
import requests
from dotenv import load_dotenv
from api.weather import WeatherClient

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def main():
    load_dotenv()
    api_key = os.getenv("WEATHER_API_KEY", "").strip()

    if not api_key:
        logging.error("WEATHER_API_KEY is missing. Please add it to your .env file.")
        return

    city = input("Enter a city name (e.g., Baghdad, Cairo, London): ").strip()
    if not city:
        print("City name cannot be empty.")
        return

    client = WeatherClient(api_key)

    try:
        report = client.get_weather(city)
        print(report.format_summary())
    except requests.exceptions.Timeout:
        logging.error("The request timed out. Please try again.")
    except requests.exceptions.ConnectionError:
        logging.error("Cannot reach the weather server. Check your internet connection.")
    except requests.exceptions.HTTPError as e:
        status = e.response.status_code if e.response is not None else "unknown"
        if status == 401:
            logging.error("HTTP 401: Invalid API key.")
        elif status == 404:
            logging.error(f"HTTP 404: City '{city}' not found.")
        else:
            logging.error(f"HTTP error occurred: {status}")
    except (KeyError, ValueError, IndexError):
        logging.error("Unexpected response format from the API.")


if __name__ == "__main__":
    main()