"""
Main entry point for the Todo Console Application
"""

try:
    from .cli import TodoCLI
except ImportError:
    from cli import TodoCLI


def main():
    """Main function to run the Todo application"""
    app = TodoCLI()
    app.run()


if __name__ == "__main__":
    main()