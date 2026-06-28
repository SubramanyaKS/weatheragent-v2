from pydantic import BaseModel


class WeatherReport(BaseModel):
    temperature: float
    condition: str
    wind_speed: float