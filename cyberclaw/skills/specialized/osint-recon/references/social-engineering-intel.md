# Summary of Social Engineering Information

## Framework for Constructing Character Profiles

### Information Dimensions

| Dimension | Data Source | Extraction Method |
|------|--------|---------|
| Identity identifier | Page meta tags, GitHub | Regular expression extraction of author/copyright |
| Social Networks | External Links on the Page | `<a href>` Matching Social Media Domain Names |
| Technical Preferences | Language Distribution in GitHub Repositories | GitHub API |
| Geographic location | GitHub location, blog | Personal profile page |
| Professional Information | GitHub company, LinkedIn | Personal Profile Page |
| Contact information | GitHub email, blog contact page | API + page extraction |
| Areas of Interest | GitHub repository topics, blog posts | Repository topics + article categories |

## Cross-Validation of Information

###principle
1.**A single source shall not be relied upon for**— Key information must be corroborated by at least two independent sources.
2.**Timeliness annotation**— The timestamp indicating when the annotated information was obtained; outdated information shall be marked separately.
3.**Confidence Level Rating**:
- 🟢**High**: Confirmed by multiple independent sources
- 🟡**in**: a single reliable source
- 🔴**Low**: Inferred/Unverified

### Common Association Patterns

```
Blog → GitHub link → GitHub username → retrieve email address via the GitHub API
                                  → Retrieve repository information via the GitHub API → Infer the technology stack
                                  → GitHub commit email → Link to other identities

Blog → Bilibili link → Bilibili UID → Bilibili profile page → Followers/following → Interest tags
                                    → Submit a video → Technical field

Username → Cross-platform search → Discover more social accounts
Email → HaveIBeenPwned → Data Breach Records
```

## Social Media Information Extraction

###Bstand
```python
import re

def extract_bilibili_uid(url):
    """Extract the UID from a Bilibili URL."""
    # space.bilibili.com/12345
    m = re.search(r'bilibili\.com/(\d+)', url)
    if m:
        return m.group(1)
    return None
```

###microblog
```python
def extract_weibo_uid(url):
    """Extract the UID from the Weibo URL."""
    # weibo.com/u/12345 or weibo.com/username
    m = re.search(r'weibo\.com/(?:u/)?(\w+)', url)
    if m:
        return m.group(1)
    return None
```

###Zhihu
```python
def extract_zhihu_username(url):
    """Extract the username from a Zhihu URL."""
    # zhihu.com/people/username
    m = re.search(r'zhihu\.com/people/([^/?]+)', url)
    if m:
        return m.group(1)
    return None
```

## Information Summary Report Format

```markdown
# Target Reconnaissance Report

# #📋essential information
| Item | Content | Confidence | Source |
|------|------|--------|------|
| Goal | https://xxx | - | User input |
| Framework | Hexo | 🟢 | HTTP headers + HTML features |
| Server | GitHub Pages | 🟢 | Server header |
| Author | XXX | 🟢 | meta author |
| ... | ... | ... | ... |

# #👤portrait of a man
- **Nickname**: XXX
- **GitHub**: https://github.com/xxx
- **Bilibili**: https://space.bilibili.com/xxx
- **Tech stack**: Python / JavaScript
- **Location**: Shenzhen
- ...

# # 🔗 Association Discovery
- [find1]
- [find2]

# # 📌 Key Findings
1. ...
2. ...

---
* Report generation time: YYYY-MM-DD HH:MM*
* Data sources: target website, GitHub API, and publicly available information from social media*
```

## Privacy and Ethics

- ✅ We only collect**publicly available information**(content that can be accessed without logging in).
- ✅ Do not attempt to log in to another person's account.
- ✅ Do not use the collected information to carry out harassment or social engineering attacks.
- ✅ Cite the source of the information to ensure traceability.
- ❌ We do not collect private communication content.
- ❌ Do not use the information for phishing or any other deceptive purposes.
