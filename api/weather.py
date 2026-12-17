import requests


class APIClient:
    """Reusable base class for REST API GET requests."""

    def __init__(self, base_url, api_key):
        self.base_url = base_url
        self.api_key = api_key

    def get(self, params):
        safe_params = dict(params)
        safe_params["appid"] = self.api_key
        response = requests.get(self.base_url, params=safe_params, timeout=10)
        response.raise_for_status()
        return response.json()


class WeatherReport:
    """Stores and formats parsed weather data for a single city."""

    def __init__(self, city, country, temp, feels_like, humidity, description, wind_speed):
        self.city = city
        self.country = country
        self.temp = temp
        self.feels_like = feels_like
        self.humidity = humidity
        self.description = description
        self.wind_speed = wind_speed

    @classmethod
    def from_json(cls, data):
        """Parse nested JSON response into a WeatherReport object."""
        return cls(
            city=data["name"],
            country=data["sys"]["country"],
            temp=data["main"]["temp"],
            feels_like=data["main"]["feels_like"],
            humidity=data["main"]["humidity"],
            description=data["weather"][0]["description"],
            wind_speed=data["wind"]["speed"],
        )

    def format_summary(self):
        """Return a clean, formatted summary of the weather data."""
        return (
            f"\n{'=' * 40}\n"
            f"  Weather Summary: {self.city}, {self.country}\n"
            f"{'=' * 40}\n"
            f"  Condition   : {self.description.capitalize()}\n"
            f"  Temperature : {self.temp:.1f} °C (Feels like {self.feels_like:.1f} °C)\n"
            f"  Humidity    : {self.humidity}%\n"
            f"  Wind Speed  : {self.wind_speed} m/s\n"
            f"{'=' * 40}\n"
        )


class WeatherClient(APIClient):
    """Client for OpenWeatherMap Current Weather API."""

    def __init__(self, api_key):
        super().__init__(
            "https://api.openweathermap.org/data/2.5/weather",
            api_key,
        )

    def get_weather(self, city):
        raw_data = self.get({"q": city, "units": "metric"})
        return WeatherReport.from_json(raw_data)