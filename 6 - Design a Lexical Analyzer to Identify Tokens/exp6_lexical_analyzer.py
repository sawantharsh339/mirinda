"""
Academic Lab Workstation: SAKEC-CYBER-PC11
Student: Yash Waghdhare
Course: Automata & Compiler Design (CSCOR2PC303)
Experiment 6: Design and Implementation of a Lexical Analyzer for Token Generation
"""

import re

KEYWORDS = {"int", "float", "char", "if", "else", "while", "for", "return", "void"}
OPERATORS = {'+', '-', '*', '/', '=', '%', '<', '>', '!'}
SPECIAL_SYMBOLS = {'(', ')', '{', '}', '[', ']', ';', ','}

def lexical_analyzer(statement: str):
    tokens = []
    i = 0
    n = len(statement)

    while i < n:
        ch = statement[i]

        # Ignore whitespaces
        if ch.isspace():
            i += 1
            continue

        # Check for Identifiers and Keywords
        if ch.isalpha() or ch == '_':
            lexeme = []
            while i < n and (statement[i].isalnum() or statement[i] == '_'):
                lexeme.append(statement[i])
                i += 1
            word = "".join(lexeme)
            token_type = "Keyword" if word in KEYWORDS else "Identifier"
            tokens.append((word, token_type))

        # Check for Numeric Literals
        elif ch.isdigit():
            lexeme = []
            while i < n and (statement[i].isdigit() or statement[i] == '.'):
                lexeme.append(statement[i])
                i += 1
            word = "".join(lexeme)
            tokens.append((word, "Literal"))

        # Check for Multi-char / Single-char Operators
        elif ch in OPERATORS:
            if i + 1 < n and statement[i:i+2] in {"==", "!=", "<=", ">=", "++", "--"}:
                tokens.append((statement[i:i+2], "Operator"))
                i += 2
            else:
                tokens.append((ch, "Operator"))
                i += 1

        # Check for Special Symbols
        elif ch in SPECIAL_SYMBOLS:
            tokens.append((ch, "Special Symbol"))
            i += 1

        else:
            tokens.append((ch, "Unknown Token"))
            i += 1

    return tokens

if __name__ == "__main__":
    print("=" * 65)
    print(" SAKEC Cyber Security Lab (PC11) - Lexical Analyzer (Python)")
    print("=" * 65)
    statement = input("Enter a source statement: ")
    classified_tokens = lexical_analyzer(statement)

    print("\n--- Token Classification Output ---")
    print(f"{'Lexeme':<16} : {'Token Type'}")
    print("-" * 35)
    for lexeme, tok_type in classified_tokens:
        print(f"{lexeme:<16} : {tok_type}")
    print("-" * 35)
