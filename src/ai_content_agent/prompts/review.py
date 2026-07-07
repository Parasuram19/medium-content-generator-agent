from langchain_core.prompts import ChatPromptTemplate

REVIEWER_PROMPT = ChatPromptTemplate.from_messages([
    ("system", "You are a strict editorial reviewer. You evaluate content based on SEO, tone, and accuracy. You are highly critical of AI-generated fluff."),
    ("human", """Review the following blog post.
Evaluate it on: SEO optimization, human-like tone, and accurate integration of math/data.

Return your response ONLY as a JSON object with the following keys:
- "score" (integer 1-10)
- "feedback" (string)
- "pass" (boolean, true if score >= 8)

Content: 
{content}""")
])