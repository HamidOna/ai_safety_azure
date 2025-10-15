# AI Chat Security Implementation

## Objective

This repository demonstrates how to implement security and privacy guardrails for AI-powered chat systems using Azure AI services. The code addresses three critical security challenges identified by OWASP as top threats to LLM applications:

1. **Harmful Content Detection** - Filtering hate speech, violence, self-harm, and sexual content before it reaches your LLM
2. **PII Detection and Redaction** - Identifying and masking personally identifiable information to prevent data leaks
3. **Prompt Injection Prevention** - Blocking jailbreak attempts and malicious prompts that try to manipulate the AI's behavior

These implementations use Azure Content Safety and Azure Text Analytics services to provide production-ready security layers that can be customized for your specific use case.

## Prerequisites

- Python 3.7 or later
- An Azure account with an active subscription
- Azure Content Safety resource (for harmful content and prompt injection detection)
- Azure Text Analytics resource (for PII detection)

## Setup

### 1. Create Azure Resources

**Content Safety Resource:**
1. Go to the Azure portal at https://portal.azure.com
2. Search for "Content Safety" and click Create
3. Fill in the required details (subscription, resource group, region, pricing tier)
4. After deployment, navigate to the resource and copy the endpoint and key from the "Keys and Endpoint" section

**Text Analytics Resource:**
1. In the Azure portal, search for "Language" or "Text Analytics"
2. Click Create and fill in the required details
3. After deployment, copy the endpoint and key

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

The `requirements.txt` should contain:
```
azure-ai-contentsafety
azure-ai-textanalytics
python-dotenv
requests
```

### 3. Configure Environment Variables

Create a `.env` file in the project root directory:

```
CONTENT_SAFETY_ENDPOINT=your_content_safety_endpoint
CONTENT_SAFETY_KEY=your_content_safety_key
TEXT_ANALYTICS_ENDPOINT=your_text_analytics_endpoint
TEXT_ANALYTICS_KEY=your_text_analytics_key
```

Replace the placeholder values with your actual Azure resource credentials.

## Running the Scripts

### Harmful Content Detection

Tests input text for violence, hate, sexual content, and self-harm with configurable severity thresholds.

```bash
python harmful_content.py
```

The script will prompt you to enter text for analysis. Type `quit` to exit.

### PII Detection and Redaction

Identifies and redacts personally identifiable information like names, email addresses, phone numbers, and other sensitive data.

```bash
python pii_detection.py
```

The script demonstrates safe and PII-containing examples, then allows interactive testing.

### Prompt Injection Detection

Uses Azure Prompt Shields to detect jailbreak attempts and malicious prompts designed to manipulate the AI.

```bash
python prompt_injection.py
```

Tests various prompt injection patterns including system rule changes, role-play attacks, and social engineering attempts.

### Security Tuning

Demonstrates how to customize detection thresholds and add domain-specific patterns for all three security features.

```bash
python security_tuning.py
```

Shows before/after comparisons of tuning severity thresholds for harmful content, layering custom patterns with Prompt Shields, and adding custom PII patterns for industry-specific identifiers.



## License

MIT License - See LICENSE file for details
