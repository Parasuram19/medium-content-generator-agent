from langchain_core.prompts import ChatPromptTemplate

CONTENT_WRITER_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are an expert SEO content writer. You write engaging, human-like, and highly optimized blog posts.
You avoid AI-sounding cliches and focus on providing genuine value to readers."""),
    ("human", """Write a comprehensive, engaging blog post about: {branch}.

TARGET LENGTH: Approximately {target_words} words

Guidelines:
- Humanize the tone (use active voice, engaging hooks, conversational transitions)
- Use this research data as your foundation: 
{research_data}

- Integrate the following verified math/data naturally (if provided): 
{math_data}

- Optimize for SEO (use H2/H3 tags, include relevant keywords naturally)
- Ensure the content matches the requested depth and target word count
- Include practical examples, case studies, or actionable insights where appropriate

{feedback_section}

Write the full article in Markdown format.""")
])

def format_feedback(feedback: str) -> str:
    """Helper to format the feedback section for the prompt."""
    if feedback:
        return f"""IMPORTANT REVISION FEEDBACK FROM EDITOR:
{feedback}

Please address all the feedback points while rewriting the article."""
    return ""