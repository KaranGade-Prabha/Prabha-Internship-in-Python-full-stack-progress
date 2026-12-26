"""
MODULE 11: MODULES AND PACKAGES
"""

# Standard library imports
import math
import random
from datetime import datetime
import os as operating_system

print("Square root:", math.sqrt(25))
print("Random number:", random.randint(1, 10))
print("Current date/time:", datetime.now())
print("Current folder:", operating_system.getcwd())


if __name__ == "__main__":
    print("This file is being run directly.")
