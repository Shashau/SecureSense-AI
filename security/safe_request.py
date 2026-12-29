
import ipaddress
import socket
import ssl
import urllib3

from urllib.parse import urlsplit
from urllib3.util import Timeout
from security.url_validator import (
    validate_url,
    URLValidationError
)


def safe_get(url: str):
    validate_url(url)

    parsed = urlsplit(url)
    hostname = parsed.hostname
    port = 443 if parsed.scheme == "https" else 80

    try:
        addresses = socket.getaddrinfo(
            hostname,
            port,
            type=socket.SOCK_STREAM
        )
    except OSError:
        raise URLValidationError(
            "Unable to resolve destination."
        )

    if not addresses:
        raise URLValidationError("No destination found.")

    verified_ips = []

    for address in addresses:
        ip = ipaddress.ip_address(address[4][0])

        if isinstance(ip, ipaddress.IPv6Address):
            ip = ip.ipv4_mapped or ip

        if not ip.is_global or ip.is_multicast:
            raise URLValidationError(
                "Restricted network destination."
            )

        verified_ips.append(str(ip))

    target_ip = verified_ips[0]

    path = parsed.path or "/"

    if parsed.query:
        path += "?" + parsed.query

    if path.startswith("//"):
        raise URLValidationError("Invalid request path.")

    headers = {
        "Host": parsed.netloc,
        "User-Agent": "SecureSense-AI/1.0"
    }

    timeout = Timeout(connect=5.0, read=10.0)

    if parsed.scheme == "https":
        pool = urllib3.HTTPSConnectionPool(
            target_ip,
            port=port,
            server_hostname=hostname,
            assert_hostname=hostname,
            ssl_context=ssl.create_default_context(),
            timeout=timeout
        )
    else:
        pool = urllib3.HTTPConnectionPool(
            target_ip,
            port=port,
            timeout=timeout
        )

    response = None

    try:
        response = pool.request(
            "GET",
            path,
            headers=headers,
            redirect=False,
            retries=False,
            preload_content=False
        )

        return {
            "status_code": response.status,
            "headers": dict(response.headers)
        }

    finally:
        if response is not None:
            response.close()

        pool.close()
