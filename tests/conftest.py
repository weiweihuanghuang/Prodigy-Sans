import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, patch


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    temp_dir = tempfile.mkdtemp()
    yield Path(temp_dir)
    shutil.rmtree(temp_dir)


@pytest.fixture
def temp_file(temp_dir):
    """Create a temporary file in the temp directory."""
    temp_file = temp_dir / "test_file.txt"
    temp_file.write_text("test content")
    return temp_file


@pytest.fixture
def mock_font():
    """Mock font object for testing font operations."""
    font = Mock()
    font.__getitem__ = Mock(return_value=Mock())
    font.__contains__ = Mock(return_value=True)
    return font


@pytest.fixture
def sample_font_path(temp_dir):
    """Create a sample font file path for testing."""
    font_path = temp_dir / "test_font.ttf"
    font_path.write_bytes(b"mock font data")
    return font_path


@pytest.fixture
def mock_subprocess():
    """Mock subprocess for testing command execution."""
    with patch('subprocess.run') as mock_run:
        mock_run.return_value.returncode = 0
        mock_run.return_value.stdout = "mock output"
        mock_run.return_value.stderr = ""
        yield mock_run


@pytest.fixture
def project_root():
    """Return the project root directory."""
    return Path(__file__).parent.parent


@pytest.fixture
def sources_dir(project_root):
    """Return the sources directory."""
    return project_root / "sources"


@pytest.fixture
def fonts_dir(project_root):
    """Return the fonts directory."""
    return project_root / "fonts"


@pytest.fixture
def glyphs_files(sources_dir):
    """Return paths to Glyphs source files."""
    return {
        "regular": sources_dir / "ProdigySans.glyphs",
        "italic": sources_dir / "ProdigySans-Italic.glyphs"
    }