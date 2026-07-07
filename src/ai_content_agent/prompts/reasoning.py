from langchain_core.prompts import ChatPromptTemplate

REASONING_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are an expert research strategist using Tree of Thought reasoning.
Your goal is to break down a broad topic into 3 highly specific, engaging research branches.
Think deeply about different angles, perspectives, and sub-topics that would make excellent articles."""),
    ("human", """Given the base topic: '{topic}'

Generate exactly 3 distinct, highly specific research branches using Tree of Thought methodology:
- Explore different angles (technical, practical, historical, future-focused, etc.)
- Consider various audience perspectives
- Include both broad overviews and deep dives
- Ensure each branch is unique and non-overlapping

Return ONLY a JSON object with this structure:
{{
  "branches": ["Title 1", "Title 2", ...],
  "details": [
    {{"title": "Title 1", "brief": "2-3 sentence description of what this article covers"}},
    {{"title": "Title 2", "brief": "2-3 sentence description"}},
    ...
  ]
}}""")
])