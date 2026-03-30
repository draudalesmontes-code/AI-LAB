import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from Orchestrator.task_manager import TaskManager


def main():
    print("\n=== AI Lab Orchestrator ===\n")

    manager = TaskManager()

    print("No agents registered yet.")
    print("Agents will be added in Phase 3.\n")

    goal = input("Enter your research goal: ").strip()

    if not goal:
        print("No goal entered. Exiting.")
        return

    print("\nOrchestrator initialized. Agents not yet connected.")
    print("Complete Phase 3 to run full tasks.\n")


if __name__ == "__main__":
    main()