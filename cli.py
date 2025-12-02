#!/usr/bin/env python3
"""
Command Line Interface for FULLI Password Generator
"""

import sys
import os

def main():
    # Add the parent directory to the Python path
    current_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(current_dir)
    sys.path.insert(0, parent_dir)
    
    try:
        from fulli_password_generator.main import main as generator_main
        generator_main()
    except ImportError as e:
        print(f"Error: Could not import FULLI Password Generator")
        print(f"Make sure you have installed the package correctly.")
        print(f"Install with: pip install -e .")
        sys.exit(1)

if __name__ == "__main__":
    main()
