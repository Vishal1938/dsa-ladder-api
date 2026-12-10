An old desk calculator takes its input with the operator last: to add two numbers you key in both, then the plus. A longer sum works the same way, each operator acting on the two results most recently produced.

Evaluate `tokens` and return the result. Division truncates toward zero, so `6 / -4` is `-1`, and a division by zero never occurs.

**Constraints**
- `1 <= tokens.length <= 2 * 10^5`
- `each token is an operator (+ - * /) or an integer between -10^9 and 10^9`
- `the token list is a valid postfix expression and every intermediate value fits in a signed 64-bit integer`
