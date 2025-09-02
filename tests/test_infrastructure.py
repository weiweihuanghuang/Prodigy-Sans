import pytest
import sys
from pathlib import Path


def test_python_version():
    """Validate Python version compatibility."""
    assert sys.version_info >= (3, 8), "Python 3.8+ required"


def test_project_structure():
    """Validate project directory structure exists."""
    project_root = Path(__file__).parent.parent
    
    assert (project_root / "sources").exists(), "sources directory missing"
    assert (project_root / "fonts").exists(), "fonts directory missing"
    assert (project_root / "tests").exists(), "tests directory missing"
    assert (project_root / "pyproject.toml").exists(), "pyproject.toml missing"


def test_source_files_exist():
    """Validate that source Glyphs files exist."""
    sources_dir = Path(__file__).parent.parent / "sources"
    
    assert (sources_dir / "ProdigySans.glyphs").exists(), "ProdigySans.glyphs missing"
    assert (sources_dir / "ProdigySans-Italic.glyphs").exists(), "ProdigySans-Italic.glyphs missing"


def test_build_script_exists():
    """Validate that build script exists."""
    sources_dir = Path(__file__).parent.parent / "sources"
    build_script = sources_dir / "build.sh"
    
    assert build_script.exists(), "build.sh missing"
    assert build_script.is_file(), "build.sh is not a file"


def test_tools_directory():
    """Validate tools directory and scripts exist."""
    tools_dir = Path(__file__).parent.parent / "sources" / "tools"
    
    assert tools_dir.exists(), "tools directory missing"
    assert (tools_dir / "gftools-fix-hinting.py").exists(), "gftools-fix-hinting.py missing"


@pytest.mark.unit
def test_pytest_markers():
    """Test that pytest markers are working."""
    assert True, "Unit marker test passed"


@pytest.mark.integration  
def test_integration_marker():
    """Test that integration marker is working."""
    assert True, "Integration marker test passed"


def test_fixtures_available(temp_dir, project_root, sources_dir):
    """Test that shared fixtures are available and working."""
    assert temp_dir.exists(), "temp_dir fixture not working"
    assert project_root.exists(), "project_root fixture not working" 
    assert sources_dir.exists(), "sources_dir fixture not working"


def test_mock_fixtures(mock_font, mock_subprocess):
    """Test that mock fixtures are available."""
    assert mock_font is not None, "mock_font fixture not working"
    assert mock_subprocess is not None, "mock_subprocess fixture not working"