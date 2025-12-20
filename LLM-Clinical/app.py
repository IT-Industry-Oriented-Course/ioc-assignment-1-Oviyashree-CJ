from agent import run_agent
from formatter import print_line_by_line

print("----- Clinical Agent -----")
print("Type 'q' or Press ENTER to stop.\n")

while True:
    query = input("You: ").strip()
    

    if query.lower() in ("q"):
        print("Agent: Session terminated.")
        break

    if not query:
        print("Agent: Please enter a valid request.")
        continue

    result = run_agent(query)
    
    if result is None:
        result = {"status": "FAILED", "reason": "Agent returned no response"}
    else:
        print("Agent:")
    
    print_line_by_line(result)
    print()  
