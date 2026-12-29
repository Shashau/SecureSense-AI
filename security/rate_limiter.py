
import time
import math

from collections import deque
from threading import Lock


class RateLimiter:

    def __init__(
        self,
        max_requests=10,
        window_seconds=60,
        max_clients=10000
    ):
        if min(max_requests, window_seconds, max_clients) <= 0:
            raise ValueError("Rate limiter settings must be positive.")

        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.max_clients = max_clients

        self.clients = {}
        self.lock = Lock()

    def check(self, client_id):

        with self.lock:

            now = time.monotonic()
            cutoff = now - self.window_seconds

            # Remove expired client records.
            expired = [
                key for key, timestamps in self.clients.items()
                if not timestamps or timestamps[-1] <= cutoff
            ]

            for key in expired:
                del self.clients[key]

            # Prevent unlimited memory growth.
            if client_id not in self.clients:

                if len(self.clients) >= self.max_clients:
                    return False, self.window_seconds

                self.clients[client_id] = deque()

            timestamps = self.clients[client_id]

            # Remove requests outside the current window.
            while timestamps and timestamps[0] <= cutoff:
                timestamps.popleft()

            # Reject requests exceeding the limit.
            if len(timestamps) >= self.max_requests:

                retry_after = math.ceil(
                    timestamps[0] + self.window_seconds - now
                )

                return False, max(1, retry_after)

            timestamps.append(now)

            return True, 0
