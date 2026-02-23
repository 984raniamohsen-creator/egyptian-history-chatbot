from google import genai


GEMINI_API_KEY =GEMINI_API_KEY

try:
    client = genai.Client(api_key=GEMINI_API_KEY)
    
    print("=" * 60)
    print("Available Gemini Models:")
    print("=" * 60)
    
    models = client.models.list()
    
    for model in models:
        print(f"\nModel Name: {model.name}")
        if hasattr(model, 'display_name'):
            print(f"Display Name: {model.display_name}")
        if hasattr(model, 'description'):
            print(f"Description: {model.description}")
        if hasattr(model, 'supported_generation_methods'):
            print(f"Supported Methods: {model.supported_generation_methods}")
        print("-" * 60)
    
except Exception as e:
    print(f"Error: {e}")