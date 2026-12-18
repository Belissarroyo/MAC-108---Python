# This is where the Currency  Exchange API will be referenced for Budget_Tracker_App.py file.

# This will isolate the API code, giving the opportunity to have the API information pulled displayed as I please. Also can access the API information from other files if needed.

import requests

# This is the API URL that will be referenced to pull live currency exchange rates.
url = "https://open.er-api.com/v6/latest/USD"

response = requests.get(url)
data = response.json()


print("Exchange Rates API Connection Successful")
print("Base Currency : USD")
print("Exchange Rates :",
data["rates"]["COP"],
data["rates"]["EUR"],
data["rates"]["MXN"],
data["rates"]["JPY"],
)
