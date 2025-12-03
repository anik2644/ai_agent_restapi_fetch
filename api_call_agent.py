import os
import requests
import json
from typing import Optional, List
from dotenv import load_dotenv
from langchain_groq import ChatGroq
# from langchain_google_genai import ChatGoogleGenerativeAI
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
        product_id = int(product_id)
        response = requests.get(f"http://127.0.0.1:8000/products/{product_id}")
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error fetching product with ID {product_id}: {e}"
    except ValueError:
        return "Invalid product ID. Please provide a valid integer."


@tool
def create_product(name: str, price: float, category: str, tags: Optional[List[str]] = None,
                   rating: Optional[float] = None) -> str:
    """Creates a new product with the given details.

    Args:
        name: The name of the product
        price: The price of the product
        category: The category of the product
        tags: List of tags for the product (optional)
        rating: Rating of the product (optional)
    """
    try:
        product_data = {"name": name, "price": price, "category": category}

        # Add optional fields if provided
        if tags is not None:
            product_data["tags"] = tags
        if rating is not None:
            product_data["rating"] = rating

        response = requests.post("http://127.0.0.1:8000/products", json=product_data)
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error creating product: {e}"


@tool
def get_products_by_category(category: str) -> str:
    """Fetches products by category.

    Args:
        category: The category to filter products by
    """
    try:
        response = requests.get(f"http://127.0.0.1:8000/products/category/{category}")
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error fetching products in category {category}: {e}"


@tool
def get_products_by_rating(rating: float) -> str:
    """Fetches products with rating greater than or equal to the specified value.

    Args:
        rating: Minimum rating value (float)
    """
    try:
        rating = float(rating)
        response = requests.get(f"http://127.0.0.1:8000/products/rating/{rating}")
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error fetching products with rating >= {rating}: {e}"
    except ValueError:
        return "Invalid rating. Please provide a valid number."


@tool
def get_products_by_price_range(min_price: float = 0, max_price: float = 10000) -> str:
    """Fetches products within a price range.

    Args:
        min_price: Minimum price (default: 0)
        max_price: Maximum price (default: 10000)
    """
    try:
        min_price = float(min_price)
        max_price = float(max_price)

        params = {"min_price": min_price, "max_price": max_price}
        response = requests.get("http://127.0.0.1:8000/products/price_range", params=params)
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error fetching products in price range ${min_price} - ${max_price}: {e}"
    except ValueError:
        return "Invalid price values. Please provide valid numbers."


@tool
def get_products_by_tag(tag: str) -> str:
    """Fetches products by tag.

    Args:
        tag: The tag to filter products by
    """
    try:
        response = requests.get(f"http://127.0.0.1:8000/products/tags/{tag}")
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error fetching products with tag {tag}: {e}"


@tool
def update_product(product_id: int, name: Optional[str] = None, price: Optional[float] = None,
                   category: Optional[str] = None, tags: Optional[List[str]] = None,
                   rating: Optional[float] = None) -> str:
    """Updates a product with new data.

    Args:
        product_id: The ID of the product to update
        name: The new name (optional)
        price: The new price (optional)
        category: The new category (optional)
        tags: New list of tags (optional)
        rating: New rating (optional)
    """
    try:
        product_id = int(product_id)
        updated_data = {}

        if name is not None:
            updated_data["name"] = name
        if price is not None:
            updated_data["price"] = float(price)
        if category is not None:
            updated_data["category"] = category
        if tags is not None:
            updated_data["tags"] = tags
        if rating is not None:
            updated_data["rating"] = float(rating)

        response = requests.put(f"http://127.0.0.1:8000/products/{product_id}", json=updated_data)
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error updating product with ID {product_id}: {e}"
    except ValueError:
        return "Invalid input values. Please check your input."


@tool
def delete_product(product_id: int) -> str:
    """Deletes a product by its ID.

    Args:
        product_id: The ID of the product to delete
    """
    try:
        product_id = int(product_id)
        response = requests.delete(f"http://127.0.0.1:8000/products/{product_id}")
        response.raise_for_status()
        return json.dumps(response.json(), indent=2)
    except requests.exceptions.RequestException as e:
        return f"Error deleting product with ID {product_id}: {e}"
    except ValueError:
        return "Invalid product ID. Please provide a valid integer."


# Collect all tools
tools = [
    get_all_products,
    get_product_by_id,
    create_product,
    get_products_by_category,
    get_products_by_rating,
    get_products_by_price_range,
    get_products_by_tag,
    update_product,
    delete_product
]

# Initialize LLM with ChatGroq
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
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


# Enhanced example usage to demonstrate all capabilities
if __name__ == "__main__":
    # Test all the different query types
    test_queries = [
        # "Show me all products",
        # "What are the details of product with ID 3?",
        "What are the details of product with ID 2?",
        # "Show me all products in the Electronics category",
        # "Show me products with rating 4.0 or higher",
        # "Show me products between $100 and $500",
        # "Show me products with the 'fitness' tag",
        # "Create a new product named 'Smart Watch' with price 299.99, category 'Electronics', tags ['wearable', 'smart'], and rating 4.5",
        # "Update product with ID 2 to have a new price of 599.99",
        "Delete product with ID 5",
        "What are the details of product with ID 5?",
        "Find me all affordable electronics under $300 with good ratings (4.0+)"
    ]

    for i, query in enumerate(test_queries, 1):
        print(f"\n{'=' * 60}")
        print(f"Query {i}: {query}")
        print(f"{'=' * 60}")
        response = handle_query(query)
        print(f"Response:\n{response}")