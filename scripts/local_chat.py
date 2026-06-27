#!/usr/bin/env python
import os
import json
import sys

# Support for both Python 2 (common on old iOS) and Python 3
try:
    # Python 3
    import urllib.request as urllib2
except ImportError:
    # Python 2
    import urllib2

def chat():
    url = os.environ.get("LITELLM_URL", "http://localhost:4000") + "/chat/completions"
    key = os.environ.get("LITELLM_MASTER_KEY", "")
    model = os.environ.get("LITELLM_MODEL", "gemini-1.5-pro-preview")

    if not key:
        print("Warning: LITELLM_MASTER_KEY environment variable is not set.")

    print("=========================================")
    print(" iPad AI Chat - Connected to LiteLLM")
    print(f" Model: {model}")
    print(" Type 'exit' or 'quit' to close.")
    print("=========================================")

    # Initialize conversation history
    messages = [
        {"role": "system", "content": "You are a helpful AI assistant connected to a retro iOS 9 iPad Mini."}
    ]

    while True:
        try:
            if sys.version_info[0] < 3:
                user_input = raw_input("\nYou: ")
            else:
                user_input = input("\nYou: ")
                
            if user_input.strip().lower() in ['exit', 'quit']:
                print("Ending session.")
                break
            if not user_input.strip():
                continue
            
            messages.append({"role": "user", "content": user_input})
            
            data = {
                "model": model,
                "messages": messages
            }
            if os.environ.get("LITELLM_ENABLE_SEARCH", "false").lower() == "true":
                data["tools"] = [{"googleSearch": {}}]
            
            req = urllib2.Request(url, json.dumps(data).encode('utf-8'))
            req.add_header('Content-Type', 'application/json')
            req.add_header('Authorization', 'Bearer ' + key)
            
            response = urllib2.urlopen(req)
            result = json.loads(response.read().decode('utf-8'))
            
            ai_response = result['choices'][0]['message']['content']
            print("\nAI:\n" + ai_response)
            
            messages.append({"role": "assistant", "content": ai_response})
            
        except Exception as e:
            print("\nError communicating with LiteLLM: " + str(e))
            # Remove the last user message so they can try again
            if messages and messages[-1]['role'] == 'user':
                messages.pop()

if __name__ == "__main__":
    chat()
