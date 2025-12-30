import json
from dataclasses import dataclass, asdict
from datetime import datetime

@dataclass
class Goal:
    title: str
    category: str
    deadline: str
    status: str = "In Progress"

class GoalManager:
    def __init__(self, filename='goals.json'):
        self.filename = filename
        self.goals = self.load_goals()

    def add_goal(self, title, category, deadline):
        new_goal = Goal(title, category, deadline)
        self.goals.append(new_goal)
        self.save_goals()

    def save_goals(self):
        with open(self.filename, 'w') as f:
            json.dump([asdict(g) for g in self.goals], f, indent=4)

    def load_goals(self):
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                return [Goal(**g) for g in data]
        except FileNotFoundError:
            return []

    def display_goals(self):
        print(f"\n--- {datetime.now().strftime('%Y-%m-%d')} Life Goals ---")
        for i, goal in enumerate(self.goals):
            print(f"{i+1}. [{goal.category}] {goal.title} - Due: {goal.deadline} ({goal.status})")

# Quick Start
manager = GoalManager()
# Example: manager.add_goal("Plan vegan family dinner", "Family", "2025-12-31")
manager.display_goals()
