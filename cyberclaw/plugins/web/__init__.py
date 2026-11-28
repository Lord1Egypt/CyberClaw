from __future__ import annotations

from cyberclaw.plugins.web.headers import SecurityHeadersPlugin
from cyberclaw.plugins.web.js_endpoints import JavaScriptEndpointsPlugin
from cyberclaw.plugins.web.jwt import JWTClaimsPlugin

BUILTIN_WEB_PLUGINS = (
    SecurityHeadersPlugin,
    JWTClaimsPlugin,
    JavaScriptEndpointsPlugin,
)


__all__ = [
    "BUILTIN_WEB_PLUGINS",
    "JWTClaimsPlugin",
    "JavaScriptEndpointsPlugin",
    "SecurityHeadersPlugin",
]
