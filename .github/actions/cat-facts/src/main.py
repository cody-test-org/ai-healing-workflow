import requests
import random
import sys
import os

# Make an HTTP GET request to the cat-fact API
#cat_url = "https://www.catfacts.net/api/"
cat_url = "https://www.catfacts.net/broken_link"
r = requests.get(cat_url)
response_data = r.json()

# Create an empty list to store individual facts in
# This will make it easy to select a random one later
fact_list = []

# Add the "fact" of every object in the "facts" array into the fact_list list
for fact_obj in response_data["facts"]:
    fact_list.append(fact_obj["fact"])

# Select a random fact from the fact_list and return it
# into a variable named random_fact so we can use it
def select_random_fact(fact_arr):
    return fact_arr[random.randint(0, len(fact_arr)-1)]

random_fact = select_random_fact(fact_list)

# Print the individual randomly returned cat-fact
print(random_fact)

# Set the fact-output of the action as the value of random_fact
# Write to GITHUB_OUTPUT for proper GitHub Actions output
output_file = os.getenv('GITHUB_OUTPUT')
with open(output_file, 'a') as f:
    f.write(f"fact={random_fact}\n")
