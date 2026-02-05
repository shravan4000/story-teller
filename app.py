from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate_story', methods=['POST'])
def generate_story():
    data = request.json
    character = data.get('character')
    setting = data.get('setting')
    theme = data.get('theme')

    if not character or not setting or not theme:
        return jsonify({"error": "Missing fields"}), 400

    try:
        from services.llm_factory import get_llm_provider
        
        provider = get_llm_provider()
        prompt = f"Write a short bedtime story for a child about a {character} in a {setting} using the theme '{theme}'. Keep it under 300 words and make it engaging."
        
        story = provider.generate_story(prompt)
        return jsonify({"story": story})

    except ValueError as ve:
         # Env config errors
        return jsonify({"error": str(ve)}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
