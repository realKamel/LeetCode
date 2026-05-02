# The solution is simple

## Constraints to consider

1. 32-bit System Int Range when accumulating

## The algorithm itself is simple

1. We Declare an accumulator with initial value 0
2. Extract last digit using mod % 10 operation (The remainder)
3. Divide the quotient by 10
4. Multiply the accumulator by 10 and then add the extract digit
