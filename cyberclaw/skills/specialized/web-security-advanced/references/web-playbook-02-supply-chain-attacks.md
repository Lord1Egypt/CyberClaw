# Supply Chain Attacks
English: Supply Chain Attacks
- Entry Count: 3
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## NPM Package Name Typosquatting
- ID: supply-typosquat
- Difficulty: intermediate
- Subcategory: Package manager poisoning
- Tags: supply chain, NPM, typosquatting, package poisoning, postinstall
- Original Extracted Source: original extracted web-security-wiki source/supply-typosquat.md
Description:
By registering malicious packages with names highly similar to popular NPM package names (e.g., lodash → 1odash, colors → co1ors), these packages induce developers to install them inadvertently. The malicious packages execute reverse-shell commands, steal environment variables, or implant backdoors within the install/postinstall hooks.
Prerequisites:
- NPMaccount number
- Understand the dependencies of the target project.
- Malicious package infrastructure
Execution Outline:
1.1 Dependence on reconnaissance targets
2. 2. Generate a forged package name
3.3 Constructing a malicious package
4.4. Detection and Forensic Examination
## Poisoning CI/CD Pipelines
- ID: supply-ci-poison
- Difficulty: advanced
- Subcategory: CI/CD attacks
- Tags: Supply chain, CI/CD, GitHub Actions, Jenkins, Pipeline
- Original Extracted Source: original extracted web-security-wiki source/supply-ci-poison.md
Description:
Attack CI/CD pipelines through malicious Pull Requests, injection via Actions, or tampering with build scripts. Attackers can steal build keys, poison build artifacts, or inject backdoor code into the deployment process.
Prerequisites:
- The objective is to use public CI/CD.
- You may submit a PR or fork the repository.
Execution Outline:
1.1 Identify CI/CD configurations
2.2. Workflow injection triggered by PRs
3.3. Actions expression injection
4.4. Constructing product poisoning
## Dependency Obfuscation Attacks
- ID: supply-dependency-confusion
- Difficulty: intermediate
- Subcategory: Dependency Confusion
- Tags: supply chain, dependency confusion, NPM, PyPI, Dependency Confusion
- Original Extracted Source: original extracted web-security-wiki source/supply-dependency-confusion.md
Description:
Exploit the vulnerability in the resolution priority mechanism between the public and private registries, as implemented by package managers. When an enterprise uses its own internal package names, an attacker can register a package with the same name but a higher version number in the public NPM/PyPI registry. The package manager will then prioritize installing the higher-version package from the public registry, thereby executing malicious code.
Prerequisites:
- The internal package name of the target is known.
- Public registry account
Execution Outline:
1.1 Discovering the internal package name
2.2. Register a package with the same name in the public registry.
3.3 Monitor DNS callback confirmation hits
4.4 Impact Assessment and Reporting

