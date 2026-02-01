import requests
import json
import os
from crewai.tools import tool
from dotenv import load_dotenv
from langchain_community.document_loaders import WebBaseLoader

load_dotenv()

class SearchTools:

    @tool("search_internet")
    def search_internet(query: str) -> str:
        """Use this tool to search the internet for information. This tool returns 4 results from Google search engine."""
        return SearchTools._search(query)

    @tool("search_instagram")
    def search_instagram(query: str) -> str:
        """Use this tool to search Instagram. This tool returns 4 results from Instagram pages."""
        return SearchTools._search(f"site:instagram.com  {query}", limit=4)
    
    @tool("open_page")
    def open_page(url: str) -> str:
        """Use this tool to open a webpage and get the content."""
        loader = WebBaseLoader(url)
        docs = loader.load()
        return "\n".join([doc.page_content for doc in docs])
    
    @staticmethod
    def _search(query, limit=3):
        url = "https://google.serper.dev/search"
        payload = json.dumps({
            "q": query,
            "num": limit,
        })
        headers = {
            'X-API-KEY': os.getenv("SERPER_API_KEY"),
            'Content-Type': 'application/json'
        }
        response = requests.post(url, headers=headers, data=payload)
        results = response.json().get("organic", [])

        string = []
        for result in results:
            string.append(f"{result['title']}\n{result['snippet']}\n{result['link']}\n\n")

        return f"Search results for '{query}':\n\n" + "\n".join(string)
