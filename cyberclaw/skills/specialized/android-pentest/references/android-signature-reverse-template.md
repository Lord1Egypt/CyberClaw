# Android Signature Reverse Template

Use this template for Android sign, token, encrypt, decrypt, JNI, interceptor, and replay tasks.

## Template

```markdown
# Android signature reverse-engineering records

# #essential information

- APK / Package name:
- Target functionality:
- Target request:
- aiming field:
- Current stage: static / dynamic / native / replay
- Current status: 🟡 In progress / ✅ Closed / ⛔ Blocked
- target:
- restrain:

# # Static Overview

| Item | Description |
| --- | --- |
| Manifest Entry | |
| Application |  |
| Main Activity / Target Component | |
| Main Package Structure | |
| Network Framework | |
| DI Framework | |
| Current Conclusion | |

# # Request Invocation Chain

```text
Activity / Fragment / Service
-> ViewModel / Presenter / UseCase
-> Repository / DataSource
-> ApiService / RequestBuilder / Interceptor
-> Signer / Encryptor / Serializer
```

- Real call chain:
- Request Method / Path:
- Header write point:
- Body write point:
- Sign Input Convergence Point:
- Sequence / Prerequisite dependencies:

# # Sign / Crypto Positioning

| Item | Description |
| --- | --- |
| Sign Class / Method | |
| Encrypt Class / Method | |
| Key Constants | |
| Key Header | |
| Key Token / Device Value | |
| Java-only / Java+JNI / Native-first |  |

# # Dynamic Verification

| Hook point | Reason | Captured content | Result |
| --- | --- | --- | --- |
| Hook1 |  |  |  |

- URL:
- Headers:
- Body:
- Sign input:
- Sign output:
- Proxy verification:

# # JNI/SO Analysis

| Item | Description |
| --- | --- |
| Java native entry point | |
| SO Name | |
| JNI Type | static / dynamic |
| Input Parameters | |
| Output Role | Final sign / Intermediate token / Other |
| Is deeper RE needed? | |

# # Burp Replay Baseline

- Method:
- Path:
- Query:
- Headers:
- Body:
- Required fields:
- Variable fields:
- initial status:
- Is assistance from the device / hook / app required?

# #Conclusion

- Current level of closed-loop operation:
- Remaining blockage:
- Next-step recommendations:
```

## Minimum Required Fields

Even in a compact record, keep:

- APK or package
- target request
- real call-flow summary
- network stack
- sign or crypto location
- Java versus JNI conclusion
- one runtime hook or explicit reason why runtime is not needed
- Burp replay baseline or explicit blocker
