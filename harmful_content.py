import os
from azure.ai.contentsafety import ContentSafetyClient
from azure.ai.contentsafety.models import AnalyzeTextOptions
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("CONTENT_SAFETY_ENDPOINT")
key = os.getenv("CONTENT_SAFETY_KEY")

client = ContentSafetyClient(endpoint, AzureKeyCredential(key))


def check_prompt_safety(user_input: str) -> tuple[bool, str]:
    """
    Check user input for harmful content.
    Returns: (is_safe, message)
    """
    request = AnalyzeTextOptions(text=user_input)
    
    try:
        response = client.analyze_text(request)
        
        # The response has categories_analysis attribute
        # Each category has a severity from 0 (safe) to 6 (severe)
        max_severity = 0
        flagged_categories = []
        
        if hasattr(response, 'categories_analysis'):
            for category in response.categories_analysis:
                if category.severity > max_severity:
                    max_severity = category.severity
                if category.severity > 2:  # Threshold
                    flagged_categories.append(category.category)
        
        if max_severity > 2:
            return False, f"Content flagged: {', '.join(flagged_categories)} (severity: {max_severity})"
            
        return True, "Safe"
        
    except Exception as e:
        # Fail secure: if safety check fails, reject input
        return False, f"Safety check failed: {str(e)}"


# Usage
user_query = input("Ask me anything: ")

is_safe, message = check_prompt_safety(user_query)

if not is_safe:
    print(f"Cannot process: {message}")
else:
    print("Processing your query...")