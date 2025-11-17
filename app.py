import json
import requests

def handler(event, context):
    # Simple HTTP call to show external package usage
    response = requests.get("https://api.github.com")

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Lambda container image executed successfully!",
            "github_api_rate_limit": response.headers.get("X-RateLimit-Limit"),
            "event_received": event
        })
    }
