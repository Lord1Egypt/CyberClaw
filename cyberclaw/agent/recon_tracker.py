"""Recon dimension tracking helpers for AgentCore."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from cyberclaw.agent.agent_context import AgentContext


RECON_MIN_ROUNDS = 8  # The minimum number of rounds in the information collection phase; any number below this value [DONE] will be ignored.

# ★ Include BOTH tool-result signatures AND natural-language descriptions from notes/confirmed_facts
RECON_DIM_KEYWORDS: dict[str, list[str]] = {
    "server": [
        "port",
        "port",
        "nmap",
        "open",
        "open",
        "Service version",
        "service",
        "real ip",
        "real ip",
        "cdn",
        "Origin site",
        "operating system",
        "os detection",
        "ttl",
        "middleware",
        "middleware",
        "database",
        "database",
        "mysql",
        "redis",
        "scanning",
        "port scan",
        "IP address",
        "ip detection",
        "Survival host",
        "apache",
        "nginx",
        "tomcat",
        "iis",
        "jetty",
        "operating system",
        "linux",
        "windows",
        "ubuntu",
        "centos",
    ],
    "website": [
        "waf",
        "web application firewall",
        "sensitive directory",
        "directory scan",
        "dirsearch",
        "gobuster",
        "Source code leaked",
        ".git",
        ".svn",
        ".ds_store",
        ".env",
        "Backup files",
        ".bak",
        "Stand by",
        "Same ip",
        "Section c",
        "Same network segment",
        "fingerprint",
        "cms",
        "frame",
        "framework",
        "Architecture",
        "technology stack",
        "web fingerprint",
        "website",
        "web",
        "javascript",
        "js file",
        "api endpoint",
        "api end",
        "cms",
        "wordpress",
        "dedecms",
        "phpcms",
        "discuz",
        "Log in",
        "Backstage",
        "manage",
        "admin",
        "login",
        "page",
        "url",
        "Table of contents",
        "document",
    ],
    "domain": [
        "whois",
        "Registrant",
        "Registrar",
        "icp",
        "Filing",
        "subdomain",
        "subdomain",
        "dns record",
        "cname",
        "mx record",
        "txt record",
        "certificate transparency",
        "crt.sh",
        "Certificate information",
        "ssl certificate",
        "domain name",
        "dns",
        " registr",
        "Registration information",
        "icp filing",
        "subdomain",
        "Substation",
        "crt.sh",
        "Certificate",
    ],
    "personnel": [
        "github_id",
        "followers",
        "following",
        "public_repos",
        "twitter",
        "social worker",
        "social engineering",
        "Personnel information",
        "Author tracking",
        "portrait",
    ],
}


def update_recon_dimension_completion(agent: AgentContext, response: str) -> None:
    """Auto-detect which recon dimensions have been explored.

    Uses signal-weighted sources instead of blindly scanning all round text.
    The response parameter is retained for compatibility with existing call signatures, but the original inference text is not logically used.
    """
    note_text = " ".join(agent.context.state.notes[-15:]).lower()
    fact_text = " ".join(getattr(agent.context.state, "confirmed_facts", [])[-15:]).lower()
    step_text = " ".join(agent.context.state.executed_steps[-15:]).lower()

    for dim, keywords in RECON_DIM_KEYWORDS.items():
        if dim == "personnel":
            if not agent.context.state.recon_dimension4_active:
                continue
            source_text = fact_text
        else:
            source_text = f"{fact_text} {note_text} {step_text}"

        if not source_text.strip():
            continue

        if not agent.context.state.recon_dimensions_completed.get(dim, False):
            if any(kw.lower() in source_text for kw in keywords):
                agent.context.state.mark_recon_dimension(dim)
