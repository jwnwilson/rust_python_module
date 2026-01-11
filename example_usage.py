#!/usr/bin/env python3
"""
Example script demonstrating how to import and use the Rust module.
"""

import time

# Import the Rust module
try:
    import rust_module
    
    print("✓ Successfully imported Rust module!")
    print(f"Available functions: {dir(rust_module)}")
    print()
    
    # Test basic arithmetic functions
    print("Testing basic arithmetic functions:")
    result = rust_module.add(10, 20)
    print(f"  add(10, 20) = {result}")
    
    result = rust_module.multiply(7, 8)
    print(f"  multiply(7, 8) = {result}")
    print()
    
    # Test Fibonacci functions
    print("Testing Fibonacci functions:")
    
    # Single Fibonacci number
    for i in range(10):
        result = rust_module.fibonacci_rust(i)
        print(f"  fibonacci_rust({i}) = {result}")
    print()
    
    # Fibonacci sequence
    sequence = rust_module.fibonacci_sequence_rust(15)
    print(f"  fibonacci_sequence_rust(15) = {sequence}")
    print()
    
    # Performance comparison
    print("Performance test (Rust vs Python):")
    n = 90
    
    # Rust implementation
    try:
        start = time.perf_counter()
        rust_result = rust_module.fibonacci_rust(n)
        rust_time = time.perf_counter() - start
        print(f"  Rust: fibonacci_rust({n}) = {rust_result}")
        print(f"        Time: {rust_time * 1000:.6f} ms")
    except ValueError as e:
        print(f"  Rust: fibonacci_rust({n}) raised ValueError: {e}")
        print("  (This is expected for very large Fibonacci numbers due to u64 overflow)")
        raise e
    
    # Python implementation (if available)
    try:
        from fibonacci import fibonacci
        start = time.perf_counter()
        python_result = fibonacci(n)
        python_time = time.perf_counter() - start
        print(f"  Python: fibonacci({n}) = {python_result}")
        print(f"          Time: {python_time * 1000:.6f} ms")
        print(f"  Speedup: {python_time / rust_time:.2f}x")
    except ImportError:
        print("  (Python fibonacci module not available for comparison)")
    
except ImportError as e:
    print("✗ Failed to import Rust module!")
    print(f"  Error: {e}")
    print()
    print("To build and install the Rust module, run:")
    print("  pip install -e .")
    print("or")
    print("  maturin develop")

