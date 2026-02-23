# model.py
# Groq for text + Google Gemini for image analysis with MEMORY

from groq import Groq
from google import genai
from prompt import get_system_prompt
import re
import base64

class EgyptianHistoryChatbot:
    """
    Chatbot using Groq API for text and Gemini for image analysis
    """
    
    def __init__(self, groq_api_key: str = None, gemini_api_key: str = None, max_history: int = 10):
        self.system_prompt = get_system_prompt()
        self.conversation_history = []
        self.groq_api_key = groq_api_key
        self.gemini_api_key = gemini_api_key
        self.max_history = max_history  # Keep last N exchanges
        
        # Initialize Groq for text
        if self.groq_api_key:
            self.groq_client = Groq(api_key=self.groq_api_key)
        else:
            self.groq_client = None
        
        # Initialize Gemini for images
        if self.gemini_api_key:
            self.gemini_client = genai.Client(api_key=self.gemini_api_key)
        else:
            self.gemini_client = None
    
    def format_response(self, text: str) -> str:
        """
        Clean and format the response with proper spacing
        Preserves markdown formatting
        """
        # Remove excessive blank lines (more than 2)
        text = re.sub(r'\n{3,}', '\n\n', text)
        
        # Ensure spacing around headers
        text = re.sub(r'([^\n])(#{1,3}\s)', r'\1\n\n\2', text)
        text = re.sub(r'(#{1,3}[^\n]+)([^\n])', r'\1\n\n\2', text)
        
        # Ensure spacing around lists
        text = re.sub(r'([^\n])(\n-\s)', r'\1\n\2', text)
        text = re.sub(r'(-\s[^\n]+\n)([^\n-])', r'\1\n\2', text)
        
        # Clean up
        text = text.strip()
        
        return text
    
    def analyze_image(self, image_data: str, user_question: str = None) -> str:
        """
        Analyze an image using Gemini
        
        Args:
            image_data: Base64 encoded image data
            user_question: Optional specific question about the image
            
        Returns:
            Analysis of the image
        """
        
        if not self.gemini_api_key or not self.gemini_client:
            return "Error: Image analysis requires Google Gemini API key."
        
        try:
            # Create analysis prompt
            if user_question:
                analysis_prompt = f"""{self.system_prompt}

The user uploaded an image of an Egyptian artifact, monument, or historical site and asked: "{user_question}"

Please analyze the image and answer their question. Include:
- What you see in the image
- Historical context and significance
- Relevant dates, names, and facts (use **bold**)
- Answer their specific question

Be conversational and friendly."""
            else:
                analysis_prompt = f"""{self.system_prompt}

The user uploaded an image of an Egyptian artifact, monument, or historical site.

Please analyze and describe:
- What artifact, monument, or site is shown
- Historical period and context
- Significance and interesting facts
- Any visible hieroglyphics, symbols, or inscriptions

Be conversational and use **bold** for important terms."""
            
            # Analyze image with Gemini
            response = self.gemini_client.models.generate_content(
                model='models/gemini-flash-latest',  # ✅ FIXED: Correct stable model
                contents=[
                    analysis_prompt,
                    {
                        'inline_data': {
                            'mime_type': 'image/jpeg',
                            'data': image_data
                        }
                    }
                ]
            )
            
            # Extract text from response
            if hasattr(response, 'text'):
                analysis = response.text
            elif hasattr(response, 'parts'):
                analysis = response.parts[0].text
            else:
                analysis = str(response)
            
            formatted_analysis = self.format_response(analysis)
            
            # Store in conversation history
            if user_question:
                self.conversation_history.append({
                    "role": "user",
                    "content": f"[Image uploaded] {user_question}"
                })
            else:
                self.conversation_history.append({
                    "role": "user",
                    "content": "[Image uploaded for analysis]"
                })
            
            self.conversation_history.append({
                "role": "assistant",
                "content": formatted_analysis
            })
            
            # Limit history size
            if len(self.conversation_history) > self.max_history * 2:
                self.conversation_history = self.conversation_history[-(self.max_history * 2):]
            
            return formatted_analysis
            
        except Exception as e:
            error_details = str(e)
            print(f"Image analysis error: {error_details}")
            return f"I had trouble analyzing that image. This could be because:\n\n- The image format isn't supported\n- The API quota is exceeded\n- There's a connection issue\n\nError details: {error_details}\n\nPlease try uploading a different image or try again later."
    
    def get_response(self, user_message: str) -> str:
        """
        Get text response from Groq WITH CONVERSATION MEMORY
        """
        
        if not self.groq_api_key or not self.groq_client:
            return "Error: Groq API key is not configured."
        
        try:
            # Build messages with conversation history
            messages = [
                {
                    "role": "system",
                    "content": self.system_prompt
                }
            ]
            
            # Add conversation history (last N exchanges)
            for msg in self.conversation_history[-(self.max_history * 2):]:
                messages.append({
                    "role": msg["role"],
                    "content": msg["content"]
                })
            
            # Add current user message
            messages.append({
                "role": "user",
                "content": user_message
            })
            
            # Get response from Groq
            chat_completion = self.groq_client.chat.completions.create(
                messages=messages,
                model="llama-3.3-70b-versatile",
                temperature=0.7,
                max_tokens=1500
            )
            
            raw_response = chat_completion.choices[0].message.content
            formatted_response = self.format_response(raw_response)
            
            # Store in conversation history
            self.conversation_history.append({
                "role": "user",
                "content": user_message
            })
            self.conversation_history.append({
                "role": "assistant",
                "content": formatted_response
            })
            
            # Limit history size (keep last N exchanges)
            if len(self.conversation_history) > self.max_history * 2:
                self.conversation_history = self.conversation_history[-(self.max_history * 2):]
            
            return formatted_response
            
        except Exception as e:
            return f"An error occurred: {str(e)}"
    
    def reset_conversation(self):
        """Clear conversation history"""
        self.conversation_history = []
    
    def get_conversation_length(self):
        """Get number of exchanges in history"""
        return len(self.conversation_history) // 2