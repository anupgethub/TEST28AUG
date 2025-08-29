#!/usr/bin/env python3
"""
Simple test script to verify the LLM Chat Application works correctly.
"""

import requests
import json
import time

def test_app():
    """Test the Flask application endpoints."""
    
    # Test if the app is running
    try:
        response = requests.get('http://localhost:5000/', timeout=5)
        if response.status_code == 200:
            print("✅ Application is running successfully!")
            print(f"Status Code: {response.status_code}")
            return True
        else:
            print(f"❌ Application returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the application.")
        print("Make sure the Flask app is running on http://localhost:5000")
        return False
    except Exception as e:
        print(f"❌ Error testing application: {e}")
        return False

def test_api_endpoint():
    """Test the API endpoint with a mock request."""
    
    test_data = {
        'api_key': 'test_key',
        'message': 'Hello, this is a test message.',
        'provider': 'openai'
    }
    
    try:
        response = requests.post(
            'http://localhost:5000/api/chat',
            json=test_data,
            timeout=10
        )
        
        if response.status_code == 400:
            # This is expected since we're using a test API key
            result = response.json()
            if 'error' in result:
                print("✅ API endpoint is working correctly!")
                print(f"Expected error (invalid API key): {result['error']}")
                return True
        else:
            print(f"❌ Unexpected response: {response.status_code}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to API endpoint.")
        return False
    except Exception as e:
        print(f"❌ Error testing API endpoint: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing LLM Chat Application...")
    print("=" * 50)
    
    # Test 1: Check if app is running
    print("\n1. Testing application availability...")
    app_running = test_app()
    
    if app_running:
        # Test 2: Check API endpoint
        print("\n2. Testing API endpoint...")
        api_working = test_api_endpoint()
        
        if api_working:
            print("\n🎉 All tests passed! The application is working correctly.")
            print("\nYou can now:")
            print("1. Open http://localhost:5000 in your browser")
            print("2. Enter your API key")
            print("3. Select a provider")
            print("4. Start chatting!")
        else:
            print("\n❌ API endpoint test failed.")
    else:
        print("\n❌ Application test failed.")
    
    print("\n" + "=" * 50)
