from enum import Enum


class ConsoleConfigMode(str, Enum):
    FILE = "File"
    NULL = "Null"
    OFF = "Off"
    PTY = "Pty"
    SOCKET = "Socket"
    TTY = "Tty"

    def __str__(self) -> str:
        return str(self.value)
