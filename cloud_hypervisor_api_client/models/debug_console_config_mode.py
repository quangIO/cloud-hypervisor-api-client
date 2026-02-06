from enum import Enum


class DebugConsoleConfigMode(str, Enum):
    FILE = "File"
    NULL = "Null"
    OFF = "Off"
    PTY = "Pty"
    TTY = "Tty"

    def __str__(self) -> str:
        return str(self.value)
