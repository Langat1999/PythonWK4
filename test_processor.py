#!/usr/bin/env python3
"""
Test script for file_processor.py
Demonstrates the file processing functionality.
"""

from file_processor import process_file

def test_file_processing():
    """Test the file processing functionality."""
    print("Testing File Processor")
    print("=" * 25)
    
    # Test with existing file
    print("\n1. Testing with sample_text.txt:")
    success = process_file("sample_text.txt")
    print(f"Result: {'Success' if success else 'Failed'}")
    
    # Test with non-existent file
    print("\n2. Testing with non-existent file:")
    success = process_file("nonexistent_file.txt")
    print(f"Result: {'Success' if success else 'Failed'}")
    
    print("\nTest completed!")

if __name__ == "__main__":
    test_file_processing()
