
import ipaddress
import socket
from urllib.parse import urlsplit


class URLValidationError(ValueError):
    pass


def validate_url(url: str) -> str:
    if not isinstance(url, str) or not url:
        raise URLValidationError("URL is required.")

    if any(char.isspace() or ord(char) < 32 for char in url):
        raise URLValidationError("Invalid characters in URL.")

    if "\\" in url:
        raise URLValidationError("Invalid URL format.")

    try:
        parsed = urlsplit(url)
        hostname = parsed.hostname
        port = parsed.port
    except ValueError:
        raise URLValidationError("Invalid URL format.")

    if parsed.scheme not in ("http", "https"):
        raise URLValidationError(
            "Only HTTP and HTTPS URLs are allowed."
        )

    if not hostname:
        raise URLValidationError("Invalid hostname.")

    if parsed.username is not None or parsed.password is not None:
        raise URLValidationError(
            "URLs containing credentials are not allowed."
        )

    expected_port = 443 if parsed.scheme == "https" else 80

    if port is not None and port != expected_port:
        raise URLValidationError("Port is not allowed.")

    try:
        addresses = socket.getaddrinfo(
            hostname,
            expected_port,
            type=socket.SOCK_STREAM
        )
    except (OSError, UnicodeError):
        raise URLValidationError("Unable to resolve hostname.")

    if not addresses:
        raise URLValidationError("No destination found.")

    for address in addresses:
        ip = ipaddress.ip_address(address[4][0])

        if isinstance(ip, ipaddress.IPv6Address):
            ip = ip.ipv4_mapped or ip

        if not ip.is_global or ip.is_multicast:
            raise URLValidationError(
                "Restricted network destination."
            )

    return url
