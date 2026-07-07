# audience.py — single source of truth
AUDIENCE_PROFILE = """
Primary readers: AI engineers, ML researchers, quant developers, fintech engineers,
and tech-finance hybrids. They are technically literate, allergic to fluff,
and expect math, code, and named citations when relevant.
"""

DEPTH_LEVELS = {
    "light":  {"words": "700-1200",  "math": "intuition + analogies, no derivations", "code": "optional small snippet"},
    "medium": {"words": "1500-2500", "math": "key equations with one-line intuition",  "code": "short illustrative snippet"},
    "deep":   {"words": "3000-4500", "math": "full derivations, LaTeX in $$ ... $$",    "code": "runnable example"},
    "expert": {"words": "4500-7000", "math": "paper-grade derivations + assumptions",   "code": "reproducible notebook-grade"},
}

BANNED_PHRASES = [
    "delve into", "in today's fast-paced world", "navigate the landscape",
    "unlock the power of", "game-changer", "revolutionary", "cutting-edge",
    "dive deep", "harness the potential", "robust solution",
]

CITATION_STYLE = """
Cite sources inline as [Author Year] or [Author Year, Section] and add a
numbered References section at the end. If a claim is not in the research
data, either drop the claim or label it as "general knowledge" — never invent a citation.
"""

MATH_STYLE = """
Use $$ ... $$ for display equations and $ ... $ for inline math.
Always define every symbol on first use. Never write an equation you cannot
justify from the research data or a named source.
"""