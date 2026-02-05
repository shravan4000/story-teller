# 📖 Bedtime Story Teller

A magical web application that generates custom bedtime stories for children using AI.

## ✨ Features
- **AI-Powered**: Generates unique stories using Gemini, OpenAI, or Claude.
- **Magical UI**: Gradient backgrounds, sparkle animations, and glassmorphism design.
- **Customizable**: Choose characters (or create your own), settings, and themes.
- **Extensible Architecture**: Easily add new AI providers.

## 🚀 Quick Start

1.  **Clone the repository**
2.  **Set up the environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```
3.  **Configure API Keys**:
    - Copy `.env.example` to `.env`.
    - Set `LLM_PROVIDER` to your preferred AI (e.g., `gemini`, `openai`, `claude`).
    - Add the corresponding API Key.
    ```ini
    LLM_PROVIDER=gemini
    GOOGLE_API_KEY=your_gemini_key
    ```
4.  **Run the App**:
    ```bash
    python app.py
    ```
5.  **Enjoy**: Open [http://127.0.0.1:5000](http://127.0.0.1:5000).

## 🧩 Architecture & Extensions

The application uses a **Provider Pattern** to be AI-agnostic. Logic resides in `services/llm_factory.py`.

### Supported Providers
- **Gemini** (`gemini-3-flash-preview`)
- **OpenAI** (`gpt-3.5-turbo`)
- **Claude** (`claude-3-opus`)

### How to Add a New Provider
1.  **Open** `services/llm_factory.py`.
2.  **Create a class** that inherits from `LLMProvider`.
3.  **Implement** the `generate_story(self, prompt: str)` method.
    ```python
    class MyCustomProvider(LLMProvider):
        def generate_story(self, prompt: str) -> str:
            # Call your local API or other service here
            return "Generated story..."
    ```
4.  **Update** the `get_llm_provider()` factory to return your new class.
5.  **Update** `.env` to select your new provider.

## 🛠 Tech Stack
- **Backend**: Python (Flask)
- **Frontend**: HTML5, Vanilla CSS, JavaScript
- **AI Integration**: `google-generativeai`, `openai`, `anthropic` SDKs.
