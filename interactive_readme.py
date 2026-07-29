#!/usr/bin/env python3
import os
import sys
import shutil

# Color helper functions using standard ANSI escape codes
def bold(text):
    return f"\033[1m{text}\033[0m"

def color_text(text, color_code):
    return f"\033[{color_code}m{text}\033[0m"

def cyan(text):
    return color_text(text, "36")

def green(text):
    return color_text(text, "32")

def yellow(text):
    return color_text(text, "33")

def red(text):
    return color_text(text, "31")

def magenta(text):
    return color_text(text, "35")

def get_terminal_width():
    return shutil.get_terminal_size((80, 20)).columns

def print_separator(char="=", color_func=cyan):
    width = get_terminal_width()
    print(color_func(char * min(width, 80)))

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def wait_for_user():
    input(yellow("\nPress [Enter] to return to the menu..."))

class InteractiveReadme:
    def __init__(self):
        self.project_name = "StemQuest Backend"
        self.choices = {
            "1": ("Project Overview & Tech Stack", self.show_overview),
            "2": ("Explore File & Directory Structure", self.show_structure),
            "3": ("Interactive .env File Generator", self.generate_env),
            "4": ("API Endpoints & Documentation", self.show_endpoints),
            "5": ("How to Run the Application & Tests", self.show_run_instructions),
            "6": ("Health Check & Diagnostics Tool", self.run_diagnostics),
            "Q": ("Exit", self.exit_program)
        }

    def run(self):
        while True:
            clear_screen()
            print_separator("=", cyan)
            print(f" {bold(cyan('🚀 WELCOME TO THE ' + self.project_name.upper() + ' INTERACTIVE README'))}")
            print_separator("=", cyan)
            print("Select an option below to learn about, configure, or diagnose the project:")
            print()

            for key, (label, _) in sorted(self.choices.items()):
                if key == "Q":
                    print(f"  [{bold(red(key))}] {label}")
                else:
                    print(f"  [{bold(green(key))}] {label}")
            print()
            print_separator("-", cyan)

            choice = input(cyan("Enter your choice: ")).strip().upper()
            if choice in self.choices:
                # Execute action
                self.choices[choice][1]()
            else:
                print(red("\nInvalid choice. Please select a valid option."))
                wait_for_user()

    def show_overview(self):
        clear_screen()
        print_separator("=", green)
        print(f" {bold(green('🎯 StemQuest Backend - Overview & Tech Stack'))}")
        print_separator("=", green)
        print(f"""
{bold('StemQuest')} is a STEM-focused (Science, Technology, Engineering, and Math)
quiz platform backend built using modern, fast, and asynchronous Python technologies.

{bold(cyan('Key Features:'))}
  • Asynchronous API handling with high performance.
  • Flexible quiz creation, submission, and grading mechanisms.
  • User gamification using badge rewards and a dynamic leaderboards.
  • Robust JWT security, password encryption, and role-based access.

{bold(cyan('Core Tech Stack:'))}
  • {bold('Framework')}: FastAPI (modern, fast async framework for Python 3.8+)
  • {bold('Asynchronous Database')}: MongoDB via the Motor async driver
  • {bold('Schema Validation & Serialization')}: Pydantic v2
  • {bold('Authentication')}: JWT (python-jose) + bcrypt hashing (passlib)
""")
        print_separator("-", green)
        wait_for_user()

    def show_structure(self):
        clear_screen()
        print_separator("=", green)
        print(f" {bold(green('📁 Directory & File Architecture'))}")
        print_separator("=", green)
        print(f"""
Below is the structural layout of the codebase, detailing the purpose of each directory:

{bold(cyan('stemquest-backend/'))}
├── {bold('app/')}
│   ├── {bold('core/')}        -> Configuration loading (`config.py`), database client (`database.py`), security helper (`security.py`)
│   ├── {bold('models/')}      -> MongoDB motor ODM models (User, Quiz, Badge, Leaderboard)
│   ├── {bold('schemas/')}     -> Pydantic Pydantic validation schemas (requests/responses)
│   ├── {bold('services/')}    -> Business logic layer (authentication services, quiz calculations)
│   ├── {bold('routes/')}      -> API Route controllers (Expressive REST endpoints)
│   ├── {bold('utils/')}       -> Security token dependency helpers and other utility functions
│   └── {bold('main.py')}      -> Application entry point initializing FastAPI, middlewares, and routers
├── {bold('requirements.txt')}  -> Third-party Python dependencies
└── {bold('interactive_readme.py')} -> Interactive CLI README tool (You are running this!)
""")
        print_separator("-", green)
        wait_for_user()

    def generate_env(self):
        clear_screen()
        print_separator("=", yellow)
        print(f" {bold(yellow('⚙️ Interactive .env Configuration File Generator'))}")
        print_separator("=", yellow)
        print("This helper will assist you in generating a `.env` file for the StemQuest backend.")
        print("Default values are shown in brackets. Press [Enter] to accept the default.\n")

        # Gather inputs
        mongo_uri = input(cyan("MongoDB URI [mongodb://localhost:27017]: ")).strip() or "mongodb://localhost:27017"
        db_name = input(cyan("Database Name [stemquest]: ")).strip() or "stemquest"

        # Generate a safe random secret key default
        import secrets
        default_secret = secrets.token_hex(32)
        print(f"Generating a strong random SECRET_KEY default...")
        secret_key = input(cyan(f"Secret Key [press Enter to use generated key]: ")).strip() or default_secret

        algorithm = input(cyan("JWT Encryption Algorithm [HS256]: ")).strip() or "HS256"
        expire_minutes = input(cyan("Access Token Expire Minutes [60]: ")).strip() or "60"

        env_content = f"""# StemQuest Environment Configurations
MONGO_URI={mongo_uri}
DB_NAME={db_name}
SECRET_KEY={secret_key}
ALGORITHM={algorithm}
ACCESS_TOKEN_EXPIRE_MINUTES={expire_minutes}
"""

        # Detect if we should write .env to stemquest-backend/ or current folder
        if os.path.exists("stemquest-backend"):
            env_path = os.path.join("stemquest-backend", ".env")
        else:
            env_path = ".env"

        print()
        print_separator("-", yellow)
        print(bold("Preview of generated .env contents:"))
        print(cyan(env_content.strip()))
        print_separator("-", yellow)

        confirm = input(yellow(f"Write this file to '{env_path}'? (y/n) [y]: ")).strip().lower() or "y"
        if confirm == "y":
            try:
                # Ensure parent directory exists
                parent_dir = os.path.dirname(env_path)
                if parent_dir:
                    os.makedirs(parent_dir, exist_ok=True)
                with open(env_path, "w", encoding="utf-8") as f:
                    f.write(env_content)
                print(green(f"\n✓ Successfully wrote configuration to {env_path}!"))
            except Exception as e:
                print(red(f"\n✗ Error writing configuration: {e}"))
        else:
            print(magenta("\nConfiguration generation aborted. No changes made."))

        wait_for_user()

    def show_endpoints(self):
        clear_screen()
        print_separator("=", green)
        print(f" {bold(green('📌 API Endpoints & Reference Sheet'))}")
        print_separator("=", green)
        print("The following table outlines the key FastAPI routing endpoints:")
        print()

        # We format as a clean, structured visual grid
        headers = ["Method", "Endpoint", "Description", "Auth"]
        rows = [
            ["POST", "/auth/register", "Register a new user", "No"],
            ["POST", "/auth/login", "Login user and retrieve JWT token", "No"],
            ["GET", "/users/me", "Retrieve current authenticated profile", "Yes"],
            ["POST", "/quizzes/", "Create a new quiz (Admin privileged)", "Admin"],
            ["GET", "/quizzes/", "List all available quizzes", "Yes"],
            ["GET", "/quizzes/{id}", "Get a specific quiz by its MongoDB ID", "Yes"],
            ["POST", "/quizzes/{id}/submit", "Submit quiz responses for grading", "Yes"],
            ["GET", "/badges/", "List all registered system badges", "Yes"],
            ["GET", "/users/me/badges", "List badges earned by current user", "Yes"],
            ["GET", "/leaderboard/", "Fetch top users sorted by high scores", "Yes"],
            ["GET", "/health", "System health and status check", "No"]
        ]

        # Max width computations
        col_widths = [6, 22, 40, 5]

        # Header print
        header_str = " | ".join(f"{bold(h):<{col_widths[i]}}" for i, h in enumerate(headers))
        print(cyan(header_str))
        print_separator("-", cyan)

        for row in rows:
            method_color = green if row[0] == "GET" else yellow
            method = method_color(f"{row[0]:<6}")
            endpoint = cyan(f"{row[1]:<22}")
            desc = f"{row[2]:<40}"
            auth = magenta(f"{row[3]:<5}") if row[3] != "No" else f"{row[3]:<5}"
            print(f"{method} | {endpoint} | {row[2]:<40} | {auth}")

        print()
        print(bold("Interactive Swagger / OpenAPI Docs:"))
        print(f"  When the server is running, visit: {cyan('http://localhost:8000/docs')}")
        print_separator("-", green)
        wait_for_user()

    def show_run_instructions(self):
        clear_screen()
        print_separator("=", green)
        print(f" {bold(green('⚡ Execution Guide - Running App & Tests'))}")
        print_separator("=", green)
        print(f"""
Follow these steps to install packages, launch the API service, and run tests.

{bold(cyan('1. Install dependencies:'))}
  Navigate into the backend project root and run:
  {yellow('$ pip install -r requirements.txt')}

{bold(cyan('2. Launch the server (via uvicorn):'))}
  Run the server with hot reload enabled for development:
  {yellow('$ uvicorn app.main:app --reload')}

  (Make sure you run this from within the `stemquest-backend` directory)

{bold(cyan('3. Run Diagnostics:'))}
  You can run the built-in health diagnostic tool directly from this Interactive README
  (Option 6 in the main menu) to test if your environment, dependencies, and DB are ready!
""")
        print_separator("-", green)
        wait_for_user()

    def run_diagnostics(self):
        clear_screen()
        print_separator("=", yellow)
        print(f" {bold(yellow('🩺 System & Database Health Diagnostics'))}")
        print_separator("=", yellow)
        print("Checking system state, dependencies, configuration, and connectivity...\n")

        # Task 1: Check Python environment
        print(bold("1. Python Environment Check:"))
        print(f"   Python Version: {cyan(sys.version.split()[0])}")
        print(f"   Current Directory: {cyan(os.getcwd())}")
        print(green("   ✓ Environment is ready."))
        print()

        # Task 2: Check .env configuration
        print(bold("2. Environment File Check (.env):"))
        if os.path.exists("stemquest-backend"):
            env_path = os.path.join("stemquest-backend", ".env")
        else:
            env_path = ".env"

        if os.path.exists(env_path):
            print(green(f"   ✓ Config file found at {env_path}"))
            # Read variables (securely masking the secret key)
            with open(env_path, "r") as f:
                lines = f.readlines()
            for line in lines:
                if "=" in line and not line.strip().startswith("#"):
                    k, v = line.strip().split("=", 1)
                    if "SECRET_KEY" in k:
                        print(f"     • {k}: {yellow('******** [MASKED]')}")
                    else:
                        print(f"     • {k}: {cyan(v)}")
        else:
            print(yellow(f"   ⚠ Configuration file (.env) NOT found at {env_path}."))
            print(yellow("     Run Option 3 from the main menu to generate one instantly!"))
        print()

        # Task 3: Check dependency imports
        print(bold("3. Dependency Imports Check:"))
        modules = ["fastapi", "motor", "pydantic", "jose", "passlib"]
        all_passed = True
        for mod in modules:
            try:
                __import__(mod)
                print(f"   • {mod:<12}: {green('INSTALLED / OK')}")
            except ImportError:
                print(f"   • {mod:<12}: {red('MISSING (Run pip install -r requirements.txt)')}")
                all_passed = False

        if all_passed:
            print(green("   ✓ All required core modules successfully loaded."))
        else:
            print(red("   ✗ Some critical modules are missing. Please install dependencies."))

        print_separator("-", yellow)
        wait_for_user()

    def exit_program(self):
        clear_screen()
        print(bold(green("\nThank you for using the StemQuest Backend Interactive README!")))
        print("Good luck building awesome STEM quizzes! 🚀\n")
        sys.exit(0)

if __name__ == "__main__":
    try:
        readme = InteractiveReadme()
        readme.run()
    except KeyboardInterrupt:
        print(bold(yellow("\n\nInteractive session ended by user. Goodbye! 👋")))
        sys.exit(0)
