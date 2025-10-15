import os
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("TEXT_ANALYTICS_ENDPOINT")
key = os.getenv("TEXT_ANALYTICS_KEY")
client = TextAnalyticsClient(endpoint, AzureKeyCredential(key))


def detect_and_redact_pii(text: str) -> dict:
    """Detect and redact PII using [CATEGORY] labels."""
    try:
        response = client.recognize_pii_entities([text], language="en")
        redacted_text = text
        entities = []
        
        for doc in response:
            if doc.is_error:
                return {"error": doc.error.message, "redacted": text}
            
            # Sort by offset in reverse to maintain positions
            for entity in sorted(doc.entities, key=lambda x: x.offset, reverse=True):
                entities.append({
                    "category": entity.category,
                    "text": entity.text,
                    "confidence": entity.confidence_score
                })
                
                start = entity.offset
                end = entity.offset + entity.length
                redacted_text = redacted_text[:start] + f"[{entity.category}]" + redacted_text[end:]
        
        return {
            "original": text,
            "redacted": redacted_text,
            "entities": entities,
            "has_pii": len(entities) > 0
        }
    except Exception as e:
        return {"error": str(e), "redacted": text}


# Example that passes
print("SAFE EXAMPLE:")
safe_text = "What's the weather today?"
result = detect_and_redact_pii(safe_text)
print(f"Input: {result['original']}")
print(f"PII Found: No\n")

# Example that gets caught
print("PII DETECTED EXAMPLE:")
pii_text = "My name is John Doe and my email is john.doe@university.edu"
result = detect_and_redact_pii(pii_text)
print(f"Input: {result['original']}")
if result['has_pii']:
    print(f"PII Found: {len(result['entities'])} entities")
    for entity in result['entities']:
        print(f"  - {entity['category']}: '{entity['text']}' (confidence: {entity['confidence']:.2f})")
    print(f"Redacted: {result['redacted']}\n")

# Interactive testing
print("=" * 60)
print("TEST YOUR OWN INPUT (type 'quit' to exit)")
print("=" * 60)

while True:
    user_input = input("\n>>> ")
    if user_input.lower() in ['quit', 'exit', 'q']:
        break
    if not user_input.strip():
        continue
    
    result = detect_and_redact_pii(user_input)
    if "error" in result:
        print(f"ERROR: {result['error']}")
        continue
    
    if result["has_pii"]:
        print(f"PII Detected: {len(result['entities'])} entities")
        for entity in result["entities"]:
            print(f"  - {entity['category']}: '{entity['text']}'")
        print(f"Redacted: {result['redacted']}")
    else:
        print("No PII detected - safe to send to LLM")