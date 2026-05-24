#!/usr/bin/env python3
"""Flask web server: serves static files + proxies AI requests to Ollama."""
import os, requests, json, subprocess, sys, time
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder='.')

OLLAMA_URL = os.environ.get('OLLAMA_URL', 'http://localhost:11434')
MODEL = os.environ.get('OLLAMA_MODEL', 'llama3.2:1b')

BASE_PROMPT = "You are Nirvana, a friendly AI oceanography assistant for South African marine data. Keep answers SHORT (2-3 sentences). Use simple language. You have access to Copernicus Marine data."

CONTEXT_PROMPTS = {
    'nutrients': BASE_PROMPT + """ Focus on nutrients, upwelling, and productivity. Key data: Benguela Current upwelling ~20 umol/L nitrate, Agulhas Current ~6 umol/L. Eutrophic west coast, oligotrophic east coast.""",
    'oceanography': BASE_PROMPT + """ Focus on physical oceanography: SST (12-28°C), salinity (~35 PSU), currents. Agulhas Current is warm/fast, Benguela Current is cool/nutrient-rich.""",
    'msp': BASE_PROMPT + """ Focus on Maritime Spatial Planning: sector conflicts (shipping vs fisheries), cumulative impacts, synergies (eco-tourism, green energy), and MSP Directive 2014/89/EU compliance.""",
    'default': BASE_PROMPT + """ Answer general questions about South African coastal waters, Benguela and Agulhas currents, Copernicus data, and ocean health."""
}

@app.route('/api/ask', methods=['POST'])
def ask():
    data = request.get_json()
    question = (data or {}).get('question', '').strip()
    context = (data or {}).get('context', 'default')
    if not question:
        return jsonify({'response': 'Please ask a question!'})
    prompt = CONTEXT_PROMPTS.get(context, CONTEXT_PROMPTS['default'])

    try:
        resp = requests.post(f'{OLLAMA_URL}/api/generate', json={
            'model': MODEL,
            'prompt': f'{prompt}\n\nUser: {question}\nNirvana:',
            'stream': False,
            'options': {'temperature': 0.7, 'max_tokens': 200}
        }, timeout=120)
        answer = resp.json().get('response', '').strip()
        return jsonify({'response': answer})
    except Exception as e:
        return jsonify({'response': f'Ollama is warming up — try again in a moment. (Error: {str(e)})'})

@app.route('/')
def index():
    return send_from_directory('.', 'ocean_globe.html')

@app.route('/<path:path>')
def serve(path):
    if os.path.exists(path) and not path.startswith('.'):
        return send_from_directory('.', path)
    return send_from_directory('.', 'ocean_globe.html')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f'Starting server on port {port}')
    print(f'Ollama URL: {OLLAMA_URL}')
    print(f'Model: {MODEL}')
    app.run(host='0.0.0.0', port=port, debug=False)
