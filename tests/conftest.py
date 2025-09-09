import sys
import os

# Add the project root directory to the Python path.
# This allows pytest to find and import modules from the `src` directory
# without needing to install the project in editable mode.
# This is a common pattern for structuring tests in a Python project.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
