def calculate(a, b, operation):
	"""Perform a basic arithmetic operation on two numbers."""
	if operation == "+":
		return a + b
	if operation == "-":
		return a - b
	if operation == "*":
		return a * b
	if operation == "/":
		return a / b
	raise ValueError("Unsupported operation")
