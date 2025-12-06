import json
import os
from datetime import datetime

# --- CONFIGURATION ---
DATA_FILE = "goals_data.json"
CATEGORIES = ["Health", "Business", "Family", "Spirituality", "Other"]

# --- 1. GOAL CLASS ---
class Goal:
    """Represents a single life goal."""
    def __init__(self, title, category, target_date, description=""):
        self.title = title
        self.category = category
        self.target_date = target_date # Stored as 'YYYY-MM-DD' string
        self.description = description
        self.is_complete = False
        self.created_at = datetime.now().strftime("%Y-%m-%d")

    def __str__(self):
        status = "✅ COMPLETE" if self.is_complete else "⏳ IN PROGRESS"
        return (
            f"[{self.category}] **{self.title}**\n"
            f"  Status: {status}\n"
            f"  Target Date: {self.target_date}\n"
            f"  Description: {self.description}\n"
        )

    def to_dict(self):
        """Convert Goal object to a dictionary for JSON serialization."""
        return self.__dict__

    @classmethod
    def from_dict(cls, data):
        """Create a Goal object from a dictionary loaded from JSON."""
        goal = cls(
            title=data['title'],
            category=data['category'],
            target_date=data['target_date'],
            description=data['description']
        )
        goal.is_complete = data['is_complete']
        goal.created_at = data['created_at']
        return goal

# --- 2. DATA HANDLING FUNCTIONS ---

def load_goals():
    """Load goals from the JSON data file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
            # Recreate Goal objects from dictionary data
            return [Goal.from_dict(d) for d in data]
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def save_goals(goals):
    """Save goals to the JSON data file."""
    # Convert Goal objects to dictionaries for saving
    data = [goal.to_dict() for goal in goals]
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

# --- 3. CORE APPLICATION FUNCTIONS ---

def add_goal(goals):
    """Prompts the user to input details and adds a new goal."""
    print("\n--- New Goal ---")
    title = input("Enter goal title: ")
    print("Categories:", ", ".join(CATEGORIES))
    category = ""
    while category not in CATEGORIES:
        category = input(f"Enter goal category ({'/'.join(CATEGORIES)}): ").strip().title()

    # Basic date input validation (requires YYYY-MM-DD format)
    while True:
        target_date_str = input("Enter target date (YYYY-MM-DD): ")
        try:
            datetime.strptime(target_date_str, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")

    description = input("Enter a description (optional): ")

    new_goal = Goal(title, category, target_date_str, description)
    goals.append(new_goal)
    save_goals(goals)
    print(f"\nGoal '{title}' added successfully!")

def view_goals(goals):
    """Displays all current goals, sorted by target date."""
    if not goals:
        print("\nNo goals found. Time to set some! 🚀")
        return

    #
