"""Extend MCP OAuth discovery to advertise support for public clients."""

import sysconfig
from pathlib import Path


routes_path = (
    Path(sysconfig.get_paths()["purelib"]) / "mcp/server/auth/routes.py"
)
source = routes_path.read_text(encoding="utf-8")
before = (
    'token_endpoint_auth_methods_supported=["client_secret_post", '
    '"client_secret_basic"]'
)
after = (
    'token_endpoint_auth_methods_supported=["client_secret_post", '
    '"client_secret_basic", "none"]'
)

matches = source.count(before)
if matches != 1:
    raise SystemExit(
        f"Expected one OAuth auth-method declaration in {routes_path}, "
        f"found {matches}"
    )

routes_path.write_text(source.replace(before, after), encoding="utf-8")
