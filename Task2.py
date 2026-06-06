import timeit
from typing import List, Union
def generate_fibonacci(limit: int) -> List[int]:
    # Parameter Sanitization Handlers
    if not isinstance(limit, int):
        raise TypeError(f"Invalid input type: Expected 'int', got '{type(limit).__name__}'.")
    
    if limit < 0:
        raise ValueError(f"Invalid sequence bound: {limit}. Limit cannot be negative.")
    
    # Handle base cases
    if limit == 0:
        return []
    if limit == 1:
        return [0]
    
    # Core Algorithmic Generation
    sequence = [0, 1]
    while len(sequence) < limit:
        sequence.append(sequence[-1] + sequence[-2])
        
    return sequence


def benchmark_fibonacci(limit: int, repetitions: int = 1000) -> None:

    print(f"--- Benchmarking Fibonacci Generation (Limit: {limit}) ---")
    try:
        # Verify safety before running benchmark loop
        generate_fibonacci(limit)
        
        # Setup timeit execution context
        setup_code = "from __main__ import generate_fibonacci"
        stmt_code = f"generate_fibonacci({limit})"
        
        # Execute benchmark
        total_time = timeit.timeit(stmt=stmt_code, setup=setup_code, number=repetitions)
        average_time = total_time / repetitions
        
        print(f"Total execution time ({repetitions} reps): {total_time:.6f} seconds")
        print(f"Average execution time per call  : {average_time * 1e6:.3f} microseconds\n")
        
    except (ValueError, TypeError) as error:
        print(f"Benchmark Failed: {error}\n")


# Execution Wrapper
if __name__ == "__main__":
    # 1. Standard Execution
    try:
        sample_limit = 10
        result = generate_fibonacci(sample_limit)
        print(f"Fibonacci sequence for limit {sample_limit}: {result}\n")
    except Exception as e:
        print(f"Error: {e}")

    try:
        print("Attempting negative sequence bound...")
        generate_fibonacci(-5)
    except ValueError as e:
        print(f"Sanitization Caught Exception: {e}\n")

    # 3. Performance Profiling via Timeit
    benchmark_fibonacci(limit=15, repetitions=5000)
    benchmark_fibonacci(limit=100, repetitions=5000)