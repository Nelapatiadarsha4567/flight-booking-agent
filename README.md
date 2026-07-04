# Flight Booking Agent

An AI agent that searches for and books flights by talking to it in plain English.
Built with Claude (Anthropic) as the reasoning engine and Duffel as the flight API.

## How it works
You type a request like "book me a flight from Bangalore to Delhi next Friday."
Claude figures out what you mean, calls a `search_flights` tool to get real flight
options, shows them to you, and — once you confirm — calls `create_booking` to
reserve one. Nothing gets booked without you approving it first.

## Setup
1. Create a virtual environment:
   `python -m venv venv`
   `source venv/bin/activate`   (on Windows: `venv\Scripts\activate`)
2. Install dependencies:
   `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and fill in your real API keys.
4. Run it:
   `python main.py`

## Project structure
- `config.py`   — loads API keys and settings from `.env`
- `tools.py`    — the real functions that talk to the Duffel flight API
- `agent.py`    — the orchestration loop that connects Claude to the tools
- `main.py`     — entry point; runs the interactive chat loop
