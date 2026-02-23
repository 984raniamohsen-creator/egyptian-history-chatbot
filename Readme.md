# 🏺 Egyptian History Chatbot

An AI-powered conversational assistant specialized in Egyptian history with advanced image analysis capabilities for artifacts, monuments, and hieroglyphics.

![Egyptian History](https://img.shields.io/badge/History-Ancient%20Egypt-gold)
![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115.0-green)
![Status](https://img.shields.io/badge/Status-Active-success)

##  Features

-  **Conversational AI**: Natural conversations about 5,000 years of Egyptian history
-  **Image Analysis**: Upload photos of pyramids, temples, artifacts, and hieroglyphics
-  **Conversation Memory**: Remembers context for follow-up questions
-  **Beautiful Formatting**: Markdown-rendered responses with proper structure
-  **Web Interface**: User-friendly chat interface with image upload
-  **Fast & Responsive**: Powered by Groq's Llama 3.3 70B and Google Gemini

##  Technology Stack

**Backend:**
- FastAPI (Python web framework)
- Groq API (Llama 3.3 70B for text conversations)
- Google Gemini 1.5 Flash (for image analysis)

**Frontend:**
- HTML5, CSS3, JavaScript
- Marked.js (markdown rendering)

**APIs:**
- Groq: Text generation and conversation
- Google Gemini: Image recognition and analysis

##  Prerequisites

- Python 3.8 or higher
- Groq API Key ([Get it here](https://console.groq.com/))
- Google Gemini API Key ([Get it here](https://aistudio.google.com/apikey))

##  Installation

### 1. Clone the Repository
```bash
git clone https://github.com/984raniamohsen-creator/egyptian-history-chatbot.git
cd egyptian-history-chatbot
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
GEMINI_API_KEY=your_gemini_api_key_here
```

**⚠️ Important:** Never commit your `.env` file to GitHub!

### 4. Run the Application

Start the FastAPI backend server:
```bash
uvicorn main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`

### 5. Open the Frontend

Open `index.html` in your web browser, or serve it with:
```bash
python -m http.server 3000
```

Then visit `http://localhost:3000`

## 📁 Project Structure
```
egyptian-history-chatbot/
├── main.py                 # FastAPI backend server
├── model.py                # Chatbot logic (Groq + Gemini integration)
├── prompt.py               # System prompts and instructions
├── index.html              # Frontend chat interface
├── requirements.txt        # Python dependencies
├── .env                    # API keys (NOT in repo)
├── .env.example            # Template for environment variables
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

##  Usage

### Text Conversations

Simply type your question about Egyptian history:
```
"Tell me about the pyramids"
"Who was Cleopatra?"
"Explain the New Kingdom period"
"How were mummies made?"
```

### Image Analysis

1. Click the **"📷 Upload Image"** button
2. Select an image of an Egyptian artifact, monument, or hieroglyphics
3. Optionally add a question about the image
4. Click **"Send"**

The chatbot will analyze the image and provide historical context!

### Conversation Memory

The chatbot remembers your conversation:
```
You: "Tell me about King Narmer"
Bot: [Explains about King Narmer]

You: "What was his full name?"
Bot: [Remembers you're talking about Narmer and continues]
```

##  What It Covers

- **Ancient Egypt**: All dynasties (Old, Middle, New Kingdoms)
- **Famous Pharaohs**: Tutankhamun, Ramesses II, Cleopatra, Hatshepsut
- **Monuments**: Pyramids, Sphinx, temples (Karnak, Luxor, Abu Simbel)
- **Daily Life**: Food, clothing, jobs, family structure
- **Religion**: Gods, mythology, afterlife beliefs
- **Archaeology**: Discoveries, excavations, mummies
- **Greco-Roman Period**: Ptolemaic dynasty, Roman Egypt
- **Islamic Egypt**: Medieval Cairo, Mamluks, Ottoman period
- **Modern Egypt**: Independence, Suez Canal, contemporary history

##  Security Notes

- **Never commit API keys** to version control
- Keep your `.env` file private
- Add `.env` to `.gitignore`
- Regenerate keys if accidentally exposed
- Use environment variables for all sensitive data

##  API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Root endpoint with API info |
| `/chat` | POST | Send text message |
| `/analyze-image` | POST | Upload and analyze image |
| `/reset` | POST | Reset conversation history |
| `/health` | GET | Health check |

### Example API Usage

**Text Chat:**
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "Tell me about pyramids"}'
```

**Image Analysis:**
```bash
curl -X POST "http://localhost:8000/analyze-image" \
  -F "image=@pyramid.jpg" \
  -F "question=What pyramid is this?"
```

##  Troubleshooting

### Image Upload Fails

- **Check API keys**: Ensure `GEMINI_API_KEY` is set correctly
- **Check image format**: Use JPG, PNG, or JPEG
- **Check API quota**: Verify you haven't exceeded Gemini API limits
- **Check console**: Look at terminal output for error details

### Chatbot Doesn't Remember Context

- **Restart server**: `uvicorn main:app --reload`
- **Check conversation history**: Use `/reset` endpoint to clear

### Server Won't Start

- **Check port**: Make sure port 8000 is not in use
- **Check dependencies**: Run `pip install -r requirements.txt` again
- **Check Python version**: Ensure Python 3.8+

##  Example Queries

**Ancient Egypt:**
- "How were the pyramids built?"
- "Tell me about daily life in ancient Egypt"
- "What tools did ancient Egyptians use?"

**Famous Figures:**
- "Who was Tutankhamun?"
- "Tell me about Cleopatra's relationships with Rome"
- "What did Ramesses II accomplish?"

**Archaeology:**
- "When was King Tut's tomb discovered?"
- "What is the Rosetta Stone?"
- "How does mummification work?"

**Image Queries:**
- Upload pyramid image: "What pyramid is this?"
- Upload hieroglyphics: "Can you translate this?"
- Upload artifact: "What is this object used for?"

##  Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

##  License

This project is for educational purposes. 

## 👥 Authors

**Your Name** - *Initial work* - [Your GitHub](https://github.com/YOUR_USERNAME)

##  Acknowledgments

- **Groq** for providing fast Llama 3.3 70B API access
- **Google** for Gemini vision API
- **Ancient Egyptian scholars and Egyptologists** for preserving this knowledge
- **FastAPI** for the excellent Python web framework

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**Made with ❤️ for Egyptian History Enthusiasts** 🏛️