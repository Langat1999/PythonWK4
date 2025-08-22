#!/usr/bin/env python3
"""
Simple File Processor
Reads a file, adds line numbers and converts to uppercase, then writes to new file.
"""

from config import *

def process_file(filename):
    """Process a single file and return success status."""
    try:
        # Read file
        with open(filename, 'r', encoding=DEFAULT_ENCODING) as file:
            content = file.readlines()
        
        # Modify content
        modified = [f"{i:{LINE_NUMBER_WIDTH}d}{LINE_NUMBER_SEPARATOR}{line.rstrip().upper()}\n" 
                   for i, line in enumerate(content, 1)]
        
        # Write to new file
        name, ext = filename.rsplit('.', 1) if '.' in filename else (filename, '')
        output_filename = f"{name}{MODIFIED_SUFFIX}.{ext}" if ext else f"{name}{MODIFIED_SUFFIX}"
        
        with open(output_filename, 'w', encoding=DEFAULT_ENCODING) as file:
            file.writelines(modified)
        
        print(SUCCESS_MESSAGE.format(filename, output_filename))
        return True
        
    except FileNotFoundError:
        print(ERROR_NOT_FOUND.format(filename))
    except Exception as e:
        print(ERROR_GENERAL.format(e))
    return False

def main():
    """Main program."""
    print("File Processor")
    print("=" * 20)
    
    while True:
        filename = input(PROMPT_MESSAGE).strip()
        if filename.lower() in EXIT_COMMANDS:
            break
        
        process_file(filename)
    
    print(GOODBYE_MESSAGE)

if __name__ == "__main__":
    main()
