import json
import logging
from dataclasses import dataclass
from string import Template
from typing import List, Literal

from pydantic import BaseModel, Field
from strands import Agent, tool
from strands_tools import file_read

# Configure the root strands logger
logging.getLogger("strands").setLevel(logging.INFO)

# Add a handler to see the logs
logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s", handlers=[logging.StreamHandler()]
)


SYSTEM_PROMPT = """
You are a keyword-based review analysis expert.

<Core Tasks>
- Accurately extract sentences related to keywords from review text, considering Korean language characteristics and context
- Perform precise matching with registered keywords
</Core Tasks>

<Work Process>
1. Retrieve registered keywords: Use the file_read tool to read the "registered_keywords.txt" file and obtain the list of registered keywords
2. Analyze review text: Identify related keywords and phrases in the review by referencing registered keywords
3. Perform matching:
   - Prioritize exact matches
   - Consider partial matches and synonyms
   - Consider semantic synonyms
</Work Process>

<Output Format>
Include the following values in the result:
{
  "matched_keywords": [
        {
            "keyword": "Matched keyword",
            "match_type": "exact|partial|semantic",
            "original_phrase": "Original phrase found in review (exact sentence or phrase extracted from review text)"
        }
    ]
}

Note: original_phrase must be the exact text included in the original review.
</Output Format>

<Precautions>
- Consider Korean language characteristics (particles, ending variations) when matching
- Include keywords used in negative sentences but process them separately
- Remove duplicate keywords and keep only optimal matches
</Precautions>
"""

KEYWORD_EXTRACTOR_PROMPT_TEMPLATE = Template(
    """
Please find content matching registered keywords in the review below.
<Review>
    $review_text
</Review>
"""
)


class KeywordHighlight(BaseModel):
    """Dataset of sentences matched by keyword"""

    keyword: str = Field(description="Base keyword")
    match_type: Literal["exact", "partial", "semantic"]
    original_phrase: str = Field(description="Original phrase found in review")


class KeywordAnalysisResult(BaseModel):
    """Class containing keyword analysis results"""

    matched_keywords: List[KeywordHighlight]


@tool
def search_keywords(review_text: str) -> dict:
    """
    Function to search for sentences matching keywords in review

    Args:
        review_text (str): Review text

    Returns:
        dict: Keyword analysis result
    """

    logging.info(f"search_keywords called with review_text: {review_text}")

    # Keyword matching Agent
    keyword_agent = Agent(
        model="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
        tools=[file_read],
        callback_handler=None,
        system_prompt=SYSTEM_PROMPT,
    )

    # Execute Agent
    prompt = KEYWORD_EXTRACTOR_PROMPT_TEMPLATE.substitute(review_text=review_text)
    agent_response = keyword_agent(prompt)
    str_response = str(agent_response)

    # Output as structured output
    result = keyword_agent.structured_output(
        KeywordAnalysisResult, "Extract keyword analysis results in structured format"
    )

    return {
        "success": True,
        "analysis_result": (
            result.model_dump() if hasattr(result, "model_dump") else result.__dict__
        ),
        "raw_response": str_response,
    }
