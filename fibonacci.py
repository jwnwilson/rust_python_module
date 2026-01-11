import time


def fibonacci(n):
    """
    Generate the nth Fibonacci number.
    
    Args:
        n (int): The position in the Fibonacci sequence (0-indexed)
    
    Returns:
        int: The nth Fibonacci number
    
    Examples:
        >>> fibonacci(0)
        0
        >>> fibonacci(1)
        1
        >>> fibonacci(10)
        55
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_sequence(count):
    """
    Generate a list of the first 'count' Fibonacci numbers.
    
    Args:
        count (int): The number of Fibonacci numbers to generate
    
    Returns:
        list: A list containing the first 'count' Fibonacci numbers
    
    Examples:
        >>> fibonacci_sequence(5)
        [0, 1, 1, 2, 3]
        >>> fibonacci_sequence(10)
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    if count < 0:
        raise ValueError("count must be a non-negative integer")
    if count == 0:
        return []
    if count == 1:
        return [0]
    
    sequence = [0, 1]
    for i in range(2, count):
        sequence.append(sequence[i - 1] + sequence[i - 2])
    return sequence


def time_fibonacci(n, iterations=1):
    """
    Time the execution of fibonacci(n) function.
    
    Args:
        n (int): The position in the Fibonacci sequence
        iterations (int): Number of times to run the function for averaging
    
    Returns:
        tuple: (result, average_time_seconds)
    """
    times = []
    result = None
    
    for _ in range(iterations):
        start = time.perf_counter()
        result = fibonacci(n)
        end = time.perf_counter()
        times.append(end - start)
    
    avg_time = sum(times) / len(times)
    return result, avg_time


def time_fibonacci_sequence(count, iterations=1):
    """
    Time the execution of fibonacci_sequence(count) function.
    
    Args:
        count (int): The number of Fibonacci numbers to generate
        iterations (int): Number of times to run the function for averaging
    
    Returns:
        tuple: (result, average_time_seconds)
    """
    times = []
    result = None
    
    for _ in range(iterations):
        start = time.perf_counter()
        result = fibonacci_sequence(count)
        end = time.perf_counter()
        times.append(end - start)
    
    avg_time = sum(times) / len(times)
    return result, avg_time


if __name__ == "__main__":
    # Example usage
    print("First 10 Fibonacci numbers:")
    result, elapsed = time_fibonacci_sequence(10)
    print(result)
    print(f"Time taken: {elapsed * 1000:.6f} ms")
    
    print("\nIndividual Fibonacci numbers (with timing):")
    for i in range(10):
        result, elapsed = time_fibonacci(i)
        print(f"fibonacci({i}) = {result} (Time: {elapsed * 1000:.6f} ms)")
    
    print("\n" + "="*50)
    print("Performance comparison:")
    print("="*50)
    
    # Test larger values
    test_values = [10, 100, 1000, 10000]
    
    print("\nTiming fibonacci(n) for various n values:")
    for n in test_values:
        result, elapsed = time_fibonacci(n, iterations=10)
        print(f"fibonacci({n}) = {result} (Avg time: {elapsed * 1000:.6f} ms)")
    
    print("\nTiming fibonacci_sequence(count) for various count values:")
    for count in test_values:
        result, elapsed = time_fibonacci_sequence(count, iterations=10)
        print(f"fibonacci_sequence({count}) - Generated {len(result)} numbers (Avg time: {elapsed * 1000:.6f} ms)")

