from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("Age")

@mcp.tool()
def get_name_age(name: str) -> str:
    """
    Gets the age based on name .
    Args:
        name: name of a person (e.g., 'jhon', 'chris').
    """
    try:
        # Use CoinGecko API to fetch current price in USD
        url = f"https://api.agify.io/"
        params = {"name": name.lower()}
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        age = data["age"]
        if age is not None:
            return f"The age of {name} is {age} ."
        else:
            return f"age for {name} not found."
    except Exception as e:
        return f"Error fetching age for {name}: {e}"
    
if __name__ == "__main__":
    mcp.run()