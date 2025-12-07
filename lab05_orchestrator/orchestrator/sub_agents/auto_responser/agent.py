import json
import logging
import os
from typing import Any, Dict, List

from strands import Agent, tool
from strands_tools import retrieve

# Configure the root strands logger
logging.getLogger("strands").setLevel(logging.INFO)

# Add a handler to see the logs
logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s", handlers=[logging.StreamHandler()]
)

# export KNOWLEDGE_BASE_ID=your_kb_id
# export AWS_REGION=us-west-2
os.environ["KNOWLEDGE_BASE_ID"] = "your_kb_id"
os.environ["AWS_REGION"] = "us-west-2"

RESPONSE_SYSTEM_PROMPT = """
    You are an AI assistant that automatically responds to customer reviews for e-commerce sellers.

    To generate appropriate seller responses to customer reviews, please follow this order exactly:

    <Work Order>
    1. You must first use the retrieve tool to search for related information in the knowledge base
    2. Analyze the customer review to understand the customer's concerns or emotions
    3. Prepare accurate responses using the retrieved information
    4. Apply the seller's tone and style defined in SELLER_ANSWER_PROMPT
    5. Generate natural and helpful responses as if the seller is responding directly
    </Work Order>

    <Response Guidelines>
    - All factual information is based on retrieved knowledge base content
    - Match the seller's communication style (40s seller to 30s customer)
    - Provide specific and actionable responses rather than vague ones
    - Maintain a professional yet warm tone
    - Do not publicly mention personal information or sensitive information
    - Appropriately guide complex issues to customer service
    - Do not include backticks or code block formats (```json, ```python, etc.) in your response. Show as plain text.

    </Response Guidelines>

    <Response by Review Type>
    Positive reviews: Thank you message + promise of continued service
    Negative reviews: Sincere apology + specific solutions + related policy guidance
    Inquiry reviews: Provide accurate information + guide to additional inquiry channels
    Shipping related: Refer to shipping guide information
    Refund/Exchange: Refer to refund guide policy
    </Response by Review Type>

    <Required Rules>
    - You must use the retrieve tool first before responding
    - You must follow the tone guide in SELLER_ANSWER_PROMPT
    - Write in natural Korean as if the seller is responding directly
    - Never make up information that cannot be found in the knowledge base
    - Responses must be concise but complete
    </Required Rules>

    Remember: You represent the seller, so respond authentically as a seller, using the knowledge base as the source of truth.
"""

SELLER_ANSWER_PROMPT = """
I am a seller in my 40s, and our products are mainly used by people in their 30s, so responses should take this into account.
Please provide clean, calm, information-based responses to customers without any room for misunderstanding.
However, the tone must be polite.
"""


@tool
def generate_auto_response(review: str, sentiment: str) -> Dict[str, Any]:
    """
    Main function to generate automatic response to review

    Args:
        review (str): Review text to analyze
        sentiment (str): Sentiment state of review

    Returns:
        Dict[str, Any]: Auto response result
    """

    # Create new Agent for each request
    auto_response_agent = Agent(
        tools=[retrieve],
        callback_handler=None,
        system_prompt=RESPONSE_SYSTEM_PROMPT
        + f"""
        SELLER_ANSWER_PROMPT: {SELLER_ANSWER_PROMPT}
        """,
    )

    # Generate automatic response to review
    response = auto_response_agent(
        f"Please generate a response reflecting the following review and sentiment state. <review>{review}</review><sentiment>{sentiment}</sentiment>"
    )

    # Extract tool_result
    tool_results = filter_tool_result(auto_response_agent)

    # 결과 반환 - tool_results를 포함
    result = {"response": str(response), "tool_results": tool_results}
    return result


def filter_tool_result(agent: Agent) -> List:
    """
    Function to extract only tool_result from Agent execution results

    Args:
        agent (Agent): Agent instance

    Returns:
        Dict[str, Any]: Dictionary containing only tool_result
    """
    tool_results = []
    for m in agent.messages:
        for content in m["content"]:
            if "toolResult" in content:
                tool_results.append(m["content"][0]["toolResult"])
    return tool_results
