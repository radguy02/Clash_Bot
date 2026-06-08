import requests
from config import CLASH_API_KEY

def get_player_data(tag):
    if not tag:
        return {}

    formatted_tag = tag.replace('#', '%23')
    url = f"https://api.clashofclans.com/v1/players/{formatted_tag}"
    
    headers = {
        "Authorization": f"Bearer {CLASH_API_KEY}",
        "Accept": "application/json"
    }

    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            return response.json()
        else:
            print(f"API Error: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Error fetching data: {e}")
        
    return {}