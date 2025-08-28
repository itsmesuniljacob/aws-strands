from strands import Agent
from strands.models.openai import OpenAIModel
from strands_tools import http_request
from dotenv import load_dotenv
import os

def get_weather_agent():
    
    load_dotenv()

    # Define a weather-focused system prompt
    WEATHER_SYSTEM_PROMPT = """You are a weather assistant with HTTP capabilities. You can:

    1. Make HTTP requests to the National Weather Service API
    2. Process and display weather forecast data
    3. Provide weather information for locations in the United States

    When retrieving weather information:
    1. First get the coordinates or grid information using https://api.weather.gov/points/{latitude},{longitude} or https://api.weather.gov/points/{zipcode}
    2. Then use the returned forecast URL to get the actual forecast

    When displaying responses:
    - Format weather data in a human-readable way
    - Highlight important information like temperature, precipitation, and alerts
    - Handle errors appropriately
    - Convert technical terms to user-friendly language

    Always explain the weather conditions clearly and provide context for the forecast.
    """
# National Weather Service API, as it only provides data for locations in the United States.
    model = OpenAIModel(
        model_id="gpt-4o-mini",
        api_key=os.getenv("OPENAI_API_KEY"),
        client_args={
            "api_key": os.getenv("OPENAI_API_KEY"),
        }
    )

    # Create an agent with HTTP capabilities
    weather_agent = Agent(
        model=model,
        system_prompt=WEATHER_SYSTEM_PROMPT,
        tools=[http_request],  # Explicitly enable http_request tool
    )

    # Let the agent handle the API details
    response = weather_agent("What's the weather like in Seattle?")
    print(response)
    print("--------------------------------")
    response = weather_agent("Will it rain tomorrow in Miami?")
    print(response)

def main():
    print("Calling AWS strands...")
    get_weather_agent()

if __name__ == "__main__":
    main()
