"""Example API tools for the agent."""
import requests
from typing import Dict, Any, Union
from .logger import logger


def get_weather(city: str) -> str:
    """
    Get current weather for a city using wttr.in API.
    
    Args:
        city: Name of the city
        
    Returns:
        Weather information as a formatted string
    """
    logger.info("Fetching weather", city=city, tool="get_weather")
    
    try:
        response = requests.get(
            f"https://wttr.in/{city}?format=j1",
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        
        current = data['current_condition'][0]
        temp_c = current['temp_C']
        temp_f = current['temp_F']
        description = current['weatherDesc'][0]['value']
        humidity = current['humidity']
        wind_speed = current['windspeedKmph']
        
        result = f"Weather in {city}: {description}, {temp_c}°C ({temp_f}°F), Humidity: {humidity}%, Wind: {wind_speed} km/h"
        
        logger.info("Weather fetched successfully", city=city, temp_c=temp_c)
        return result
        
    except Exception as e:
        logger.error("Failed to fetch weather", city=city, error=str(e))
        return f"Failed to get weather for {city}: {str(e)}"


def search_wikipedia(query: str) -> str:
    """
    Search Wikipedia and get a summary.
    
    Args:
        query: Search term
        
    Returns:
        Wikipedia summary as a formatted string
    """
    logger.info("Searching Wikipedia", query=query, tool="search_wikipedia")
    
    try:
        response = requests.get(
            "https://en.wikipedia.org/api/rest_v1/page/summary/" + query,
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        
        title = data.get('title', '')
        summary = data.get('extract', '')
        url = data.get('content_urls', {}).get('desktop', {}).get('page', '')
        
        result = f"{title}\n\n{summary}\n\nRead more: {url}"
        
        logger.info("Wikipedia search successful", query=query, title=title)
        return result
        
    except Exception as e:
        logger.error("Failed to search Wikipedia", query=query, error=str(e))
        return f"Failed to search Wikipedia for '{query}': {str(e)}"
