from agents import Runner, set_tracing_disabled
from my_agent.weather_agent import weather_agent


set_tracing_disabled(True)


if __name__ == "__main__":
    while True:
        city = input("Enter a city name ('quit' to exit): ")
        if city.lower() == "quit":
            break

        query = f"What is the weather in {city}?"
        result = Runner.run_sync(
            starting_agent=weather_agent, 
            input=query
            )
        
        print("result:", result.final_output)
