import json
import os
import re
import threading
import time
from typing import Any, Dict, List, Optional

import logging
from strands import Agent, tool
from strands_tools import image_reader

# Configure the root strands logger
logging.getLogger("strands").setLevel(logging.INFO)

# Add a handler to see the logs
logging.basicConfig(
    format="%(levelname)s | %(name)s | %(message)s", handlers=[logging.StreamHandler()]
)

PROFANITY_PROMPT = """
    Please check if the review content contains inappropriate expressions:

    Moderation Criteria:
    1. Profanity, vulgar language, aggressive language
    2. Sexual, explicit expressions
    3. Hate speech, discriminatory expressions
    4. Threatening, violent expressions
    5. Spam, advertising content

    Please judge considering the subtle nuances and context of Korean language.

    You must respond only in the following JSON format. Do not include backticks or code block formats (```json, ```python, etc.) in your response:
    {
        "is_appropriate": true/false,
        "confidence": 0.0-1.0,
        "detected_issues": ["Detected issues"],
        "severity": "low/medium/high",
        "reason": "Judgment rationale"
    }
    """

IMAGE_MATCH_PROMPT = """
    Please analyze whether the image is related to the product:

    Judge based on the following criteria:
    1. Does the image show the product or related products?
    2. Does the image match the product category?
    3. Is the image appropriate for product review?

    Please respond only in the following JSON format. Do not include backticks or code block formats (```json, ```python, etc.) in your response:
    {
        "is_related": true/false,
        "confidence": 0.0-1.0,
        "reason": "Judgment rationale",
        "detected_objects": ["Main objects detected in image"]
    }
    """

RATING_CONSISTENCY_PROMPT = """
    Please analyze whether the review's rating and content are consistent:

    Please judge based on the following criteria:
    1. Overall sentiment of review content (positive/negative/neutral)
    2. Consistency between rating and sentiment
    3. Consider sarcasm, irony, mixed emotions
    4. Understand Korean context and nuances

    Judgment Criteria:
    - Rating 4-5 points: Expect positive content
    - Rating 1-2 points: Expect negative content
    - Rating 3 points: Expect neutral content

    Please respond only in the following JSON format. Do not include backticks or code block formats (```json, ```python, etc.) in your response:
    {
        "content_sentiment": "positive/negative/neutral",
        "sentiment_confidence": 0.0-1.0,
        "is_consistent": true/false,
        "reason": "Judgment rationale",
        "detected_emotions": ["Detected emotions or expressions"]
    }
"""


@tool
def check_profanity(content: str) -> Any:
    """
    Check review content for explicit/profane expressions.

    Args:
        content (str): Review content to check

    Returns:
        Any: Check result
    """
    profanity_agent = Agent(
        model="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
        system_prompt=PROFANITY_PROMPT,
    )
    return profanity_agent(
        f"Please check the following review content for explicit/profane expressions. <review_content>{content}</review_content>"
    )


@tool
def check_image_product_match(image_path: str, product_data: Dict) -> Any:
    """
    Verify relevance between uploaded image in review and actual product.

    Args:
        media_files (List[Dict]): Uploaded media file information
        product_data (Dict): Product information

    Returns:
        Any: Matching check result
    """
    try:
        if not image_path or not os.path.exists(image_path):
            return {
                "status": "SKIP",
                "reason": "No uploaded image.",
                "confidence": 1.0,
            }
        image_match_agent = Agent(
            model="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
            system_prompt=IMAGE_MATCH_PROMPT,
            tools=[image_reader],
        )

        return image_match_agent(
            f"Please check the relevance between the following image and product information. <image_path>{image_path}</image_path> <product_data>{product_data}</product_data>"
        )
    except Exception as e:
        return {"status": "ERROR", "reason": str(e), "confidence": 1.0}


@tool
def check_rating_consistency(rating: int, content: str) -> Any:
    """
    Analyze consistency between rating and review content.

    Args:
        rating (int): Rating (1-5)
        content (str): Review content

    Returns:
        Dict[str, Any]: Consistency check result
    """
    rating_consistency_agent = Agent(
        model="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
        system_prompt=RATING_CONSISTENCY_PROMPT,
    )
    return rating_consistency_agent(
        f"Please analyze the consistency between the following rating and review content. <rating>{rating}</rating> <review_content>{content}</review_content>"
    )
