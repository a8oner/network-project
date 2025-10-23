"""
Common utility functions
"""

def get_input_with_default(prompt, default):
    """Get user input with default value"""
    result = input(f"{prompt} (default: {default}): ").strip()
    return result if result else default

def safe_int_input(prompt, default):
    """Get integer input with error handling"""
    try:
        return int(input(f"{prompt} (default: {default}): ").strip() or default)
    except ValueError:
        return default
