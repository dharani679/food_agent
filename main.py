from execution import execute_with_retry
from tools import search_menu
from pydantic import ValidationError

user_query = input("What food item are you looking for? ")

try:
    result = execute_with_retry(
        search_menu,
        {"query": user_query}
    )
    print("Search Result:", result)
except ValidationError as e:
    print("Invalid input. Please enter a valid food item.")
except ConnectionError:
    print("Restaurant service is unavailable. Please try again later.")
except Exception as e:
    print("Unexpected error occurred:", e)