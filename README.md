# LLM Chat Application

A modern web-based chat application that allows you to interact with various Large Language Models (LLMs) using your own API keys.

## Features

- 🚀 **Multi-Provider Support**: Works with OpenAI GPT, Groq, and Anthropic Claude
- 🔐 **Secure API Key Input**: Your API keys are never stored, only used for requests
- 💬 **Real-time Chat Interface**: Modern, responsive chat UI with typing indicators
- 📱 **Mobile Responsive**: Works perfectly on desktop and mobile devices
- 🎨 **Beautiful UI**: Clean, modern design with smooth animations

## Supported LLM Providers

1. **OpenAI GPT** - Uses GPT-3.5-turbo model
2. **Groq** - Uses Llama3-8b-8192 model (fast inference)
3. **Anthropic Claude** - Uses Claude-3-Sonnet model

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirement.txt
```

### 2. Get API Keys

You'll need API keys from at least one of the supported providers:

- **OpenAI**: Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
- **Groq**: Get your API key from [Groq Console](https://console.groq.com/)
- **Anthropic**: Get your API key from [Anthropic Console](https://console.anthropic.com/)

### 3. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## How to Use

1. **Open the Application**: Navigate to `http://localhost:5000` in your browser
2. **Enter API Key**: Paste your API key in the "API Key" field
3. **Select Provider**: Choose your preferred LLM provider from the dropdown
4. **Start Chatting**: Type your message and press Enter or click the send button

## API Key Security

- Your API keys are never stored on the server
- Keys are only used for making requests to the LLM providers
- Keys are not logged or saved anywhere
- Each request uses the key temporarily and then discards it

## File Structure

```
├── app.py              # Main Flask application
├── templates/
│   └── index.html      # Web interface template
├── requirement.txt     # Python dependencies
└── README.md          # This file
```

## Customization

### Adding New Providers

To add support for a new LLM provider, edit the `PROVIDERS` dictionary in `app.py`:

```python
'new_provider': {
    'name': 'Provider Name',
    'url': 'https://api.provider.com/v1/chat/completions',
    'headers': lambda api_key: {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    },
    'payload': lambda message: {
        'model': 'model-name',
        'messages': [{'role': 'user', 'content': message}],
        'max_tokens': 1000,
        'temperature': 0.7
    }
}
```

### Modifying Models

You can change the default models by modifying the `payload` function in the `PROVIDERS` dictionary:

- **OpenAI**: Change `'gpt-3.5-turbo'` to `'gpt-4'` or other models
- **Groq**: Change `'llama3-8b-8192'` to other available models
- **Anthropic**: Change `'claude-3-sonnet-20240229'` to other Claude models

## Troubleshooting

### Common Issues

1. **"API request failed"**: Check your API key and ensure it's valid
2. **"Network error"**: Check your internet connection
3. **"Unsupported provider"**: Make sure you're using a supported provider

### Error Messages

- **401 Unauthorized**: Invalid API key
- **429 Too Many Requests**: Rate limit exceeded
- **500 Internal Server Error**: Server-side issue

## Development

### Running in Development Mode

The application runs in debug mode by default. For production, set:

```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

### Environment Variables

You can use a `.env` file to set environment variables:

```
FLASK_ENV=development
FLASK_DEBUG=1
```

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to submit issues and enhancement requests!
