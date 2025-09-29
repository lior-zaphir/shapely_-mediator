# My Python Project

A new Python project created with modern tooling and best practices.

## Installation

1. Clone this repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Development

Install development dependencies:
```bash
pip install -e .[dev]
```

Run tests:
```bash
pytest
```

Format code:
```bash
black .
```

Lint code:
```bash
flake8
mypy .
```

## Usage

```python
from my_python_project import main

# Your code here
```

## License

MIT
