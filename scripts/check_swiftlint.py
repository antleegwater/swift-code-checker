#!/usr/bin/env python3
"""
Script to check SwiftLint compliance in Swift projects.
This script helps ensure code quality before commits.
"""

import os
import subprocess
import sys
from pathlib import Path

def run_swiftlint(path=".", config_file=None):
    """
    Run SwiftLint on the given path.

    Args:
        path (str): Directory path to check
        config_file (str): Optional custom .swiftlint.yml file path

    Returns:
        tuple: (success: bool, output: str, return_code: int)
    """
    cmd = ["swiftlint", "strict"]

    if config_file:
        cmd.extend(["--config", config_file])

    if path != ".":
        cmd.append(path)

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            cwd=path
        )

        success = result.returncode == 0
        output = result.stdout + result.stderr
        return success, output, result.returncode

    except FileNotFoundError:
        return False, "SwiftLint not found. Please install SwiftLint.", 1
    except Exception as e:
        return False, f"Error running SwiftLint: {str(e)}", 1

def main():
    """Main script execution."""
    if len(sys.argv) > 1:
        target_path = sys.argv[1]
    else:
        target_path = "."

    print(f"Running SwiftLint on: {target_path}")
    print("-" * 50)

    success, output, return_code = run_swiftlint(target_path)

    if success:
        print("✅ SwiftLint passed - No violations found!")
        sys.exit(0)
    else:
        print("❌ SwiftLint violations found:")
        print(output)
        print("\nPlease fix the violations before committing.")
        sys.exit(return_code)

if __name__ == "__main__":
    main()