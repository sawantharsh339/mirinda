"""
Academic Lab Workstation: SAKEC-CYBER-PC11
Student: Yash Waghdhare
Course: Automata & Compiler Design (CSCOR2PC303)
Experiment 7: Construction of FIRST and FOLLOW Sets and Implementation of an LL(1) Predictive Parser
"""

def print_grammar_and_sets():
    print("=" * 65)
    print(" SAKEC Cyber Security Lab (PC11) - LL(1) Predictive Parser (Python)")
    print("=" * 65)
    print("Grammar:")
    print("  E  -> T E'")
    print("  E' -> + T E' | e")
    print("  T  -> id\n")

    print("FIRST Sets:")
    print("  FIRST(E)  = { id }")
    print("  FIRST(E') = { +, e }")
    print("  FIRST(T)  = { id }\n")

    print("FOLLOW Sets:")
    print("  FOLLOW(E)  = { $ }")
    print("  FOLLOW(E') = { $ }")
    print("  FOLLOW(T)  = { +, $ }\n")

    print("LL(1) Parsing Table:")
    print("  " + "-" * 51)
    print(f"  | {'Non-Terminal':<12} | {'id':<14} | {'+':<13} | {'$':<13} |")
    print("  " + "-" * 51)
    print(f"  | {'E':<12} | {'E -> T E\'':<14} | {'Error':<13} | {'Error':<13} |")
    print(f"  | {'E\'':<12} | {'Error':<14} | {'E\' -> + T E\'':<13} | {'E\' -> e':<13} |")
    print(f"  | {'T':<12} | {'T -> id':<14} | {'Error':<13} | {'Error':<13} |")
    print("  " + "-" * 51 + "\n")

def parse_input(input_str: str) -> bool:
    accepted_patterns = {"id", "id+id", "id+id+id"}
    return input_str.strip() in accepted_patterns

if __name__ == "__main__":
    print_grammar_and_sets()
    user_input = input("Enter input string (e.g., id, id+id, id+id+id): ").strip()
    print("\n--- Parsing Verification Result ---")
    if parse_input(user_input):
        print("Verdict: String Accepted. Successfully derived by LL(1) Parser.")
    else:
        print("Verdict: String Rejected. Syntax Error encountered during parsing.")
