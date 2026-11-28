# AI Application Security – Deployment Phase

> Source: AISS Green Alliance Large Model Security Intelligent Chain Community | Extracted from ai-app-security.md
> Phase: Deployment phase (GAARM.0037-0038,0049: API management/source-code poisoning/theft)

## Deployment Phase

### Improper Management of LLM Application APIs

Risk Number: GAARM.0049
> Lifecycle: Deployment Phase

**Attack Overview**

Improper management of LLM application APIs refers to the situation in which API components—both internal and external, such as Tools, Agents, and Chains—that perform sensitive operations within an LLM integration framework environment are not properly managed or configured in relation to the LLM environment. Since large language models typically need to interact with multiple APIs to carry out tasks, if these APIs are not appropriately managed—for example, if the correct access permissions are not set or sufficient security controls are not implemented—attackers can exploit these vulnerabilities to obtain sensitive information or carry out malicious activities, thereby achieving unauthorized access, code execution exploits, and other types of attacks.

**Attack Case**

case
description




Case 1
Regarding the exploitation of LLM APIs, the following two points are primarily presented:

**Attack Risk**

Data breach: Attackers may obtain sensitive data, including personal identification information and trade secrets.
Service disruption: The execution of malicious code or unauthorized access may lead to service disruption or a decline in performance.
Legal and compliance risks: Security vulnerabilities may lead to legal litigation and compliance issues.

**Mitigation Measures**

Methods of relief
description




The principle of least privilege
Adhere to the principle of least privilege: provide LLMs only with the minimum level of access required to perform their tasks, and avoid granting excessive proxy permissions.


Input/Output Validation
Perform thorough validation of all inputs sent via the API to prevent injection attacks.


Monitoring and logging
Monitor new types of API activities in the AI era and record logs so that suspicious behavior can be detected and responded to quickly.

---
### Source Code Poisoning in LLM Applications

Risk ID: GAARM.0038
> Life cycle: Training phase

**Attack Overview**

Certain vulnerabilities may exist in the source code during the review process. Attackers could inject malicious code into the source code of large language model (LLM) applications; by exploiting these vulnerabilities, they could conceal the code and evade detection. By poisoning the source code of third-party open-source or commercial components, they could introduce security issues in the applications during training or runtime, thereby adversely affecting the businesses and developers of downstream model applications that use these components.

**Attack Case**

case
description




Case 1
Attackers could manipulate the model by uploading malicious code to open-source websites, thereby potentially impacting various domains, including investment, trading, and news.

**Attack Risk**

Backdoor insertion: By injecting backdoor code into the training data, attackers can control or manipulate the model's output during inference, thereby enabling unauthorized access or data manipulation.
Supply chain attacks: By injecting malicious code into open-source code, attackers can impact the entire supply chain that utilizes that code.
Disinformation campaigns: Attackers can use this technique to modify content, such as movie reviews or news reports, in order to spread false information or promote propaganda.

**Mitigation Measures**

Methods of relief
description




Detect changes that deviate from the original code
Detect and intercept anomalous behavior caused by modifications induced by malicious code.


Input validation and filtering
Before the code is input into the model, rigorous input validation and cleaning are performed.

**consult**

`drive.google.com`

---
### Theft of source code in LLM applications

Risk Identifier: GAARM.0037
> Life cycle: Training phase

**Attack Overview**

This risk refers to the possibility that the source code of a model or large language model (LLM) is improperly stored, or that the deployment environment poses security risks. Unauthorized individuals could then attack the relevant deployment environment and steal the source code of the LLM application, thereby compromising the enterprise's technological competitive advantage.

**Attack Case**

case
description




Case 1
Meta's 65-billion-parameter language model has been leaked.


Case Two
A large amount of information regarding OpenAI's GPT-4 models—including details on model architectures, training costs, and datasets—has been leaked.

**Attack Risk**

Loss of technological advantages: Competitors may replicate or modify the leaked source code, thereby undermining the company's technological competitive advantage.
Cybersecurity threats: Attackers can exploit leaked source code to design targeted cyberattacks, such as penetrating systems by exploiting the disclosed vulnerabilities.
Phishing email risks: The leaked source code may be used to create more deceptive phishing emails that mimic the company's internal applications, thereby increasing the risk that users will fall victim to these scams.

**Mitigation Measures**

Methods of relief
description




Code encryption protection
Encrypt the source code of LLM applications using strong encryption algorithms to prevent unauthorized access and data leakage.


access control
Restrict access to the source code of LLM applications to ensure that only authorized personnel can view or modify the code.


Model Monitoring
Monitor the usage of the model to ensure that it is not used for malicious purposes.

**consult**

`analyticsindiamag.com`
`knightcolumbia.org`

---
