"""Fixtures."""

from pathlib import Path

import pytest

import custom_components

# The test plugin ships its own "custom_components" package: add ours to it.
custom_components.__path__.insert(
    0, str(Path(__file__).parents[1] / "custom_components")
)


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Load custom_components in tests."""
    return
