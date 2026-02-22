from ddgs import DDGS

def search(topic):
    with DDGS() as ddgs:
        return list(ddgs.text(topic, max_results=3))

def summarize(text):
    # Split the text into sentences and return the first 3 — no AI server needed!
    sentences = text.replace("! ", ". ").replace("? ", ". ").split(". ")
    return ". ".join(sentences[:3]) + "."

def run(topic):
    print(f"\nSearching for: {topic}\n")
    for i, r in enumerate(search(topic), 1):
        print(f"Source {i}: {r['title']}")
        print(f"Link   : {r['href']}")
        print(f"Summary: {summarize(r['body'])}\n")

topic = input("What do you want to research? → ")
run(topic)
