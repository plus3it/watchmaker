"""Platform manager tests."""

from unittest.mock import patch

from watchmaker.managers.platform_manager import LinuxPlatformManager


@patch.object(LinuxPlatformManager, "call_process")
def test_install_from_yum_does_not_use_sudo(call_process_mock):
    """Yum is called directly because watchmaker runs as root (#2283)."""
    manager = LinuxPlatformManager({})
    manager._install_from_yum(["salt-minion"])

    call_process_mock.assert_called_once_with(["yum", "-y", "install", "salt-minion"])
