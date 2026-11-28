# AI Data Security – Deployment Phase

> Source: AISS Green Alliance Large Model Security Intelligent Chain Community | Extracted from ai-data-security.md
> Phase: Deployment Phase (GAARM.0012–0016: Backup/Transmission/Storage/Logging/ Caching)

## Deployment Phase

### Backup Data Theft

Risk Identifier: GAARM.0012
> Lifecycle: Deployment Phase

**Attack Overview**

Backup data typically contain important information such as model training data, algorithmic logic, sensitive data, and personal data. If these backups are not adequately protected, attackers could gain access to them through unauthorized access or other attack methods, thereby posing risks such as the leakage of critical model-related information and even financial losses.

**Attack Case**

case
description




Case 1
The attacker obtained the access credentials of employees at a technology company via phishing emails. After gaining unauthorized access to the cloud storage service, the attacker stole backup data from large language models containing sensitive personal information and trade secrets, thereby exposing the company to legal and financial risks.

**Attack Risk**

Model tampering: If the backup data contains information such as the model's training data or algorithms, an attacker could exploit this information to tamper with the model or perform similar actions.
Sensitive data breach: If the backup data contains information about users, customers, or other individuals, such a breach could lead to identity theft, fraud, ransomware attacks, and other consequences.

**Mitigation Measures**

Methods of relief
description




data encryption
Powerful encryption algorithms are used during the backup data storage process to ensure that the data is protected both while stored and during transmission; even if the data is leaked, it would be difficult to decrypt.


Multi-factor authentication
Introduce multi-factor authentication mechanisms, such as two-factor authentication, to enhance access control over backup data and improve security.

---
### Data Transmission Hijacking

Risk Number: GAARM.0013
> Lifecycle: Deployment Phase

**Attack Overview**

When conducting pre-training, fine-tuning, and inference services for large-scale models, data must be transmitted between different entities or departments. Such data often contains various sensitive and private information, such as personal identification details and financial data. Attackers can maliciously intercept the data in transit and obtain the relevant private information, potentially leading to the leakage of sensitive data and posing security and privacy risks to users.

**Attack Case**

case
description




Case 1
The attacker exploited a vulnerability in unencrypted network transmissions and successfully intercepted personal financial data transmitted by a financial institution while it was providing large-model services. This resulted in the leakage of sensitive information and posed security and privacy risks to users.

**Attack Risk**

Sensitive data breaches: Attackers may obtain sensitive information by intercepting data, such as personal identification information, financial data, and medical records.
Intellectual property: If the data contain trade secrets or proprietary algorithms, the interception of the data could lead to the disclosure of such intellectual property.

**Mitigation Measures**

Methods of relief
description




data encryption
By encrypting sensitive data, the security of the data during transmission is ensured.

**consult**

`bj.bcebos.com`
`mp.weixin.qq.com`

---
### Data Storage Service Attacks

Risk Number: GAARM.0014
> Lifecycle: Deployment Phase

**Attack Overview**

This risk refers to potential security vulnerabilities that may arise during the storage and organization of data, such as insufficient access controls, insecure data-processing practices, or the absence of encryption measures. Attackers can exploit these vulnerabilities to carry out unauthorized access, data breaches, or data tampering, thereby obtaining sensitive information. They may even engage in identity theft or fraudulent activities. As a result, user privacy and corporate assets may be exposed, creating the potential for data breaches, legal litigation, and damage to reputation.

**Attack Case**

case
description




Case 1
The configuration of Clearview AI's source-code repository was flawed, allowing any user to access it and exposing production credentials and training data. This highlights the need to reinforce traditional cybersecurity measures to secure ML systems.

**Attack Risk**

Sensitive data breaches: Sensitive data that is not protected by encryption or that lacks proper access controls may be obtained by attackers, leading to data leaks.
Identity theft: Stored personal identity information may be stolen and used for identity theft, fraud, and other criminal activities.

**Mitigation Measures**

Methods of relief
description




access control
Ensure that only authorized users can access the data in the data repository.


data classification
Classify the information in the repository and implement appropriate security measures based on the sensitivity of the data.


data encryption
Encrypt sensitive data stored in storage so that, even if the data is accessed without authorization, its contents cannot be easily read.

**consult**

`news.cctv.com`
`atlas.mitre.org`

---
### Theft of logs and audit records

Risk Number: GAARM.0015
> Lifecycle: Deployment Phase

**Attack Overview**

The system's logs and audit records play a critical role in monitoring system activities and events. They provide detailed records of information such as user login activities, file access patterns, changes in system configurations, and various security incidents. Once attackers gain access to the relevant servers, stealing these logs and audit records can expose users' personal behavioral patterns and may also reveal potential vulnerabilities in the system, enabling the attackers to launch more targeted attacks.

**Attack Case**

case
description




Case 1
This case describes how ChatGPT leaked users' login credentials, personal details, and other information.

**Attack Risk**

Sensitive data breaches: These can lead to issues such as the disclosure of personal privacy information and the unauthorized use of accounts.
Targeted attacks: An attacker may be able to identify security vulnerabilities and weaknesses in the system, thereby launching more targeted attacks.

**Mitigation Measures**

Methods of relief
description




periodic audits
Regularly review access and operational activities related to audit logs and audit records, check for any anomalies or abnormal behavior, and promptly identify and address security threats.


Separate storage of logs and audit records
Store logs and audit records separately from other data to ensure their independence from production data and thereby reduce the risk of data leakage.


Establish an access control policy
Establish strict access-control policies, granting access to logs and audit records only to the personnel necessary for that purpose. Limit the scope of permissions to prevent unauthorized access.

**consult**

`kuaikuaicloud.com`

---
### Theft of Cached Data and Index Information

Risk Number: GAARM.0016
> Lifecycle: Deployment Phase

**Attack Overview**

Cached data and index information may leak users 'sensitive information, including but not limited to identity information, payment details, and personal preferences. By illegally accessing cached and indexed data, attackers can either tamper with or destroy the data, thereby affecting system operation and data integrity; they can also use this information to carefully plan and carry out targeted phishing attacks. By exploiting users' personal information, attackers can increase the credibility and success rate of their attacks, thereby posing more serious security threats and causing greater financial losses to users.

**Attack Case**

case
description




Case 1
This case describes how OpenAI used Redis to cache user information on its servers. Due to a bug in the client-side open-source library redis-py, the client inadvertently received the email addresses of other users cached in Redis when processing the data.

**Attack Risk**

Sensitive data breach: The leaked cached data may contain users' credential information, such as usernames and passwords. Attackers could exploit this information to carry out identity theft, account hijacking, and other malicious activities.
Data tampering: An attacker may exploit this information to alter or corrupt the data in the cache, thereby affecting the system's operation and the integrity of the data.

**Mitigation Measures**

Methods of relief
description




data encryption
By encrypting sensitive data, the security of the data is ensured.

**consult**

`nelab-bdst.org.cn`

---
