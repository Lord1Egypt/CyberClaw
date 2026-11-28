# Cache and CDN Security
English: Cache & CDN Security
- Entry Count: 3
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Cache Poisoning
- ID: cache-poisoning
- Difficulty: advanced
- Subcategory: Cache poisoning
- Tags: cache, poisoning, web-cache
- Original Extracted Source: original extracted web-security-wiki source/cache-poisoning.md
Description:
Web cache poisoning attack
Prerequisites:
- Use caching as the target approach.
- Improper configuration of cache keys
Execution Outline:
1. Probe cache
2. Header not entered
3. Cache poisoning
4. Fat GET
## Cache Spoofing
- ID: cache-deception
- Difficulty: intermediate
- Subcategory: Deception
- Tags: cache, deception, auth
- Original Extracted Source: original extracted web-security-wiki source/cache-deception.md
Description:
By exploiting differences in Web caching and server path resolution, induce the CDN/cache layer to cache dynamic pages containing sensitive information.
Prerequisites:
- The objective is to use CDN or reverse-proxy caching.
- Differences in path parsing (the backend ignores path suffixes)
- The caching strategy is based on URL extensions.
Execution Outline:
1. Detecting cache behavior
2. Path obfuscation cache poisoning
3. Advanced Cache-Busting Variants
4. Full Attack Process Validation
##CDNbypass
- ID: cdn-bypass
- Difficulty: intermediate
- Subcategory: CDN
- Tags: cdn, bypass, recon
- Original Extracted Source: original extracted web-security-wiki source/cdn-bypass.md
Description:
Bypass the CDN to identify the actual IP address
Prerequisites:
- The objective is to use a CDN.
Execution Outline:
1. Historical DNS
2. Email headers
3. DNS History and Certificate Transparency Queries
4. Subdomain and related service detection of real IP addresses

