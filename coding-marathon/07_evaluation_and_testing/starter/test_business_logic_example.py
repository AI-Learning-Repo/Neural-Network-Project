# Starter example: not a complete solution. Adapt and extend it.
# Install required or missing Python libraries and test before use.
"""Assertion syntax only: this example does not test your application.

Replace the example calculation with a call to your own implementation. Establish the expected result independently of the function being tested.
"""
from decimal import Decimal, ROUND_HALF_UP

def test_reference_conversion():
    # Independent expected value; adapt the actual function call to your implementation.
    actual = (Decimal('375') * Decimal('1.20')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    assert actual == Decimal('450.00')

if __name__ == '__main__':
    test_reference_conversion()
    print('Illustrative arithmetic check passed')
