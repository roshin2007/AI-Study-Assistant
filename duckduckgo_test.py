from ddgs import DDGS

question = input("Enter your question: ")

with DDGS() as ddgs:
    results = ddgs.text(question, max_results=3)

    for result in results:
        print(result["title"])
        print(result["body"])
        print("-" * 50)