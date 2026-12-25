"""One capacity stream in memory. Run with Python 3.10+; no I/O during replay."""

from dataclasses import dataclass
from threading import Lock


@dataclass(frozen=True)
class CapacityOpened:
    seats: int


@dataclass(frozen=True)
class SeatsReserved:
    reservation_id: str
    quantity: int


Event = CapacityOpened | SeatsReserved


class Conflict(Exception):
    """The stream changed after the caller read it."""


def available(history: tuple[Event, ...]) -> int:
    """Fold accepted facts. Never send notifications or consult today's policies."""
    if not history or not isinstance(history[0], CapacityOpened):
        raise ValueError("Missing opening event")
    remaining = history[0].seats
    for event in history[1:]:
        if not isinstance(event, SeatsReserved):
            raise ValueError("Unexpected event")
        remaining -= event.quantity
    return remaining


def decide(remaining: int, reservation_id: str, quantity: int) -> SeatsReserved:
    if not reservation_id or type(quantity) is not int or quantity <= 0:
        raise ValueError("Invalid reservation")
    if quantity > remaining:
        raise ValueError("Insufficient capacity")
    return SeatsReserved(reservation_id, quantity)


class CapacityStream:
    """Single authorized scope. The reservation ID doubles as the request key."""

    def __init__(self, seats: int):
        if type(seats) is not int or seats < 1:
            raise ValueError("Invalid capacity")
        self._events: tuple[Event, ...] = (CapacityOpened(seats),)
        self._lock = Lock()

    def read(self) -> tuple[Event, ...]:
        with self._lock:
            return self._events

    def reserve(self, key: str, quantity: int, expected_revision: int) -> int:
        with self._lock:
            # A retry after a lost response may carry a stale revision.
            for revision, event in enumerate(self._events, start=1):
                if isinstance(event, SeatsReserved) and event.reservation_id == key:
                    if type(quantity) is not int or event.quantity != quantity:
                        raise ValueError("Request key reused with different data")
                    return revision
            if len(self._events) != expected_revision:
                raise Conflict("Reload the stream and reconsider the request")
            event = decide(available(self._events), key, quantity)
            self._events += (event,)
            return len(self._events)


if __name__ == "__main__":
    stream = CapacityStream(2)
    initial = len(stream.read())
    stream.reserve("first", 1, initial)
    revision = len(stream.read())
    print("Confirmed revision:", stream.reserve("second", 1, revision))
    print("Retry revision:", stream.reserve("second", 1, revision))
    try:
        stream.reserve("third", 1, revision)
    except Conflict as error:
        print("Conflict:", error)
    print("Available after replay:", available(stream.read()))
