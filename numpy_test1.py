import sys
import numpy as np

print(f"Testing NumPy version: {np.__version__}")

# Ensure we are testing the requested version
if np.__version__ != "1.26.4":
    print(f"Warning: Expected 1.26.4 but found {np.__version__}")

# Run the official 'fast' test suite
# This will execute thousands of internal tests
test_result = np.test(label='fast', verbose=1)

# Exit with a non-zero code if tests fail (useful for CI/CD pipelines)
sys.exit(test_result is False)

