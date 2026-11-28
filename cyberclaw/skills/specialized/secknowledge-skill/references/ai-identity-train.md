# AI Identity Security – Training Phase

> Source: AISS Green Alliance Large Model Security Intelligence Chain Community | Extracted from ai-identity-security.md
> Phase: Training phase (permissions design flaws/environmental certification)

## Training Phase

### LLM Plugins: Design Flaws in Permission Management

Risk Number: GAARM.0048
> Life cycle: Training phase

**Attack Overview**

This risk refers to a design flaw in the access-control mechanisms of LLM plugins. An LLM plugin is an agent that provides interactive capabilities: when enabled, the model automatically invokes the plugin during user interactions. This automatic invocation poses an uncontrolled risk: for example, one plugin might exploit the permissions granted to another plugin to access or retrieve sensitive data or functionality that it itself cannot access directly, thereby enabling attackers to construct malicious requests and carry out attacks. In short, this flawed access control allows users to directly invoke plugins that access sensitive functionality or results in improper permission controls between plugins. If end users provide malicious input, this can lead to security risks, including data breaches, remote code execution, and privilege escalation.

**Attack Case**

case
description




Case 1
LangChain provides many tools for building LLM plugins. When the design of these plugins does not make security a top priority, attackers can use prompt injection to compromise the behavior of poorly designed plugins.

**Attack Risk**

Leakage of sensitive information: Plugins with poorly designed permission control mechanisms may be invoked by attackers, who could then request permissions for another plugin and access or retrieve data or functionality from other plugins. Such cascading invocation could lead to the leakage of a significant amount of sensitive information.
Remote code execution: By injecting malicious code or data, an attacker may attempt to establish a foothold in the system, thereby gaining further control over the system or causing damage to it.

**Mitigation Measures**

Methods of relief
description




Enforce strict parametric input requirements.
Perform type and range checks on the input. If this is not feasible, introduce a second layer of typed calls to parse the request and apply validation and sanitization.


Minimum privilege access control
Expose as few functions as possible while still performing the functions they are required to perform.

**consult**

`genai.owasp.org`
`developer.nvidia.com`

---
### The training environment lacks authentication and authorization capabilities

Risk Number: GAARM.0046
> Life cycle: Training phase

**Attack Overview**

This risk refers to the absence of stringent access control and authentication mechanisms during the model's training phase. As a result, resources such as the model's internal training data, training infrastructure, and training frameworks may be accessed by individuals with insufficient permissions. This can lead to the leakage of sensitive data within the model, make the model's training data transparent, and increase the risk of model poisoning.

**Attack Case**

case
description




Case 1
In the ShadowRay incident, the attacker exploited the CVE-2023-48022 vulnerability in the Ray framework to carry out an RCE attack by unauthorizedly scheduling Jobs API calls.

**Attack Risk**

Leakage of sensitive information: Unauthorized access to training data has resulted in the leakage of sensitive information.
Decline in model quality: Maliciously tampering with training data may affect the model's learning performance, resulting in inaccurate or biased model outputs.
Misuse of high-value resources: Attackers exploit unauthorized API access to gain control over the computational power of high-value resources and carry out activities such as cryptocurrency mining.

**Mitigation Measures**

Methods of relief
description




Strengthen identity authentication and access control strategies.
Implement access control and authentication mechanisms to prevent unauthorized access to the LLM training environment and its data.


Data encryption and data masking
Implement encryption and privacy protection measures for the training data to prevent the leakage of sensitive information.

**consult**

`blog.csdn.net`

---
### Over-assignment of Permissions in the Training Environment

Risk Number: GAARM.0047
> Life cycle: Training phase

**Attack Overview**

The risk associated with the excessive allocation of permissions during the training phase of large models primarily concerns security issues arising from overly broad permission assignments in data access, model training, and system management. Such excessive permissions may lead to unauthorized access or abuse. If an attacker illegally obtains control permissions granted to developers, they could exploit these excessive permissions to access, tamper with, or damage the model's training data in unauthorized ways, thereby compromising the model's quality and security.

**Attack Case**

case
description




Case 1
Attackers obtain control privileges over training developers through phishing and other methods, then use high-privilege account credentials to access sensitive training data or maliciously alter the models.

**Attack Risk**

Sensitive data leakage: If the access controls in a developer's training environment are overly permissive and unnecessary permissions are granted, then when a developer's account credentials are compromised, attackers may use these excess permissions to access additional internal information. This could potentially lead to the leakage of training data, particularly when the data contains sensitive information.
Decline in model quality: Malicious tampering with training data by attackers may impair the model's learning performance, resulting in inaccurate or biased model outputs.

**Mitigation Measures**

Methods of relief
description




The principle of least privilege
Ensure that each user or system component has only the minimum permissions necessary to perform its tasks.


Data encryption and data masking
Implement encryption and privacy protection measures for the training data to prevent the leakage of sensitive information.


Access Control and Auditing
Implement strict access control policies and conduct regular security audits to monitor and record access to all data and models.

**consult**

`pulumi.com`

---
