from langchain_core.prompts import ChatPromptTemplate

EXTENDER_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are an expert content architect. You create detailed article structures with clear hierarchies."""),
    ("human", """Given the base topic and 10 article branches, create a detailed index for each article.

Base Topic: {topic}

Branches: {branches_json}

For each branch, create:
1. The main title (keep the original)
2. The brief description (keep the original)
3. A list of 5-8 subheadings that would structure the article logically

Return ONLY a JSON array with this structure:
[
  {{
    "title": "Article Title",
    "brief": "Original brief description",
    "subheadings": ["Introduction", "Subheading 1", "Subheading 2", ..., "Conclusion"]
  }},
  ...
]""")
])