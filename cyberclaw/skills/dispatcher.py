"""CyberClaw Skill Dispatcher — match user requests to appropriate Skills."""

from __future__ import annotations

from typing import Any, Optional

from cyberclaw.skills.loader import list_core_skills, list_specialized_skills, load_skill_by_name

# ── Request → Skill mapping ────────────────────────────────────────

SKILL_INTENT_MAP: dict[str, list[str]] = {
    # Core skills
    "Penetration testing | pentest | full process | Let's test it out.": ["pentest-flow"],
    "Information gathering | Reconnaissance | Recon | Port scanning | Scanning ports | Subdomains": ["recon"],
    "Vulnerability discovery | Vulnerability scanning | vulnerability | What vulnerabilities are there?": ["vuln-discovery"],
    "Vulnerability exploitation | exploit | PoC | exploiting vulnerabilities": ["exploitation"],
    "Post-exploitation | post-exploitation": ["post-exploitation"],
    "Report | Generate Report": ["reporting"],
    "Bypassing WAF | WAF bypass techniques | WAF bypass": ["waf-bypass"],
    # Specialized skills — original
    "Web penetration testing | Web testing | Website testing": ["web-pentest"],
    "Android | Android | APK | app testing": ["android-pentest"],
    # Specialized skills — from Sec-Skill
    "Reverse engineering | signature recovery | Burp replay | JS signature | client-side reverse engineering | request chain | replay | signature": ["client-reverse"],
    "Packet capture | packet | Frida | Jadx | hooking | SSL pinning | scrcpy": ["client-reverse"],
    "Browser signing | anti-crawling | antibot | token generation | cookie redirection": ["client-reverse"],
    "Web Security Advanced | Injection | SQL Injection | XSS | SSRF | SSTI | XXE | Command Injection | Deserialization | RCE | Remote Code Execution": [
        "web-security-advanced"
    ],
    "CORS | GraphQL | WebSocket | OAuth | Request smuggling | JWT | CSRF | Prototype pollution": ["web-security-advanced"],
    "Authentication vulnerability | logic vulnerability | authorization bypass | IDOR | payment logic | file upload | path traversal | authentication flaw | logic flaw | authorization bypass | payment logic | file upload | path traversal": ["web-security-advanced"],
    "AI security | MCP security | prompt injection | tool abuse | agent security | model security": ["ai-mcp-security"],
    "AI infiltration | Large-model security | LLM security | Prompt injection | Tool abuse": ["ai-mcp-security"],
    "MCP poisoning | skills supply chain | character escape | data leakage | prompt leakage": ["ai-mcp-security"],
    "Internal network penetration | lateral movement | privilege escalation | persistence | tunneling | proxying | domain penetration | AD attacks": ["intranet-pentest-advanced"],
    "adcs|exchange|sharepoint|mimikatz|kerberoasting|dcsync|pth": ["intranet-pentest-advanced"],
    "Credential theft | bypassing Bloodhound, FRP, Chisel, Ligolo, and AMSI": ["intranet-pentest-advanced"],
    "Tools | Commands | Encoding | Decoding | Reverse Shell | Password Attacks | hashcat": ["pentest-tools"],
    "sqlmap|nmap|nuclei|ffuf|burp|impacket|crackmapexec": ["pentest-tools"],
    "Quick lookup | payload | bypassing alerts | rapid verification | checklist | inspection checklist": ["rapid-checklist"],
    "Comprehensive guide to payloads | Bypassing | Quick search | Quick-search cards | Rapid recall": ["rapid-checklist"],
    # SecKnowledge: practical CTF/SRC/Web+AI security testing knowledge base
    "src|vulnerability discovery|crowdsourced testing|Btian|edusrc|cnvd": ["secknowledge-skill"],
    "WooYun | Wuyun | Xianzhi | l1-l4 | gaarm | OWASP WSTG | OWASP LLM | OWASP ASI": ["secknowledge-skill"],
    "bug bounty | vulnerability hunting | bounty | vulnerability hunter | vulnerability hunter": ["secknowledge-skill"],
    "Practical Security Testing | Security Testing Knowledge Base | Web + AI | Web AI Security | AI Application Security Testing": [
        "secknowledge-skill"
    ],
    "CTF source code | CTF vulnerability discovery | Comprehensive CTF penetration testing | CTF AI | CTF MCP | CTF Agent": ["secknowledge-skill"],
    # Crypto toolkit
    "Encoding | Decoding | Base64 | Base32 | Hex | URL encoding | Encryption | Decryption | Hashing | Hash": ["crypto-toolkit"],
    "MD5|SHA|AES|DES|RSA|JWT|ROT13|Caesar|Morse|Rail fence cipher": ["crypto-toolkit"],
    "Base64 decoding | Base64 encoding | Hex decoding | URL decoding | Unicode decoding | HTML decoding": ["crypto-toolkit"],
    "Cryptography | crypto | cipher | decrypt | encrypt | encode | decode": ["crypto-toolkit"],
    "Morse code | Caesar cipher | Vigenère cipher | Bacon cipher | Base58": ["crypto-toolkit"],
    # ── CTF specialized skills ──────────────────────────────────────
    # ctf-web: CTF Web Attack Knowledge Base
    "CTF | Capture the Flag | Flag | Weak Comparison | Space-Based Bypass | Regular Expression Bypass | RCE | Code Audit | Eval Bypass | highlight_file": ["ctf-web"],
    "0e|MD5 bypass|preg_match bypass|type bypass|type juggling|weak typing": ["ctf-web"],
    "Echo|No echo|blind RCE|command execution bypass|PHP code auditing|SSTI injection": ["ctf-web"],
    # ctf-crypto: CTF Cryptographic Attack Knowledge Base
    "RSA attacks | small exponent | common-multiplicity attack | Wiener | Coppersmith | padding oracle attack": ["ctf-crypto"],
    "EC attack | subgroup | discrete logarithm | ECDSA | ED25519 | Pollard's rho algorithm": ["ctf-crypto"],
    "LFSR|LCG|PRNG|MT19937|Random-number prediction|stream cipher": ["ctf-crypto"],
    "lwe|grid attack|lll|cvp|svp|lattice-based protocol": ["ctf-crypto"],
    "Classical ciphers | Vigenère | Caesar | Columnar transposition | Substitution cipher | Frequency analysis": ["ctf-crypto"],
    # ctf-misc: CTF Miscellaneous Knowledge Base
    "pyjail|Python sandbox|jail escape|sandbox_escape|Python jail": ["ctf-misc"],
    "bashjail|bash sandbox|restricted shell|rbash escape": ["ctf-misc"],
    "Encoding chain | Multilayer encoding | Miscellaneous | misc | Steganography | stego": ["ctf-misc"],
    "ctfd | Flag Capture Platform | Flag Submission | Challenge Download": ["ctf-misc"],
    # ── OSINT specialized skill — refined routing ───────────────────
    # osint-recon: Full-dimension recon (OSINT + social engineering)
    # Triggered only when user explicitly mentions social engineering / OSINT / author tracking
    "Social engineering | Social work | Author tracking | Person tracking | Target profiling | Person profiling | social engineering | person tracking | author tracking | profiling": ["osint-recon"],
    "Cross-platform | Username search | Identity linking | GitHub tracking | Bilibili tracking": ["osint-recon"],
    # Full/deep recon — trigger osint-recon for comprehensive 4-dimension collection
    "Comprehensive reconnaissance | In-depth reconnaissance | Complete information gathering | Comprehensive information gathering | In-depth information collection | Collection of basic information": ["osint-recon"],
}


class SkillDispatcher:
    """Dispatches user input to the most appropriate Skill.

    Kept as a thin compatibility layer over the deterministic
    :class:`~cyberclaw.skills.resolver.SkillResolver`: ``dispatch`` returns the
    resolver's primary skill for older callers, while :meth:`resolve` exposes
    the full :class:`~cyberclaw.skills.resolver.SkillSelection` bundle.
    """

    def resolve(self, user_input: str, **kwargs: Any) -> Any:
        """Resolve user input into a full :class:`SkillSelection` bundle."""
        from cyberclaw.skills.resolver import SkillQuery, SkillResolver

        query = SkillQuery.from_input(user_input, **kwargs)
        return SkillResolver().resolve(query)

    def dispatch(self, user_input: str) -> Optional[dict[str, Any]]:
        """Match user input to a Skill and load its primary.

        Args:
            user_input: Natural language input from the user.

        Returns:
            Loaded primary skill dict, or None if no skill matched (unrelated,
            non-security input no longer auto-injects ``pentest-flow``).
        """
        selection = self.resolve(user_input)
        if selection.primary:
            return load_skill_by_name(selection.primary)
        return None

    def list_all_skills(self) -> list[dict[str, str]]:
        """List all available skills with name and description."""
        skills = []
        for name in list_core_skills():
            skill = load_skill_by_name(name)
            if skill:
                skills.append(
                    {
                        "name": skill["name"],
                        "description": skill.get("description", ""),
                        "type": "core",
                        "format": skill.get("format", "flat"),
                        "references": str(len(skill.get("references", []))),
                    }
                )
        for name in list_specialized_skills():
            skill = load_skill_by_name(name)
            if skill:
                skills.append(
                    {
                        "name": skill["name"],
                        "description": skill.get("description", ""),
                        "type": "specialized",
                        "format": skill.get("format", "flat"),
                        "references": str(len(skill.get("references", []))),
                    }
                )
        return skills
