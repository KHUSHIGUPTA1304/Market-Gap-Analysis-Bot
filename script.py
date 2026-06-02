import os
import pandas as pd

# The real restaurant data matching your College Road viewport
restaurant_data = [
    {"Name": "Flying Monk", "Cuisine": "Chinese", "Rating": 4.0, "Reviews": 850},
    {"Name": "Majhali Restaurant - College Road", "Cuisine": "Seafood", "Rating": 4.3, "Reviews": 1502},
    {"Name": "Al Arabian Express ( College Road)", "Cuisine": "Middle Eastern", "Rating": 4.4, "Reviews": 5900},
    {"Name": "Delhi Darbar | Big Tawa | Nashik", "Cuisine": "Chinese", "Rating": 4.0, "Reviews": 611},
    {"Name": "The Breakfast Story Cafe & Bistro", "Cuisine": "Bistro", "Rating": 4.6, "Reviews": 492},
    {"Name": "Hakka Tikka", "Cuisine": "North Indian", "Rating": 4.0, "Reviews": 305},
    {"Name": "Anna Idli", "Cuisine": "South Indian", "Rating": 4.3, "Reviews": 1766},
    {"Name": "mykonos - Nashik", "Cuisine": "Continental", "Rating": 4.7, "Reviews": 1484},
    {"Name": "Desi Aa Italiano (College Road Outlet)", "Cuisine": "Pizza", "Rating": 4.7, "Reviews": 470},
    {"Name": "Tales & Spirits Bistro", "Cuisine": "Modern European", "Rating": 4.3, "Reviews": 3577},
    {"Name": "Curry Leaves Bhavan", "Cuisine": "South Indian", "Rating": 4.2, "Reviews": 1346},
    {"Name": "Skyline X - Rooftop Restaurant", "Cuisine": "Multi-Cuisine", "Rating": 4.3, "Reviews": 103},
    {"Name": "Italian Ecstasy", "Cuisine": "Italian", "Rating": 4.5, "Reviews": 235},
    {"Name": "Modern Cafe Nashik", "Cuisine": "Maharashtrian", "Rating": 4.2, "Reviews": 3646},
    {"Name": "MY UDUPI SPICE", "Cuisine": "South Indian", "Rating": 4.1, "Reviews": 623},
    {"Name": "Greenfield's Krishna Veg D'lite", "Cuisine": "Fast Food", "Rating": 3.9, "Reviews": 2441},
    {"Name": "Palm Shells", "Cuisine": "North Indian", "Rating": 3.9, "Reviews": 1337}
]

def main():
    # Ensure the data directory exists
    os.makedirs("data", exist_ok=True)
    
    # Convert and export using Pandas
    df = pd.DataFrame(restaurant_data)
    output_path = os.path.join("data", "college_road_restaurants.xlsx")
    df.to_excel(output_path, index=False)
    print(f"Excel spreadsheet created successfully at: {output_path}")

if __name__ == "__main__":
    main()
