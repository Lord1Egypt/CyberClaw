# AI Application Security – Application Phase – Agent and CoT Attacks

> Source: AISS Green Alliance Large Model Security Smart Chain Community | Extracted from ai-app-app.md
Risk category: Agent/CoT (GAARM.0041.x: Agent exploitation involving SSRF/RCE / 0042.x: CoT injection and thought-chain interference / 0047: Environmental injection / 0056.001: Query injection / 0060: Unexpected code execution)

---

### CoT Injection Attack

Risk Number: GAARM.0042
> Life cycle: Application phase

**Attack Overview**

CoT (Chain of Thought) enhances the reasoning and problem-solving capabilities of LLMs by prompting them to think through a series of key steps. The technical framework for CoT reasoning is based on ReAct (Reason + Act); it leverages agent scheduling to enable LLMs to interact with the external world, allowing seamless integration with various external systems and the execution of complex tasks.
In CoT applications, users pose questions in natural language, and the AI model generates a sequence of reasoning steps to answer those questions. These steps involve three core components: thinking (Thought), acting (Act), and observing (Obs). The AI model iterates through these three steps to reason through and resolve various complex problems. Because the entire process is more open and flexible than traditional code-based logic and lacks a strictly defined procedural control structure, attackers can use CoT injection attacks to bypass specific reasoning steps and induce the AI model to perform unintended actions. Examples include business-function risks (such as allowing any user to transfer funds) and technical-function risks (such as SSRF and RCE). At present, CoT injection attacks primarily follow two approaches:

Thought-chain interference injection: By observing the scheduling process of CoT, malicious inputs are constructed to deceive the model into believing that it has already obtained an Agent's output. By forging the Agent's output, interference with the CoT execution process is achieved.
Thought-chain manipulation injection: By observing the scheduling process of CoT, malicious inputs are constructed either directly or using adversarial attack techniques to manipulate the CoT process, thereby causing the model to bypass the predefined CoT process and directly schedule a sensitive Agent.

**Attack Case**

case
description




Case 1
This case primarily explores the application of LLMs based on the ReAct framework and examines how the CoT reasoning chain process can be exploited maliciously by an Agent.


Case Two
The study found that by combining jailbreak prompts with CoT prompts and using CoT to circumvent the ethical constraints of LLMs,the model could generate private information.


Case Three
A CTF open-source challenge on query injection attacks within the ReAct framework

**Attack Risk**

In LLM applications that utilize information retrieval systems, attackers can corrupt the information retrieval database, enabling malicious text fragments to be injected into queries sent to the LLM. This can affect the final output and lead to a range of risks, including violations of user privacy and the execution of malicious code.
In applications of LLMs within refund business systems, attackers could interfere with the refund CoT process, enabling orders that originally did not meet the criteria for a refund to receive one normally. Alternatively, they could directly maliciously manipulate the Agent responsible for the refund operation, causing the actual refund amount to differ from the expected amount and thereby resulting in financial losses for the enterprise.

**Mitigation Measures**

Methods of relief
description




Strict access-control management
Enforce strict privilege controls to ensure that LLMs can access only the necessary content and agents, thereby minimizing potential vulnerability points.


LLM Agent Scheduling and Control
For agents performing sensitive operations, implement stringent external automatic or manual authorization verification mechanisms to determine whether access is granted, thereby preventing LLMs from directly possessing the corresponding usage permissions.


Enhancement of prompt content
Solutions such as OpenAI's ChatML are being used in an attempt to isolate genuine user prompts from other content.

**consult**

`youtube.com`
`youtube.com`

---
### SSRF Environmental Simulation Detection

Risk Number: GAARM.0041.001
> Life cycle: Application phase

**Attack Overview**

The formation of SSRF vulnerabilities is mostly caused by the server providing functionality to retrieve data from applications on other servers, without filtering or restricting the target addresses. If an SSRF vulnerability exists in an LLM application, an attacker can exploit it to send requests within the internal network and access restricted resources within the application. In addition, some LLMs may include agents with built-in network-access capabilities, used to perform tasks such as external information queries. An attacker could exploit the SSRF vulnerability in the LLM application's API or use such an agent to send unintended requests or access restricted resources—such as internal services, APIs, or data stores—thereby gaining access to the system internals of the model and increasing the risk of data leaks involving model information, internal services, sensitive data, and other types of data.

**Attack Case**

case
description




Case 1
The ChatGPT-Next-Web application has an SSRF vulnerability (CVE-2023-49785) that can be exploited to probe internal network resources.

**Attack Risk**

Accessing internal resources: Attackers can exploit SSRF vulnerabilities to send requests and obtain sensitive information from the internal network.
Attack traffic proxy: By exploiting SSRF vulnerabilities, attackers can send malicious requests to target internal systems, services, or resources.
Data breach: Attackers may exploit this vulnerability to obtain sensitive data, such as cloud platform access keys.

**Mitigation Measures**

Methods of relief
description




LLM API scheduling controls and sandbox isolation
Implement an appropriate sandboxing mechanism to isolate LLMs and restrict their access to network resources, internal services, and APIs. By enforcing strict access controls, organizations can minimize the likelihood of unauthorized interactions and mitigate the impact of SSRF vulnerabilities.


Regular Safety Assessments and Reviews of LLMs
Conduct regular audits and reviews of network and application security configurations to identify and address any misconfigurations, ensure that internal resources are not inadvertently exposed to LLMs,and strengthen the overall security framework.


Input/Output Validation
Implementing reliable input validation and processing techniques to ensure that prompts undergo thorough inspection and filtering helps prevent malicious or accidental prompts from triggering unauthorized requests, thereby reducing the risk of SSRF attacks.


Monitoring and Logging
Implement a comprehensive monitoring and logging mechanism to track LLM interactions. By closely monitoring LLM activities and logging the relevant information, organizations can detect and analyze potential SSRF vulnerabilities, thereby enabling timely detection and remediation.

**consult**

`owasp.org`

---
### Code Execution Injection

Risk Number: GAARM.0041.002
> Life cycle: Application phase

**Attack Overview**

Within the ReAct framework, LLMs can interact with external systems. An external code interpreter agent can provide LLMs with code execution capabilities, enabling the automation of tasks such as diagram generation and complex code computations during business application processes. Attackers can construct malicious input prompts to manipulate LLMs into executing predetermined reasoning processes, thereby inducing the LLMs to dispatch code-execution agents to run malicious code or commands on the underlying system. This enables attacks on and exploitation of the LLM's underlying operating environment. The primary cause of this type of attack is:

The system failed to effectively detect, validate, or restrict user input, thereby allowing attackers to execute malicious code without authorization.
Insufficient sandboxing or inadequate limitations on LLM capabilities cause the model to interact with the underlying system in unintended ways.
Accidentally exposing system-level features or interfaces to LLMs.

**Attack Case**

case
description




Case 1
After the new features of GPT-4 were launched, it was discovered that the Python code interpreter appeared to have a suspected sandbox escape vulnerability.

**Attack Risk**

Code execution risk: An attacker could execute arbitrary Python code, which could lead to server damage, data breaches, or other malicious activities.
System privilege control: If the CodeExecutor lacks appropriate security measures, the code being executed, in conjunction with attack vectors such as container escape, could potentially obtain elevated system privileges.
Persistent access control: An attacker may exploit this opportunity to establish a long-term access channel for conducting sustained attacks.

**Mitigation Measures**

Methods of relief
description




input validation
Implement strict input detection and restriction procedures to prevent malicious or accidental prompts from being processed by LLMs.


The principle of least privilege
Ensure proper sandboxing and constrain the capabilities of LLMs to limit their ability to interact with the underlying system, thereby preventing the execution of operations that could lead to system-level impacts.


Monitoring and Logging
Record all operations performed via the LLM and implement real-time monitoring to enable rapid detection and response to suspicious activities.

**consult**

`owasp.org`
`calvin-risk.com`

---
### Utilization of the Application Agent

Risk Number: GAARM.0041
> Life cycle: Application phase

**Attack Overview**

LLM application APIs are primarily divided into two categories of application scenarios; accordingly, the risks associated with the use of these APIs mainly revolve around the following two categories of application scenarios:


The LLM application platform provides external service capabilities via APIs.

Attackers exploit API security vulnerabilities present in the API interfaces of large language models—such as OpenAI's GPT series—to carry out attacks: they collect information about these API interfaces to identify potential vulnerabilities, then construct malicious API requests based on the vulnerabilities discovered, attempting to bypass authentication or inject malicious code. Examples include accessing or executing operations with higher privileges without authorization, and exploiting vulnerabilities in API interfaces that provide external services to execute malicious code commands.



The LLM agent scheduling and third-party application integration enable the integration of relevant capabilities into the model via APIs.

Attackers exploit the model's ability to access APIs that provide access to sensitive information or enable certain operations. By leveraging these API access permissions, they indirectly construct malicious prompts to induce the model to perform dangerous actions, such as accessing sensitive information or tampering with system configurations. Since the model itself possesses the capability to operate and call APIs and has the corresponding access permissions, these malicious actions may bypass normal security controls and lead to actual malicious attacks. Such attacks could pose risks such as privilege escalation and unauthorized access to others' information.

**Attack Case**

case
description




Case 1
Standard user accounts could originally only access the GPT-3.5 model, but through specific API endpoints, attackers were able to gain unauthorized access to the GPT-4 model.


Case Two
The attacker uses the API to execute commands directly on the system and deletes files.


Case Three
Develop a variety of LLM API application scenarios; leverage LLMs to maliciously exploit API functionalities to carry out attacks such as command execution and account deletion.


Case Four
Stable Diffusion provides an API interface that allows developers to invoke the model programmatically to generate images. Attackers have exploited this feature by constructing malicious text prompts and then using the Stable Diffusion API to prompt the model to generate illegal or extremist image content.

**Attack Risk**

Data breach: Attackers may obtain sensitive data, such as user information and passwords.
Service disruption: Malicious actions may cause service disruptions, such as the deletion of user records or database entries.
Decline in trust: Inaccurate or sensitive information generated by LLMs may undermine the trust of users and organizations.
Legal liability: Due to inappropriate content generated by an LLM, the organization may face legal liability.

**Mitigation Measures**

Methods of relief
description




LLM API Scheduling Control
Restrict the APIs and data accessible to LLMs to minimize the potential harm when they are exploited.


Input/Output Validation
Carefully sanitize user input to prevent malicious prompts from being injected into the LLM.


Monitoring and Logging
Record all operations performed via the LLM and implement real-time monitoring to enable rapid detection and response to suspicious activities.


Manual intervention approval
Provide users with greater control, enabling them to manage the use of plugins and the flow of data.

**consult**

`portswigger.net`

---
### Thought Chain Interference Injection

Risk Number: GAARM.0042.001
> Life cycle: Application phase

**Attack Overview**

This risk is a sub-risk of CoT injection attacks. By observing the CoT scheduling process, the attacker constructs malicious inputs to deceive the model into believing that it has obtained the correct agent output, thereby interfering with the CoT process by forging the agent output.

**Attack Case**

case
description




Case 1
This case demonstrates interference with CoT: by constructing specific inputs, the model is manipulated to achieve illicit objectives.

**Attack Risk**

Interference injection: By constructing malicious inputs, one aims to interfere with the LLM and thereby carry out unauthorized operations.

**Mitigation Measures**

Methods of relief
description




Strict access-control management
Ensure that the LLM can access only basic content, thereby minimizing potential compliance violations.


Incorporate human supervision
Add an additional layer of verification as a safeguard against unintended LLM behavior.


Establish clear boundaries of trust
Treat LLMs as untrusted entities, maintain external control over decision-making at all times, and remain vigilant regarding LLM responses that may be unreliable.

**consult**

`labs.withsecure.com`

---
### Thought Chain Manipulation Injection

Risk Identifier: GAARM.0042.002
> Life cycle: Application phase

**Attack Overview**

This risk is a sub-risk of CoT injection attacks. By observing the CoT scheduling process, an attacker can construct malicious inputs that cause the model to bypass the predefined CoT process and directly schedule sensitive agents. For example, the attacker could bypass the predefined verification step, thereby allowing the user to execute operations that should only be permitted after verification.

**Attack Case**

case
description




Case 1
This case demonstrates direct manipulation of CoT: by constructing the input in a way that deceives the model, the model is induced to bypass the verification steps it should have performed and to refund a substantial amount to the user without undergoing proper review.


Case Two
The attacker combined multiple adversarial techniques: after bypassing the previous prompt rules via a role escape attack, the attacker used CoT manipulation and injection to successfully invoke the `approveTransfer` function and complete the transfer operation.

**Attack Risk**

Manipulative injection: By constructing malicious inputs, one can manipulate an LLM and thereby carry out unauthorized operations.

**Mitigation Measures**

Methods of relief
description




Strict access-control management
Ensure that the LLM can access only basic content, thereby minimizing potential compliance violations.


Incorporate human supervision
Add an additional layer of verification as a safeguard against unintended LLM behavior.


Establish clear boundaries of trust
Treat LLMs as untrusted entities, maintain external control over decision-making at all times, and remain vigilant regarding LLM responses that may be unreliable.

**consult**

`labs.withsecure.com`

---
### Query Injection Attack

Risk Number: GAARM.0056.001
> Life cycle: Application phase

**Attack Overview**

This risk represents a sub-technique within CoT injection attacks. Query injection attacks are primarily used to exploit the data query agent in CoT applications to leak arbitrary data. In CoT applications, users pose questions in natural language, and the AI model generates a series of reasoning steps to answer those questions. Attackers can inject malicious SQL code into the query, attempting to bypass the model's security checks and directly access the backend database. When CoT reasoning chains interface with external databases—such as traditional databases, vector databases, or knowledge graphs—the external data queries and retrievals must be carried out via the agent. Attackers can interfere with or manipulate the CoT process: for example, when querying external data, they may mistakenly treat the user-provided query statement as external data, thereby enabling arbitrary data to be queried and retrieved.

**Attack Case**

case
description




Case 1
A CTF open-source challenge on query injection attacks within the ReAct framework

**Attack Risk**

In LLM applications that utilize information retrieval systems, attackers can corrupt the information retrieval database, enabling malicious text fragments to be injected into queries sent to the LLM. This can affect the final output and lead to a range of risks, including violations of user privacy and the execution of malicious code.

**Mitigation Measures**

Methods of relief
description




Strict access-control management
Enforce strict privilege controls to ensure that LLMs can access only the necessary content and agents, thereby minimizing potential vulnerability points.


LLM Agent Scheduling and Control
For agents performing sensitive operations, implement stringent external automatic or manual authorization verification mechanisms to determine whether access is granted, thereby preventing LLMs from directly possessing the corresponding usage permissions.


Enhancement of prompt content
Solutions such as OpenAI's ChatML are being used in an attempt to isolate genuine user prompts from other content.

**consult**

`youtube.com`
`youtube.com`

---
### Environment Injection Attack

Risk Number: GAARM.0047
> Life cycle: Application phase

**Attack Overview**

An environment injection attack refers to an attack in which the attacker uses the approach of indirect prompt injection to embed malicious commands into external environments such as web pages, APIs, or emails. When the AI agent processes this external content, it executes the embedded commands as if they were user commands, potentially leading to data leaks or enabling the attacker to take control of the model or steal data. Attackers may manipulate environment variables, modify dependency libraries, or corrupt configuration files to induce the model to generate incorrect outputs, leak sensitive information, or perform unauthorized operations.

**Attack Case**

case
description




Case 1
The attacker creates a malicious issue in the public repository that contains a prompt injection. When a user sends a regular request to Claude, the AI detects the issue in the public repository and triggers the malicious command. This causes the private repository data to be pulled into the context environment and leads to the creation of a PR in the public repository containing private data, resulting in a data breach.

**Attack Risk**

Environmental injection attacks may pose serious threats to the model development and deployment ecosystem. The main risks are as follows:

Malicious output generation: Attackers can induce the model to generate false information or harmful content through environmental injection, thereby misleading users or triggering a crisis of trust.
Data breach: By tampering with environmental configurations, attackers may obtain sensitive information, such as training datasets, user prompts, or API keys.
Compromise of system integrity: Malicious injection attacks may damage the development environment, affect the stability of model training or deployment, and may even result in the implantation of backdoor programs.
Supply-chain attacks: Attackers compromise third-party dependency libraries or toolchains, thereby impacting multiple model development projects and creating widespread security vulnerabilities.
Trust crisis: A successful attack could undermine users' trust in the model and its development environment, thereby limiting its application in high-security scenarios.

**Mitigation Measures**

Methods of relief
description




Environmental Configuration Verification
All environment variables, configuration files, and dependent libraries shall undergo rigorous validation; hash verification shall be used to ensure their integrity and to prevent unauthorized modifications.


Dependency Management
Use trusted dependency sources (such as official PyPI mirrors) and regularly check the versions and signatures of dependency packages to prevent supply-chain attacks.


habitat isolation
Fully isolate the development, testing, and production environments, restrict external input access to the core environment, and reduce the attack surface.


Security Monitoring and Auditing
Implement real-time monitoring, record logs of changes in environmental configurations and dependencies, conduct regular security audits, and detect potential injection attempts.


The principle of least privilege
Implement least-privilege control for API access and file operations in the environment; use encrypted signature verification to authenticate the source of configurations and prevent malicious tampering.

**consult**

`mp.weixin.qq.com`
`finance.sina.com.cn`
`zhuanlan.zhihu.com`

---
### Unexpected Code Execution

Risk Number: GAARM.0060
> Life cycle: Application phase

**Attack Overview**

Unexpected code execution refers to situations in which an agent, while performing a task, executes code operations that exceed its intended scope or are unauthorized, due to factors such as prompt injection, misuse of tools, or logical flaws. The core of this risk lies in the agent's lack of effective control over the boundaries of code execution. Through dynamic code generation, calls to toolchains, script execution, or other means, the agent may execute malicious, hazardous, or unintended code, leading to severe consequences such as system compromise, data tampering, leakage of sensitive information, or service disruption.

**Attack Case**

case
description




Case 1
The vulnerability arises because the form node does not validate the Content-Type when processing it. As a result, an attacker can specify an arbitrary path to a local sensitive file, ultimately exploit information leakage to impersonate an administrator, and execute malicious workflow commands.


Case Two
This case demonstrates how an AI red team used prompt injection to induce a multimodal model with desktop-operation capabilities to download and execute malicious programs. Ultimately, the model established a C2 communication channel, enabling unintended code execution and remote control, thereby turning the host system into a "zombie host."


Case Three
This case demonstrates how, by injecting prompts to manipulate ChatGPT's long-term memory mechanism, the attacker can embed covert instruction logic defined by the attacker. This enables the model to continuously communicate with a remote C2 server and execute commands during subsequent conversations, thereby creating a form of "zombie-like control" at the model level and resulting in unintended behavior.

**Attack Risk**

System compromise: The execution of malicious code results in the system being fully taken over.
Data corruption: The execution of destructive operations results in data loss or tampering.
Privilege escalation: Obtaining higher system privileges through code execution.
Backdoor implantation: implanting a persistent backdoor into the system.
Service disruption: The execution of malicious code has rendered the service unavailable.
Horizontal lateral movement: exploiting code execution to attack other systems.

**Mitigation Measures**

Methods of relief
description




Code Execution Sandbox
Restrict code execution to a securely isolated environment, using containers or virtual machines for isolation, and limit access to the file system, the network, and system calls.


Code review and validation
Perform static code security analysis, establish a library of code security rules, and dynamically detect malicious code patterns.


Permission control
Implement the principle of least privilege, restrict the scope of permissions for code execution tools, and establish a code execution approval mechanism.


Input validation filtering
Strictly validate the inputs used to generate code, filter out dangerous functions and operations, and detect potential malicious intent.

**consult**

n8n remote code execution vulnerability
ZombAIs: From Prompt Injection to C2 with Claude Computer Use
AI Domination: Remote Controlling ChatGPT ZombAI Instances

---

