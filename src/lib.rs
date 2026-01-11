use pyo3::prelude::*;
use pyo3::exceptions::PyValueError;

// Core implementation functions (can be called from Rust directly)
/// Calculate the nth Fibonacci number (core implementation)
pub fn fibonacci_core(n: u64) -> Result<u64, String> {
    if n == 0 {
        return Ok(0);
    }
    if n == 1 {
        return Ok(1);
    }
    
    let mut a = 0u64;
    let mut b = 1u64;
    for _ in 2..=n {
        let temp = a.checked_add(b)
            .ok_or_else(|| "Fibonacci number too large: integer overflow".to_string())?;
        a = b;
        b = temp;
    }
    Ok(b)
}

/// Generate a list of the first 'count' Fibonacci numbers (core implementation)
pub fn fibonacci_sequence_core(count: usize) -> Result<Vec<u64>, String> {
    if count == 0 {
        return Ok(vec![]);
    }
    if count == 1 {
        return Ok(vec![0]);
    }
    
    let mut sequence = vec![0u64, 1u64];
    for i in 2..count {
        let next = sequence[i - 1]
            .checked_add(sequence[i - 2])
            .ok_or_else(|| "Fibonacci number too large: integer overflow".to_string())?;
        sequence.push(next);
    }
    Ok(sequence)
}

// PyO3 wrapper functions
/// Calculate the nth Fibonacci number (Rust implementation)
#[pyfunction]
fn fibonacci_rust(n: u64) -> PyResult<u64> {
    fibonacci_core(n)
        .map_err(|e| PyValueError::new_err(e))
}

/// Generate a list of the first 'count' Fibonacci numbers (Rust implementation)
#[pyfunction]
fn fibonacci_sequence_rust(count: usize) -> PyResult<Vec<u64>> {
    fibonacci_sequence_core(count)
        .map_err(|e| PyValueError::new_err(e))
}

/// Add two numbers together
#[pyfunction]
pub fn add(a: i64, b: i64) -> i64 {
    a + b
}

/// Multiply two numbers together
#[pyfunction]
pub fn multiply(a: i64, b: i64) -> i64 {
    a * b
}

/// A Python module implemented in Rust.
#[pymodule]
fn rust_module(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(fibonacci_rust, m)?)?;
    m.add_function(wrap_pyfunction!(fibonacci_sequence_rust, m)?)?;
    m.add_function(wrap_pyfunction!(add, m)?)?;
    m.add_function(wrap_pyfunction!(multiply, m)?)?;
    Ok(())
}

// fn main() {
//     let n = 90;
//     let result = fibonacci_rust(n);
//     println!("Fibonacci number: {:#?}", result);
// }