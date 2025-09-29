# Author: Srini Pusuluri
# Date: 9/28/2025
# Description: GitHub Search Bot - A web application to search and display GitHub repositories using NiceGUI

from nicegui import ui
import requests

# Global variable to track the page for GitHub search results
github_page = 1

# Function to fetch GitHub search results based on query
def fetch_github_results(query, max_results=10, page=1):
    query_encoded = query.replace(' ', '+')
    url = f"https://api.github.com/search/repositories?q={query_encoded}&sort=stars&order=desc&page={page}&per_page={max_results}"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    results = []
    # Parse each item in the JSON response
    for item in data['items']:
        title = item['full_name']
        authors = item['owner']['login']
        abstract = item['description'] or ''
        date = item['created_at']
        link = item['html_url']

        results.append({"title": title, "authors": authors, "abstract": abstract, "date": date, "link": link})
    return results



# Function to perform initial search and display results
def search(topic):
    global github_page
    github_page = 1  # Reset page for new search
    ui.notify(f"Searching for {topic} on GitHub...")
    github_container.clear()
    results = fetch_github_results(topic, max_results=5, page=github_page)
    github_page += 1

    if not results:
        with github_container:
            ui.label(f"❌ No results for {topic}").classes("text-red-500")
        return

    # Display each result in a card
    with github_container:
        for r in results:
            with ui.card().tight().classes("w-full shadow-md m-2 p-4"):
                ui.label(r['title']).classes("text-lg font-bold")
                ui.label(f"Owner: {r['authors']}").classes("text-sm text-gray-600")
                ui.label(f"Created: {r['date']}").classes("text-sm text-gray-400")
                ui.label(r['abstract']).classes("text-sm mt-2")
                ui.link("🔗 View Repo", r['link']).classes("text-blue-600 underline mt-2")
        ui.button("Next GitHub", on_click=lambda: search_next_github(topic_input.value))

# Function to load and display next set of GitHub results
def search_next_github(topic):
    global github_page
    results = fetch_github_results(topic, max_results=5, page=github_page)
    github_page += 1
    if results:
        # Append new results to the container
        with github_container:
            for r in results:
                with ui.card().tight().classes("w-full shadow-md m-2 p-4"):
                    ui.label(r['title']).classes("text-lg font-bold")
                    ui.label(f"Owner: {r['authors']}").classes("text-sm text-gray-600")
                    ui.label(f"Created: {r['date']}").classes("text-sm text-gray-400")
                    ui.label(r['abstract']).classes("text-sm mt-2")
                    ui.link("🔗 View Repo", r['link']).classes("text-blue-600 underline mt-2")
    else:
        ui.notify("No more GitHub results")



# UI Elements
ui.label("🔎 GitHub Search Bot").classes("text-2xl font-bold mb-4")

# Input field for topic
topic_input = ui.input(label="Enter search query").props("outlined").classes("w-96")
# Search button
ui.button("Search", on_click=lambda: search(topic_input.value)).classes("bg-blue-500 text-white px-4 py-2 rounded")

# Container to hold search results
github_container = ui.column()

# Refresh button to clear results
ui.button("Refresh", on_click=lambda: github_container.clear()).classes("bg-gray-500 text-white px-4 py-2 rounded mt-4")

# Start the NiceGUI application on port 8082
ui.run(port=8082)
