from tools.web_search import web_search

print("WEB SEARCH TOOL - TESTING")
print("-------------------------")

query = "Latest developments in Generative AI"

print(f"Search Query: {query}\n")

results = web_search(query)

for index, result in enumerate(results, start=1):

    print(f"\nResult {index}")
    print("Title:", result["title"])
    print("URL:", result["url"])
    print("Content:", result["content"])

    print("-------------------------")

print("\nWeb Search Test Completed!")