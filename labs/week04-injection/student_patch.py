from ipaddress import IPv4Address


def authenticate(connection, username: str, password: str):
    return connection.execute(
        "SELECT id, username FROM users WHERE username = ? AND password = ?",
        (username, password),
    ).fetchone()


def ping_argv(host: str) -> list[str]:
    address = IPv4Address(host)
    return ["ping", "-c", "1", str(address)]