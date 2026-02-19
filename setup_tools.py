"""
Automated ElevenLabs Agent Tool Setup Script
Run this once to create the client tools and link them to your agent.

Usage:
  1. Set your ELEVENLABS_API_KEY below (or as an env variable)
  2. Run: python setup_tools.py
"""

import requests
import os
from dotenv import load_dotenv

load_dotenv()  # Reads from .env file automatically

# ======================== CONFIGURATION ========================
ELEVENLABS_API_KEY = os.environ.get('ELEVENLABS_API_KEY', 'YOUR_ELEVENLABS_API_KEY_HERE')
AGENT_ID = os.environ.get('ELEVENLABS_AGENT_ID', 'YOUR_AGENT_ID_HERE')
# ===============================================================

BASE_URL = 'https://api.elevenlabs.io/v1/convai'
HEADERS = {
    'xi-api-key': ELEVENLABS_API_KEY,
    'Content-Type': 'application/json'
}

def create_tool(tool_config):
    """Create a tool via the ElevenLabs API."""
    url = f'{BASE_URL}/tools'
    payload = {'tool_config': tool_config}
    resp = requests.post(url, json=payload, headers=HEADERS)
    if resp.status_code == 200:
        data = resp.json()
        print(f"   Tool '{tool_config['name']}' created with ID: {data['id']}")
        return data['id']
    else:
        print(f"   Failed to create tool '{tool_config['name']}': {resp.status_code}")
        print(f"     Response: {resp.text}")
        return None

def link_tools_to_agent(agent_id, tool_ids):
    """Link tools to an agent via PATCH."""
    url = f'{BASE_URL}/agents/{agent_id}'
    payload = {
        'conversation_config': {
            'agent': {
                'prompt': {
                    'tool_ids': tool_ids
                }
            }
        }
    }
    resp = requests.patch(url, json=payload, headers=HEADERS)
    if resp.status_code == 200:
        print(f"   Tools linked to agent '{agent_id}' successfully!")
    else:
        print(f"  Failed to link tools: {resp.status_code}")
        print(f"     Response: {resp.text}")

def main():
    if ELEVENLABS_API_KEY == 'YOUR_ELEVENLABS_API_KEY_HERE':
        print(" Please set your ElevenLabs API key first!")
        print("   You can find it at: https://elevenlabs.io/app/settings/api-keys")
        print("   Then set it in this script or as env variable ELEVENLABS_API_KEY")
        return

    print("🔧 Creating tools...")

    # Tool 1: check_availability
    tool1_config = {
        'type': 'client',
        'name': 'check_availability',
        'description': 'Checks if a specific date and time slot is available for an appointment.',
        'expects_response': True,
        'response_timeout_secs': 30,
        'parameters': {
            'type': 'object',
            'properties': {
                'date': {
                    'type': 'string',
                    'description': 'The date for the appointment in YYYY-MM-DD format.'
                },
                'time': {
                    'type': 'string',
                    'description': 'The time for the appointment in HH:MM format.'
                }
            },
            'required': ['date', 'time']
        }
    }
    tool1_id = create_tool(tool1_config)

    # Tool 2: book_appointment
    tool2_config = {
        'type': 'client',
        'name': 'book_appointment',
        'description': 'Books a confirmed appointment for the user.',
        'expects_response': True,
        'response_timeout_secs': 30, 
        'parameters': {
            'type': 'object',
            'properties': {
                'name': {
                    'type': 'string',
                    'description': 'The name of the patient.'
                },
                'date': {
                    'type': 'string',
                    'description': 'The date in YYYY-MM-DD format.'
                },
                'time': {
                    'type': 'string',
                    'description': 'The time in HH:MM format.'
                },
                'reason': {
                    'type': 'string',
                    'description': 'The reason for the visit.'
                }
            },
            'required': ['name', 'date', 'time', 'reason']
        }
    }
    tool2_id = create_tool(tool2_config)

    # Link both tools to the agent
    if tool1_id and tool2_id:
        print("\n🔗 Linking tools to agent...")
        link_tools_to_agent(AGENT_ID, [tool1_id, tool2_id])
        print("\n🎉 Done! Your agent now has both tools configured.")
        print("   Refresh the ElevenLabs dashboard to see them.")
    else:
        print("\n❌ Some tools failed to create. Please check errors above.")

if __name__ == '__main__':
    main()
