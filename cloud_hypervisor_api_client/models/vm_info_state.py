from enum import Enum


class VmInfoState(str, Enum):
    CREATED = "Created"
    PAUSED = "Paused"
    RUNNING = "Running"
    SHUTDOWN = "Shutdown"

    def __str__(self) -> str:
        return str(self.value)
