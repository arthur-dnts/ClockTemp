"""
# This file is part of ClockTemp, licensed under the GNU General Public License v3.
# See <https://www.gnu.org/licenses/> for details.
"""

import requests

API_URL = "https://api.open-meteo.com/v1/forecast"
TIMEOUT_S = 5

# Get weather data from Open-Meteo
def get_weather(lat, lon):
    if lat is None or lon is None:
        return None
    try:
        r = requests.get(API_URL, params={"latitude": lat, "longitude": lon, "current_weather": "true"}, timeout=TIMEOUT_S)
        r.raise_for_status()
        return float(r.json()["current_weather"]["temperature"])
    except (requests.RequestException, ValueError, KeyError, TypeError):
        return None
