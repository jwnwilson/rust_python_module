fn main() {
    println!("Starting debug example...");
    
    // Example 1: Simple calculation
    let x = 10;
    let y = 20;
    let sum = add_numbers(x, y);
    println!("Sum of {} and {} is {}", x, y, sum);
    
    // Example 2: Fibonacci calculation (similar to lib.rs)
    let n = 10;
    let fib_result = calculate_fibonacci(n);
    println!("Fibonacci number at position {} is {}", n, fib_result);
    
    // Example 3: Working with vectors
    let numbers = vec![1, 2, 3, 4, 5];
    let doubled = double_vector(&numbers);
    println!("Original: {:?}", numbers);
    println!("Doubled: {:?}", doubled);
    
    // Example 4: String manipulation
    let text = String::from("Hello, Rust!");
    let reversed = reverse_string(&text);
    println!("Original: {}", text);
    println!("Reversed: {}", reversed);
    
    // Example 5: Conditional logic
    let value = 42;
    match check_value(value) {
        ValueType::Even => println!("{} is even", value),
        ValueType::Odd => println!("{} is odd", value),
        ValueType::Large => println!("{} is large", value),
    }
    
    println!("Debug example completed!");
}

fn add_numbers(a: i32, b: i32) -> i32 {
    // Set a breakpoint here to see function parameters
    let result = a + b;
    result
}

fn calculate_fibonacci(n: u64) -> u64 {
    if n == 0 {
        return 0;
    }
    if n == 1 {
        return 1;
    }
    
    let mut a = 0u64;
    let mut b = 1u64;
    for i in 2..=n {
        // Set a breakpoint here to watch the loop iteration
        let temp = a + b;
        a = b;
        b = temp;
        if i % 5 == 0 {
            println!("  Iteration {}: current value = {}", i, b);
        }
    }
    b
}

fn double_vector(vec: &[i32]) -> Vec<i32> {
    vec.iter()
        .map(|x| {
            // Set a breakpoint here to see each element being processed
            x * 2
        })
        .collect()
}

fn reverse_string(s: &str) -> String {
    s.chars().rev().collect()
}

enum ValueType {
    Even,
    Odd,
    Large,
}

fn check_value(n: i32) -> ValueType {
    // Set a breakpoint here to inspect the value
    if n > 100 {
        ValueType::Large
    } else if n % 2 == 0 {
        ValueType::Even
    } else {
        ValueType::Odd
    }
}

