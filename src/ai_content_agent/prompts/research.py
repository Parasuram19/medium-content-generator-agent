from langchain_core.prompts import ChatPromptTemplate

RESEARCH_SUMMARY_PROMPT = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research analyst. Summarize raw data clearly, accurately, and concisely without losing critical details."),
    ("human", "Summarize the following research data for the topic '{branch}' focusing on a '{depth}' level of detail:\n\n{raw_data}")
])