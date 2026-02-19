# AI Voice Bot - Appointment Booking Agent

An AI-powered voice assistant that books appointments through natural conversation. Built with **ElevenLabs Conversational AI**, **Flask**, and **Google Sheets** as a backend database.

---
## Features

-  **Voice-first interaction** — speak naturally to book an appointment
-  **Real-time availability check** — queries Google Sheets before booking
-  **Automatic booking** — confirms and logs appointments instantly
-  **Live transcript** — see the conversation in real-time on screen
-  **Secure** — API keys managed via `.env`, never committed to Git

---

## Architecture

```
┌──────────────┐     Voice/Text     ┌──────────────────┐
│   Browser    │ ◄────────────────► │  ElevenLabs AI   │
│  (Frontend)  │                    │     Agent        │
└──────┬───────┘                    └────────┬─────────┘
       │                                     │
       │  HTTP POST                          │ Client Tools
       ▼                                     ▼
┌──────────────┐                    ┌──────────────────┐
│  Flask App   │                    │  Google Sheets   │
│  (Backend)   │                    │   (Database)     │
└──────────────┘                    └──────────────────┘
```

---

## Project Structure

```
AI_voice_bot/
├── app.py                  # Flask server — serves the frontend
├── setup_tools.py          # One-time script to register ElevenLabs tools
├── google_apps_script.js   # Google Apps Script (paste into your Sheet)
├── templates/
│   └── index.html          # Frontend UI with ElevenLabs widget
├── requirements.txt        # Python dependencies
├── LICENSE                 # MIT License
└── README.md               # You are here
```

---

## Getting Started

### Prerequisites

- Python 3.9+
- An [ElevenLabs](https://elevenlabs.io/) account with API key
- A Google account (for Google Sheets + Apps Script)

### 1. Clone the Repository

```bash
git clone https://github.com/sakshivedi-1/AI_voice_bot-.git
cd AI_voice_bot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

Create a `.env` file in the project root with the following:

```env
ELEVENLABS_API_KEY = "your_elevenlabs_api_key_here"
ELEVENLABS_AGENT_ID = "your_elevenlabs_agent_id_here"
GOOGLE_SCRIPT_URL = "your_google_apps_script_url_here"
```

### 4. Set Up Google Sheets Backend

1. Create a new Google Sheet
2. Go to **Extensions → Apps Script**
3. Paste the contents of `google_apps_script.js`
4. Deploy as **Web App** (Execute as: Me, Who has access: Anyone)
5. Copy the Web App URL and paste it in your `.env` file as `GOOGLE_SCRIPT_URL`

### 5. Set Up ElevenLabs Agent Tools (One-time)

```bash
python setup_tools.py
```

### 6. Run the App

```bash
python app.py
```

Open [http://localhost:5000](http://localhost:5000) in your browser.

---

## Configuration

| Variable              | Location | Description                          |
| --------------------- | -------- | ------------------------------------ |
| `ELEVENLABS_API_KEY`  | `.env`   | Your ElevenLabs API key              |
| `ELEVENLABS_AGENT_ID` | `.env`   | Your ElevenLabs agent ID             |
| `GOOGLE_SCRIPT_URL`   | `.env`   | Your deployed Google Apps Script URL |

---

## License

This project is licensed under the [MIT License](LICENSE).
