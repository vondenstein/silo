import tomllib
from pathlib import Path

_PYPROJECT = Path(__file__).parent.parent / "pyproject.toml"
__version__: str = tomllib.loads(_PYPROJECT.read_text())["project"]["version"]
