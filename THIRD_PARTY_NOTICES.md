# Third-party notices

CyberClaw is a modified version of other open-source work. The notices below
must be kept in source and binary distributions. Sources were checked
against the upstream repositories on 2026-11-29.

## VulnClaw

- Source: https://github.com/Netw0rkNoob/VulnClaw (fork point `0b34878f`)
- License: MIT. Copyright (c) 2026 UncleC.
- Use: the CyberClaw code base is derived from VulnClaw. Most modules, tests
  and skills come from it. CyberClaw's changes use the same MIT terms (see
  [`LICENSE`](LICENSE)).

## codex-redteam-mode

- Source: https://github.com/chAng-L19/codex-redteam-mode/ (LICENSE blob `3e20a68e`)
- Files: the `cyberclaw/skills/specialized/redteam-*` skills (detail packs,
  `redteam-cve-lookup`, `redteam-cve-validation`, `redteam-recon-intake`).
  They were imported through VulnClaw (commit `edfedc1`); see
  `cyberclaw/skills/CODEX_REDTEAM_MODE_SOURCE.md` for what was imported and
  what was excluded.
- License: MIT. The upstream notice names no copyright holder and is
  reproduced unchanged:

```text
MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## secknowledge-skill

- Source: https://github.com/Pa55w0rd/secknowledge-skill (v2.2.0, commit `078de3ba`)
- Author: Pa55w0rd, as named in the upstream README.
- Files: `cyberclaw/skills/specialized/secknowledge-skill/` and the reference
  documents derived from it.
- License: MIT, as declared in the upstream README ("## License: MIT
  License"). The upstream repository has no LICENSE file and no copyright
  line, so the standard MIT terms are reproduced here with the author named
  in the README:

```text
MIT License

Copyright (c) 2026 Pa55w0rd (as named in the upstream README)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
