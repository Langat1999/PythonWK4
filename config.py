#!/usr/bin/env python3
"""
Configuration file for File Processor
Centralizes settings and constants.
"""

# File processing settings
DEFAULT_ENCODING = 'utf-8'
MODIFIED_SUFFIX = '_modified'
MAX_LINE_LENGTH = 1000

# Output formatting
LINE_NUMBER_WIDTH = 3
LINE_NUMBER_SEPARATOR = ': '

# User interface
EXIT_COMMANDS = ['quit', 'q', '']
PROMPT_MESSAGE = "Enter filename (or 'quit' to exit): "
GOODBYE_MESSAGE = "Goodbye!"
SUCCESS_MESSAGE = "Successfully processed '{}' -> '{}'"
ERROR_NOT_FOUND = "Error: File '{}' not found."
ERROR_GENERAL = "Error: {}"
