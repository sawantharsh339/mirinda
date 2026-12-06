"""
Academic Lab Workstation: SAKEC-CYBER-PC11
Student: Yash Waghdhare
Course: Automata & Compiler Design (CSCOR2PC303)
Experiment 8: Construction of a Directed Acyclic Graph (DAG) for Common Sub-expression Elimination
"""

def dag_optimization():
    print("=" * 65)
    print(" SAKEC Cyber Security Lab (PC11) - DAG Sub-expression Eliminator")
    print("=" * 65)

    try:
        n = int(input("Number of statements: ").strip())
    except ValueError:
        print("Invalid number of statements.")
        return

    print("Enter statements like: t1 = a + b")

    dag_nodes = []  # List of tuples: (target_var, left_op, operator, right_op)

    for _ in range(n):
        line = input().strip()
        if not line:
            continue
        # Expected format: c = a + b
        parts = line.split('=')
        target = parts[0].strip()
        expr = parts[1].strip().split()
        
        left = expr[0]
        op = expr[1]
        right = expr[2]

        # Check if identical (left, op, right) node already exists in DAG
        found = False
        for node_idx, (orig_target, l, o, r) in enumerate(dag_nodes):
            if l == left and o == op and r == right:
                print(f"--> Optimization: {target} reuses existing node of {orig_target}")
                found = True
                break

        if not found:
            dag_nodes.append((target, left, op, right))

    print("\n" + "-" * 54)
    print("                 Optimized DAG Nodes                  ")
    print("-" * 54)
    print(f"{'Node ID':<10}{'Target Variable':<20}{'Expression Representation'}")
    print("-" * 54)
    for idx, (target, left, op, right) in enumerate(dag_nodes, start=1):
        print(f"Node {idx:<6}{target:<20}{left} {op} {right}")
    print("-" * 54)

if __name__ == "__main__":
    dag_optimization()
