import os
from flask import Flask, render_template
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

@app.route('/')
def home():
    return render_template(
        'index.html',
        agent_id=os.environ.get('ELEVENLABS_AGENT_ID', ''),
        google_script_url=os.environ.get('GOOGLE_SCRIPT_URL', '')
    )

if __name__ == '__main__':
    print("Starting Flask server...")
    print("Open http://localhost:5000 in your browser.")
    app.run(debug=True, port=5000, use_reloader=False)
