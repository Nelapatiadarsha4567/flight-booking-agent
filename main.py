"""
Entry point. Run with: python main.py
Starts an interactive terminal chat with the flight booking agent.
"""

from agent import run_agent

if __name__ == "__main__":
    print("Flight booking agent — type 'quit' to exit\n")
    history = []
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            break
        reply, history = run_agent(user_input, history)
        print(f"\nAgent: {reply}\n")
