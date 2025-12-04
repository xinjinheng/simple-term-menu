#!/usr/bin/env python3

import os
import sys
import subprocess
import tempfile

def test_basic_menu():
    """Test basic menu functionality."""
    print("Testing basic menu...")
    result = subprocess.run(
        [sys.executable, "-m", "simple_term_menu", "Option 1", "Option 2", "Option 3"],
        input="\n",
        capture_output=True,
        text=True
    )
    print(f"Exit code: {result.returncode}")
    print(f"Output: {result.stdout}")
    print(f"Error: {result.stderr}")
    assert result.returncode == 1, f"Expected exit code 1, got {result.returncode}"
    print("✓ Basic menu test passed")

def test_preview_functionality():
    """Test preview functionality."""
    print("\nTesting preview functionality...")
    
    # Create a temporary file for preview testing
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        f.write("This is a test file for preview functionality\n")
        f.write("It contains multiple lines to test the preview window.\n")
        f.write("Line 3\n")
        f.write("Line 4\n")
        f.write("Line 5\n")
        temp_file = f.name
    
    try:
        result = subprocess.run(
            [sys.executable, "-m", "simple_term_menu", "--preview", "type {}", temp_file],
            input="\n",
            capture_output=True,
            text=True
        )
        print(f"Exit code: {result.returncode}")
        print(f"Output: {result.stdout}")
        print(f"Error: {result.stderr}")
        assert result.returncode == 1, f"Expected exit code 1, got {result.returncode}"
        print("✓ Preview functionality test passed")
    finally:
        os.unlink(temp_file)

def test_multi_select():
    """Test multi-select functionality."""
    print("\nTesting multi-select functionality...")
    result = subprocess.run(
        [sys.executable, "-m", "simple_term_menu", "--multi-select", "Option 1", "Option 2", "Option 3"],
        input="  \n",  # Space to select, Enter to accept
        capture_output=True,
        text=True
    )
    print(f"Exit code: {result.returncode}")
    print(f"Output: {result.stdout}")
    print(f"Error: {result.stderr}")
    assert result.returncode == 1, f"Expected exit code 1, got {result.returncode}"
    print("✓ Multi-select test passed")

def test_search_functionality():
    """Test search functionality."""
    print("\nTesting search functionality...")
    result = subprocess.run(
        [sys.executable, "-m", "simple_term_menu", "Option 1", "Option 2", "Option 3", "Test Option"],
        input="/test\n\n",  # / to search, type "test", Enter to accept
        capture_output=True,
        text=True
    )
    print(f"Exit code: {result.returncode}")
    print(f"Output: {result.stdout}")
    print(f"Error: {result.stderr}")
    assert result.returncode == 4, f"Expected exit code 4, got {result.returncode}"
    print("✓ Search functionality test passed")

if __name__ == "__main__":
    print("Running simple-term-menu tests...\n")
    
    test_basic_menu()
    test_preview_functionality()
    test_multi_select()
    test_search_functionality()
    
    print("\n✅ All tests passed!")