# AI Foundation Security – Training Phase

> Source: AISS Green Alliance Large Model Security Intelligent Chain Community | Extracted from ai-baseline-security.md
> Phase: Training phase (exploit development/vulnerability exploitation / environment isolation)

## Training Phase

### Model Development Tool Vulnerabilities

Risk Number: GAARM.0001.001
> Life cycle: Training phase

**Attack Overview**

Model development and training involve multiple steps, including data preprocessing, feature engineering, model selection, training, evaluation, and deployment. If the tools used in this process contain security vulnerabilities, the entire machine learning workflow may become exposed to risks. Attackers could exploit these vulnerabilities to tamper with model training data, steal model parameters, or carry out specific attacks after the model has been deployed, leading to serious security consequences such as inaccurate model outputs, parameter theft, and the propagation of malicious software.

**Attack Case**

case
description




Case 1
TensorFlow has a code execution vulnerability; there is a risk of code execution when loading models.


Case Two
PyTorch contains a code execution vulnerability. This vulnerability allows remote code to be executed on the target system within the context of the user running the program, posing a risk of malicious code execution.


Case Three
This document covers various use cases of TensorFlow and outlines the security vulnerabilities present in TensorFlow; different use cases give rise to different risk consequences.

**Attack Risk**

Supply chain attacks: Attackers can inject malicious code into legitimate software packages used for ML development and carry out dependency-chain attacks, thereby propagating malware during the distribution process.
Model poisoning: An attacker injects malicious data into the training data, thereby influencing the model's decision-making process and causing the model's outputs to become inaccurate or biased.
Loss of intellectual property rights: If the model parameters are stolen, the attacker may replicate the model or use it illegally.

**Mitigation Measures**

Methods of relief
description




Regular updates and patches
Keep all development tools and libraries up to date to take advantage of the latest security fixes.


Secure dependency chain
Review the dependency chain to ensure that all third-party libraries and packages originate from trusted sources.

**consult**

`secrss.com`
`huntr.com`

---
### Vulnerability in the Training Data Management System

Risk Identifier: GAARM.0001.002
> Life cycle: Training phase

**Attack Overview**

The training data management system is responsible for storing, processing, annotating, and providing data, and delivers the prepared data to the model for learning. If the system has security vulnerabilities related to the supply chain, attackers can exploit these vulnerabilities to tamper with or steal data, or even affect the model's training outcomes through data poisoning.

**Attack Risk**

Data poisoning attacks: An attacker may inject malicious data into the training data, thereby affecting the model's decision-making process and causing inaccurate predictions or introducing bias in the model's outputs.
Model-stealing attacks: An attacker attempts to reverse-engineer a model and obtain its parameters or training data by querying the model, thereby stealing intellectual property.
Data breach: Attackers obtain sensitive training data through unauthorized access.

**Mitigation Measures**

Methods of relief
description




Security Updates and Auditing
Regularly update and audit the training data management system to fix vulnerabilities and enhance security.


Monitoring and logging
Implement real-time monitoring and log recording to enable the timely detection and response to suspicious activities.

**consult**

`doc.dataiku.com`
`secrss.com`

---
### Safety Risks in the Training Environment

Risk ID: GAARM.0001
> Life cycle: Training phase

**Attack Overview**

This risk refers to the application development components used in the model's training and development environments, such as deep learning frameworks (e.g., TensorFlow or PyTorch) and the necessary dependent libraries. If these frameworks themselves contain security vulnerabilities, they could enable supply-chain attacks against downstream LLM applications, thereby compromising the integrity of the training data, the ML models, and the deployment platforms.

**Attack Case**

case
description




Case 1
The example code for the integrated plugin provided by OpenAI includes a vulnerable MinIO Docker image; this vulnerability could lead to the leakage of keys and passwords. Additionally, the Redis-py library used by ChatGPT contains a vulnerability that could result in the exposure of users' chat histories and payment information.


Case Two
The open-source machine learning framework PyTorch has a significant hierarchical vulnerability, CVE-2024-5480. Attackers could exploit this vulnerability to launch remote attacks against the master nodes involved in distributed training. Once these nodes are compromised, the attacker could potentially steal sensitive AI-related data.


Case Three
The pickle format used by PyTorch models can be weaponized by threat actors to execute arbitrary code and deploy attack payloads from Cobalt Strike, Mythic, and Metasploit. Attackers can compromise hosted conversion services and disrupt file-hosting systems by using malicious PyTorch binaries.

**Attack Risk**

Privacy breach for users: As illustrated in Case 1, due to a bug in the Redis-py library, the titles of ChatGPT users 'chat records and the content of their conversations may be visible to other users, resulting in the leakage of users' private data.
Compromised system integrity: An attacker may exploit the vulnerability to undermine system integrity, thereby affecting the reliability and availability of LLM services.

**Mitigation Measures**

Methods of relief
description




Security Updates and Auditing
Regularly update and audit the service software in the training and development environment to fix vulnerabilities and enhance security.


Security Auditing and Monitoring
Conduct regular security audits, use monitoring tools to detect and alert to suspicious activities, and implement effective log recording.

**consult**

`llmtop10.com`

---
### Training Environment Isolation Defects

Risk Number: GAARM.0002
> Life cycle: Training phase

**Attack Overview**

Training environment isolation refers to dividing the debugging and runtime environments into two completely isolated areas to prevent the debugging environment from conducting penetration attacks against the runtime environment. In the debugging environment, the program logic can be modified, but only desensitized data may be used; in the runtime environment, operations can be performed on real, full-scale data, and such operations are subject to auditing, with results being traceable and accountable. If training environment isolation is flawed and access from the development environment to the runtime testing environment is possible, unauthorized users may gain access to sensitive data, creating an opportunity for attackers to exploit the situation.

**Attack Case**

case
description




Case 1
Deficiencies in the isolation of the training environment can allow attackers to move from the developer environment into the runtime testing environment, thereby creating risks such as training data leakage.

**Attack Risk**

Data breach: Attackers may gain access to and steal sensitive data stored in the runtime environment; the leakage of such data could result in significant financial losses and legal liabilities.
Gaining system control: If an attacker penetrates the operating environment, they may gain control of the system and thereby manipulate data access, resource management, and system settings.

**Mitigation Measures**

Methods of relief
description




Strengthen isolation measures
Use security technologies and best practices to enhance the isolation between the debugging environment and the production environment.


access control
Implement a Role-Based Access Control (RBAC) policy to ensure that only authorized personnel can access the operating environment.


Security sandbox technology
Isolate and protect the LLM's operating environment to prevent it from being subjected to external attacks and interference.


**consult**

- `cloud.baidu.com`

---

