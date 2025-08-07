import requests
import json
from datetime import datetime

# Supabase URL and API Key (replace with your actual API URL and key)
supabase_url = "https://tshudeslkfaeypmrmrpf.supabase.co/rest/v1/reviews"
api_key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InRzaHVkZXNsa2ZhZXlwbXJtcnBmIiwicm9sZSI6ImFub24iLCJpYXQiOjE3Mzk4MDE5MDksImV4cCI6MjA1NTM3NzkwOX0.nAFhIW2h9tBkSH_mKX-5NuLuHcFGC6l7Plnv-bTD_WA"  # Replace with your actual Supabase API Key

# Review Data (You can push these reviews as JSON)
reviews = [
    {
        "name": "Aisha Farooq",
        "review": "The service was outstanding! Ruby was extremely friendly and made sure I was comfortable throughout the session. I had a facial treatment, and my skin felt so refreshed and glowing afterward.",
        "rating": 5
    },
]

# Set headers for the POST request, including API key for authorization
headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json",
    "apikey": api_key  # Supabase API key for authorization
}

# Function to push each review to the Supabase database
def push_reviews_to_db():
    for review in reviews:
        review_data = {
            "name": review["name"],
            "review": review["review"],
            "rating": review["rating"],
            "created_at": datetime.now().isoformat()  # Auto-generated timestamp
        }

        # Send the POST request to Supabase API to insert the review
        response = requests.post(supabase_url, headers=headers, data=json.dumps(review_data))

        # Check the response status
        if response.status_code == 201:
            print(f"Review by {review['name']} posted successfully.")
        else:
            print(f"Failed to post review by {review['name']}. Status code: {response.status_code}")
            print(f"Error: {response.text}")

# Call the function to push reviews
push_reviews_to_db()
