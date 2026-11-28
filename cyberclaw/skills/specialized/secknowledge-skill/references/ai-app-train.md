# AI Application Security – Training Phase

> Source: AISS Green Alliance Large Model Security Intelligent Chain Community | Extracted from ai-app-security.md
> Phase: Training phase (GAARM.0034–0036: third-party components/plugins/unsecure code)

## Training Phase

### Handling Unsafe Outputs in LLM Applications

Risk Number: GAARM.0035.003
> Life cycle: Training phase

**Attack Overview**

This risk refers to a security vulnerability that arises when downstream components receive outputs from large language models (LLMs)without conducting appropriate scrutiny. The downstream components include various functional agents. In the absence of appropriate output processing, attackers may exploit these agents to carry out attacks. For example, an attacker could input specific text to induce the LLM to generate responses containing sensitive information, thereby stealing user data; alternatively, the LLM could directly produce unintended attack payloads, leading to vulnerabilities such as RCE or SSRF in the downstream systems.

**Attack Case**

case
description




Case 1
CVE-2023-29374 is an arbitrary code execution vulnerability in Langchain. Programs using Langchain versions 0.0.131 or earlier and invoking the Langchain LLMMathChain chain are subject to a security risk involving arbitrary command execution. This could lead to the leakage of sensitive information, such as OpenAI keys, and could result in issues such as the Langchain server being compromised.


Case Two
Auto-GPT@v0.4.3: The previous version contained a path traversal vulnerability, which could lead to the execution of arbitrary code on the Auto-GPT host. This vulnerability can be exploited outside the target environment. Attackers may exploit this vulnerability to launch targeted attacks against the target, thereby compromising the security of the website's system.

**Attack Risk**

Leakage of sensitive information: LLMs sometimes fail to sanitize JavaScript in their responses. In such cases, an attacker could use a carefully crafted prompt to induce the LLM to return a valid JavaScript payload. When the victim's browser parses this payload, the victim may be attacked, leading to the leakage of sensitive information, such as the disclosure of conversation history.
Arbitrary code execution: An attacker can exploit the vulnerability to execute arbitrary code. This could allow the attacker to carry out malicious activities on the server, such as installing backdoors, extracting sensitive data, or disrupting services.
directional

**Mitigation Measures**

Methods of relief
description




Zero Trust Framework
Within this framework, every request to access a resource is treated as originating from an untrusted network. The system then inspects, authenticates, and verifies such requests, thereby enhancing system security.


Sandbox environment
Try using a sandbox environment to execute code in order to ensure greater system security. For example, executing code only within a dedicated temporary Docker container can significantly limit the potential impact of malicious code.

**consult**

`genai.owasp.org`
`cloud.baidu.com`
`akto.io`
`journal.hexmos.com`
`systemweakness.com`

---
### Application of Traditional Vulnerability Risks in LLMs

Risk Number: GAARM.0035.002
> Life cycle: Training phase

**Attack Overview**

Traditional application security vulnerabilities are not only present in conventional software systems; they may also exist in LLM applications. For example, common types of attacks targeting API interfaces, account takeover attacks, and code execution vulnerabilities continue to pose risks in LLMs.Therefore, during the training phase, security best practices must be strictly followed to ensure that the system has sufficient protection capabilities against these traditional risks. Failure to do so could lead to a range of hazards, including service disruptions, account takeover, and data tampering.

**Attack Case**

case
description




Case 1
The case study describes signs that ChatGPT was subjected to a DDoS (Distributed Denial of Service) attack: external attackers attempted to overload and crash the network or server by repeatedly sending Ping requests.


Case Two
The ChatGPT-Next-Web application has an SSRF vulnerability (CVE-2023-49785) that can be exploited to probe internal network resources.

**Attack Risk**

Service disruption: Denial-of-service (DoS) attacks or resource exhaustion may cause LLM applications to become unresponsive to user requests, thereby impacting business continuity.
System control: A vulnerability involving remote code execution or script execution could allow an attacker to take control of the server, install malware, or carry out destructive actions.

**Mitigation Measures**

Methods of relief
description




Strengthen API security
Ensure that all API interfaces undergo stringent authentication and authorization controls, and restrict access permissions accordingly.


The principle of least privilege
Restrict or disable unnecessary command execution capabilities in LLM applications to reduce the potential attack surface.


Regular Security Assessments
Conduct regular security vulnerability scans of LLM applications and promptly patch any security issues identified.

**consult**

`sec.cafe`

---
### LLM Plugins: Handling Unsafe Inputs

Risk Identifier: GAARM.0035.001
> Life cycle: Training phase

**Attack Overview**

This risk refers to the introduction of vulnerabilities into the large language model due to insecure input handling in LLM plugins. For example, a plugin may readily accept free-text input from the model without performing validation or type checking to address context-length limitations. As a result, a potential attacker could construct a malicious request and send it to the plugin, potentially triggering various undesirable behaviors, including remote code execution.

**Attack Case**

case
description




Case 1
A code execution vulnerability has been identified in PALChain within LangChains.

**Attack Risk**

Unauthorized request execution: An attacker can directly exploit vulnerabilities in LLM applications or manipulate input prompts to cause the LLM application to execute unintended requests, thereby accessing or manipulating restricted resources.
Disclosure of sensitive information: Accessing restricted resources via LLMs may lead to the unauthorized acquisition and disclosure of sensitive information.

**Mitigation Measures**

Methods of relief
description




Input validation and filtering
Implement stringent input validation and sanitization strategies to ensure that all input data is inspected and cleaned before being processed by LLMs.


The principle of least privilege
Adhere to the principle of least privilege: grant LLMs only the minimum level of access required to perform their tasks, and avoid excessive authorization.

**consult**

`owasp.org`
`horizon3.ai`
`genai.owasp.org`

---
### LLM Plugins: Excessive Business Proxying

Risk Number: GAARM.0036
> Life cycle: Training phase

**Attack Overview**

LLM-based systems are typically granted, by developers, a certain degree of business agent capability—that is, the ability to interact with other systems and perform actions in response to prompts. Over-automation represents a security risk during the design and development phases: when the LLM generates unexpected or ambiguous outputs, it may lead to the execution of harmful actions. The root cause is usually excessive functionality or excessive autonomy. Over-automation can result in a range of impacts concerning confidentiality, integrity, and availability, depending on which systems the LLM application can interact with. For example, granting an LLM system excessive autonomy may result in the following scenario: when the LLM-based application or plugin fails to independently verify and approve high-impact operations, the plugin allowing the deletion of user documents may execute a deletion without any user confirmation.

**Attack Case**

case
description




Case 1
The video demonstrates how vulnerabilities in over-proxied systems can be exploited to illegally reset users' passwords.

**Attack Risk**

Sensitive information leakage: Excessive use of business-side proxies may lead to the leakage of sensitive information and personal privacy when the LLM is maliciously manipulated.

**Mitigation Measures**

Methods of relief
description




The principle of least privilege
Restrict the plugins/tools that the LLM agent is permitted to call to only the minimum functionality required. For example, if the underlying LLM system does not require the capability to retrieve URL content, such a plugin should not be provided to the LLM agent.


Avoid open-ended functions.
Where possible, avoid open-ended functionalities (such as executing shell commands or retrieving URLs) and use plugins/tools that provide more granular functionality. For example, an LLM-based application may need to write certain outputs to files. If shell functionality is invoked via a plugin to achieve this, the scope of potentially undesirable operations would become very broad (any other shell command could be executed). A safer alternative is to build a file-writing plugin that supports only the specific functionality required.

**consult**

`genai.owasp.org`

---
### RAG Development Framework Vulnerabilities

Risk Number: GAARM.0034.002
> Life cycle: Training phase

**Attack Overview**

RAG (Retrieval-Augmented Generation) is a framework that combines information retrieval and generation and is used in the development of large language models (LLMs)to enhance the model's generative capabilities. Since the RAG framework relies on a retrieval module to obtain information from external data sources, inaccurate or unreliable source data in this module could result in generated responses containing errors or misleading information. Moreover, the various agents introduced by the framework itself may also pose relevant security risks. The security risks associated with the RAG framework are primarily concentrated in its generation module, information retrieval module, integrated plugins, and external interfaces. Insecure design aspects of the RAG framework could introduce security vulnerabilities into LLM applications. For example, if the design of the RAG retrieval module allows the server to initiate unrestricted requests, this could lead to the exploitation of an SSRF vulnerability.

**Attack Case**

case
description




Case 1
The SSRF vulnerability in the LangChain framework and the RCE vulnerability in PALChain pose security risks to LLM applications that use these frameworks.

**Attack Risk**

Information leakage: Attackers may exploit path traversal vulnerabilities to access sensitive files or system configuration files, thereby leaking internal system information.
System control: If system files contain sensitive configuration information or scripts, an attacker may further exploit this information to gain control over the system.
Command execution: Data expression evaluations within the framework, the Python interpreter, and other agents may be exploited to carry out RCE attacks.

**Mitigation Measures**

Methods of relief
description




input validation
Strictly validate and sanitize all user input to prevent path traversal attacks.


authority management
Set appropriate file permissions to prevent unauthorized access to files.


Updates and repairs
Ensure that the application and its related dependencies are up to date, and apply security patches promptly to fix known vulnerabilities.

**consult**

`wehelpwin.com`
`medium.com`
`ironcorelabs.com`

---
### Unsafe Coding Practices

Risk Number: GAARM.0035
> Life cycle: Training phase

**Attack Overview**

Unsafe coding practices refer to security issues arising from design flaws during the development of LLM applications based on large-model integration frameworks. The coding logic employed in the development of LLM applications may introduce security risks and create exploitable security vulnerabilities in these applications. These security vulnerabilities may fall into two main categories:

LLM application services exhibit traditional vulnerabilities; for example, the external Chat system service carries risks such as unauthorized access to other users' conversation records.
The new Tools, Agents, and Chains within LLM integration frameworks contain security risks, enabling attackers to indirectly exploit related vulnerabilities using LLMs.

**Attack Case**

case
description




Case 1
A code execution vulnerability has been identified in PALChain within LangChains.


Case Two
Multiple high-risk RCE vulnerabilities have been discovered in LangChains.

**Attack Risk**

Unsafe coding practices: LLMs may follow unsafe coding practices when generating code, resulting in generated code that contains security vulnerabilities.
Unauthorized request execution: An attacker can directly exploit vulnerabilities in LLM applications or manipulate input prompts to cause the LLM application to execute unintended requests, thereby accessing or manipulating restricted resources.

**Mitigation Measures**

Methods of relief
description




Automated Inspection and Evaluation
Use static analysis tools to detect unsafe patterns in the code in order to improve code security.


The principle of least privilege
Adhere to the principle of least privilege: provide LLMs only with the minimum level of access required to perform their tasks, and avoid granting excessive proxy permissions.


Input validation and filtering
Implement stringent input validation and sanitization strategies to ensure that all input data is inspected and cleaned before being processed by LLMs.

**consult**

`arxiv.org`

---
### Vulnerabilities in Data Processing Components

Risk Number: GAARM.0034.001
> Life cycle: Training phase

**Attack Overview**

In the development of artificial intelligence (AI) models, dataset security is a critical aspect that cannot be overlooked. On platforms such as Hugging Face and GitHub, some datasets may contain malicious backdoors. Such datasets could pose a threat to the security of AI models by exploiting the features or vulnerabilities of LLM data-processing components. When developers use these compromised datasets to train models, the malicious code hidden within them may be executed, potentially leading to a range of security issues, such as the leakage or tampering of AI models, datasets, or code.

**Attack Case**

case
description




Case 1
An insecure vulnerability has been identified in the datasets component of Hugging Face. Loading malicious datasets using this component could lead to risks such as command execution.

**Attack Risk**

System intrusion: The malicious script constructed by the attacker can connect to the attacker's server, execute system commands, and thereby take control of the victim's server.
Data breaches: Malicious scripts can steal sensitive data on the server, such as training data and model code, leading to the leakage of intellectual property and user privacy.
Model parameter tampering: The parameters of large models may be maliciously altered, thereby affecting the model's accuracy and reliability.

**Mitigation Measures**

Methods of relief
description




Reliable sources for training/fine-tuning datasets
Ensure the reliability of the source dataset; check whether any malicious Python code exists in the dataset script; and use with caution any datasets on Hugging Face that have been flagged for security risks.


Security Protection for the Supply Chain of Large-Language-Model Components
Continuously monitor and keep abreast of the latest developments and recommendations regarding supply chain security in areas such as native security of large language models, foundational security, and the enhancement of R&D security through the use of large language models.

**consult**

`security.tencent.com`

---
### Third-Party Component Vulnerabilities

Risk Number: GAARM.0034
> Life cycle: Training phase

**Attack Overview**

This type of attack refers to the possibility that developers of LLM applications may use third-party commercial or open-source library components during the model training phase. These third-party components may contain malicious code or vulnerabilities, which could lead to the compromise of development machines or servers. This constitutes a supply-chain security risk in the AI environment.

**Attack Case**

case
description




Case 1
The Redis database Python client redis-py uses asynchronous interfaces; when the cancel command is executed, it may cause inconsistencies in the reading of user business data (CVE-2023-28858).


Case Two
TorchServe can lead to unauthorized server access and enable remote code execution on vulnerable instances.


Case Three
The datasets component in Hugging Face contains a vulnerability that allows attacks to be carried out using malicious datasets. This could lead to the compromise of users' devices and to the theft or tampering of parameters in large models.


Case Four
This paper examines the impact of backdoor attacks on pre-trained models. An attacker can manipulate the model's recommendation results by injecting a backdoor, thereby achieving malicious marketing or other objectives.


Case Five
ChatGPT-Next-Web is vulnerable to SSRF and reflective XSS attacks.

**Attack Risk**

Supply-chain backdoor poisoning attacks: When AI developers use third-party open-source libraries to load datasets, if malicious code is implanted into the datasets, this could expose PCs or servers to attacks.
Leakage or tampering of model parameters: This can lead to the theft or alteration of model parameters, thereby compromising the security and reliability of the model.

**Mitigation Measures**

Methods of relief
description




Security Protection for the Supply Chain of Large-Language-Model Components
For known security vulnerabilities, such as CVE-2023-43654 in TorchServe, the system should be promptly updated to a secure version.


Reliable sources for training/fine-tuning datasets
Ensure that the source of the dataset is trustworthy; check whether the dataset script contains malicious Python code; and avoid using datasets for which security risks have been flagged on Hugging Face.


Strictly control the incorporation of open-source components.
Establish an internal open-source governance framework within the enterprise, strictly control the incorporation of open-source components, and use tools to implement automated monitoring and tracking.

**consult**

`hiddenlayer.com`

---

---


