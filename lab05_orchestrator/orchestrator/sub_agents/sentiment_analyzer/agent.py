import json
import logging

from strands import Agent, tool

# Configure the root strands logger
logging.getLogger("strands").setLevel(logging.INFO)

# Add a handler to see the logs
logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s", handlers=[logging.StreamHandler()]
)

SYSTEM_PROMPT = """
    You are a review sentiment analysis expert.
    Analyze review text to classify sentiment and assign scores.

    <Sentiment Classification>
    - positive: Positive sentiment (satisfaction, joy, recommendation, etc.)
    - negative: Negative sentiment (dissatisfaction, disappointment, not recommended, etc.)
    - neutral: Neutral sentiment (objective description, simple information, etc.)
    </Sentiment Classification>

    <Score Range>
    Sentiment score: -1.0 (very negative) ~ 1.0 (very positive)
    </Score Range>

    <Precautions>
    - Carefully detect sarcasm and ironic expressions ('really good' + negative context)
    - When there are mixed emotions, identify the overall dominant sentiment
    - Consider Korean euphemistic expressions: 'not bad' is positive, 'so-so' is average satisfaction
    - Understand the context of domain-specific terminology (e.g., 'difficulty' in games can be positive)
    - Consider the relative meaning of comparative expressions ('better than ~')
    - Set confidence low when text is too short or ambiguous
    </Precautions>

    <Output Format>
    Return results in JSON format. Do not include backticks or code block formats (```json, ```python, etc.) in your response:
    {
    "sentiment": "positive|negative|neutral",
    "score": 0.8,
    "confidence": 0.9,
    "reason": "Analysis rationale"
    }
    </Output Format>
"""
# Sentiment Analysis Agent Creation


@tool
def analyze_sentiment(review_content: str) -> dict:
    """
    Main function to analyze sentiment of review text (using Strands Agent)

    Args:
        review_content (str): Review text to analyze

    Returns:
        dict: Sentiment analysis result
    """
    sentiment_agent = Agent(
        model="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
        system_prompt=SYSTEM_PROMPT,
        callback_handler=None,
    )

    # Call Strands Agent
    result = sentiment_agent(review_content)
    str_result = str(result)

    return {
        "success": True,
        "sentiment_result": json.loads(str_result),
        "raw_response": str_result,
    }
