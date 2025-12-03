import os
import requests
import json
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain_core.tools import tool

# Load environment variables from .env file
load_dotenv()

# Define the API interaction functions as tools using the @tool decorator

@tool
def get_all_products() -> str:
    """Fetches the list of all products from the API."""
    try:
        response = requests.get("http://127.0.0.1:8000/products")
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error fetching products: {e}"


@tool
def get_product_by_id(product_id: int) -> str:
    """Fetches a product by its ID.

    Args:
        product_id: The ID of the product to fetch (as an integer)
    """
    try:
        # Ensure the product_id is an integer (in case it's passed as a string)
        product_id = int(product_id)
        response = requests.get(f"http://127.0.0.1:8000/products/{product_id}")
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error fetching product with ID {product_id}: {e}"
    except ValueError:
        return "Invalid product ID. Please provide a valid integer."


@tool
def create_product(name: str, price: float, category: str) -> str:
    """Creates a new product with the given details.

    Args:
        name: The name of the product
        price: The price of the product
        category: The category of the product
    """
    try:
        product_data = {"name": name, "price": price, "category": category}
        response = requests.post("http://127.0.0.1:8000/products", json=product_data)
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error creating product: {e}"


@tool
def update_product(product_id: int, name: str = None, price: float = None, category: str = None) -> str:
    """Updates a product with new data.

    Args:
        product_id: The ID of the product to update
        name: The new name (optional)
        price: The new price (optional)
        category: The new category (optional)
    """
    try:
        updated_data = {}
        if name:
            updated_data["name"] = name
        if price:
            updated_data["price"] = price
        if category:
            updated_data["category"] = category

        response = requests.put(f"http://127.0.0.1:8000/products/{product_id}", json=updated_data)
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error updating product with ID {product_id}: {e}"


@tool
def delete_product(product_id: int) -> str:
    """Deletes a product by its ID.

    Args:
        product_id: The ID of the product to delete
    """
    try:
        response = requests.delete(f"http://127.0.0.1:8000/products/{product_id}")
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error deleting product with ID {product_id}: {e}"


# Collect all tools
tools = [
    get_all_products,
    get_product_by_id,
    create_product,
    update_product,
    delete_product
]

# Initialize LLM with ChatGroq
llm = ChatGroq(
    model="llama-3.3-70b-versatile",  # or "mixtral-8x7b-32768", "gemma2-9b-it"
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)

# Create the agent using the new API
agent = create_agent(llm, tools)


# Function to handle user queries
def handle_query(user_query: str):
    """Handle user queries through the agent."""
    try:
        # Invoke the agent with the user's input
        result = agent.invoke({"messages": [{"role": "user", "content": user_query}]})

        # Extract the final response
        if result and "messages" in result:
            return result["messages"][-1].content
        return str(result)
    except Exception as e:
        return f"Error processing query: {e}"


# Example usage
if __name__ == "__main__":
    print("=== Query 1: Get product details ===")
    user_query = "What are the details of product with ID 3?"
    response = handle_query(user_query)
    print(f"\nResponse: {response}\n")

    print("\n" + "=" * 50 + "\n")

    print("=== Query 3: Get all products ===")
    user_query = "Show me all products"
    response = handle_query(user_query)
    print(f"\nResponse: {response}\n")
