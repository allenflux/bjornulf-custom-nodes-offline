"""Public file downloads connect only to validated DNS answers."""
import ipaddress
import socket

from requests.adapters import HTTPAdapter
from urllib3 import HTTPConnectionPool, HTTPSConnectionPool
from urllib3.exceptions import ConnectTimeoutError, NewConnectionError
from urllib3.util import connection


def _addresses(host, port):
    try:
        answers = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
        addresses = {ipaddress.ip_address(info[4][0]): None for info in answers}
    except (OSError, UnicodeError, ValueError) as exc:
        raise ValueError("无法解析媒体地址。") from exc
    if not addresses:
        raise ValueError("无法解析媒体地址。")
    for address in addresses:
        if isinstance(address, ipaddress.IPv6Address):
            if address.sixtofour or address.teredo or address in ipaddress.ip_network("64:ff9b::/96"):
                raise ValueError("媒体下载仅支持公网地址。")
            address = address.ipv4_mapped or address
        if not address.is_global or address.is_multicast or address.is_reserved:
            raise ValueError("媒体下载仅支持公网地址。")
    return addresses


class _PublicConnection:
    def _new_conn(self):
        # Resolve again at connect time and dial only the checked numeric address.
        # Keep the original hostname for Host, TLS SNI and certificate verification.
        last = None
        for address in _addresses(self.host, self.port or self.default_port):
            try:
                return connection.create_connection(
                    (str(address), self.port or self.default_port), timeout=self.timeout,
                    source_address=self.source_address, socket_options=self.socket_options,
                )
            except OSError as exc:
                last = exc
        if isinstance(last, TimeoutError):
            raise ConnectTimeoutError(self, "Media connection timed out") from last
        raise NewConnectionError(self, "Media connection failed") from last


class _HTTPConnection(_PublicConnection, HTTPConnectionPool.ConnectionCls):
    pass


class _HTTPSConnection(_PublicConnection, HTTPSConnectionPool.ConnectionCls):
    pass


class _HTTPPool(HTTPConnectionPool):
    ConnectionCls = _HTTPConnection


class _HTTPSPool(HTTPSConnectionPool):
    ConnectionCls = _HTTPSConnection


class PublicDownloadAdapter(HTTPAdapter):
    def init_poolmanager(self, *args, **kwargs):
        super().init_poolmanager(*args, **kwargs)
        self.poolmanager.pool_classes_by_scheme = {"http": _HTTPPool, "https": _HTTPSPool}

    def proxy_manager_for(self, proxy, **kwargs):
        raise ValueError("媒体下载不支持外部代理。")
