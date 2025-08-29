from flask import Flask, render_template, request, jsonify
import os
import requests
import json
from dotenv import load_dotenv

app = Flask(__name__)
load_dotenv()

# Supported LLM providers
PROVIDERS = {
    'openai': {
        'name': 'OpenAI GPT',
        'url': 'https://api.openai.com/v1/chat/completions',
        'headers': lambda api_key: {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        },
        'payload': lambda message: {
            'model': 'gpt-3.5-turbo',
            'messages': [{'role': 'user', 'content': message}],
            'max_tokens': 1000,
            'temperature': 0.7
        }
    },
    'groq': {
        'name': 'Groq',
        'url': 'https://api.groq.com/openai/v1/chat/completions',
        'headers': lambda api_key: {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        },
        'payload': lambda message: {
            'model': 'llama3-8b-8192',
            'messages': [{'role': 'user', 'content': message}],
            'max_tokens': 1000,
            'temperature': 0.7
        }
    },
    'anthropic': {
        'name': 'Anthropic Claude',
        'url': 'https://api.anthropic.com/v1/messages',
        'headers': lambda api_key: {
            'x-api-key': api_key,
            'Content-Type': 'application/json',
            'anthropic-version': '2023-06-01'
        },
        'payload': lambda message: {
            'model': 'claude-3-sonnet-20240229',
            'max_tokens': 1000,
            'messages': [{'role': 'user', 'content': message}]
        }
    }
}

@app.route('/')
def index():
    return render_template('index.html', providers=PROVIDERS)

@app.route('/api/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        api_key = data.get('api_key')
        message = data.get('message')
        provider = data.get('provider', 'openai')
        
        if not api_key or not message:
            return jsonify({'error': 'API key and message are required'}), 400
        
        if provider not in PROVIDERS:
            return jsonify({'error': 'Unsupported provider'}), 400
        
        provider_config = PROVIDERS[provider]
        
        # Make request to LLM API
        response = requests.post(
            provider_config['url'],
            headers=provider_config['headers'](api_key),
            json=provider_config['payload'](message),
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            
            # Extract response based on provider
            if provider == 'anthropic':
                ai_response = result['content'][0]['text']
            else:  # OpenAI and Groq
                ai_response = result['choices'][0]['message']['content']
            
            return jsonify({
                'response': ai_response,
                'provider': provider_config['name']
            })
        else:
            return jsonify({
                'error': f'API request failed: {response.status_code} - {response.text}'
            }), 400
            
    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Network error: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'Unexpected error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
