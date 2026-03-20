from langchain_community.llms import Ollama
from tools.search import web_search
from tools.scraper import scrape_website


class WebSearchAgent:
    def __init__(self):
        self.llm = Ollama(
            model="llama3",
            temperature=0
        )

    def run(self, query: str):
        print("\n[AGENT] Starting search...\n")

        # 🔍 Step 1: Search
        results = web_search(query)

        if not results:
            return "No search results found."

        contents = []
        sources = []

        # 🌐 Step 2: Scrape top 3
        for r in results[:3]:
            url = r["url"]
            print(f"[SCRAPE] {url}")

            text = scrape_website(url)

            if text:
                contents.append(text)
                sources.append(url)

        if not contents:
            return "Could not extract useful content."

        combined_content = "\n\n".join(contents)

        # 🧠 Step 3: LLM Answer
        prompt = f"""
You are a factual assistant.

Answer the question using ONLY the information below.

Question:
{query}

Content:
{combined_content}

Instructions:
- Give a clear and correct answer
- Keep it concise but informative
- Do NOT hallucinate
- If not found, say "Not found"

Answer:
"""

        answer = self.llm.invoke(prompt)

        # 📚 Add sources
        source_text = "\n\nSources:\n" + "\n".join(sources)

        return answer + source_text