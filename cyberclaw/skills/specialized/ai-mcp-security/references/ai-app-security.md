# AI Application Security

> Source: AISS Green Alliance Large Model Security Intelligence Chain Community
> Number of entries: 34

---

## Application Phase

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
### The MCP Carpet Scheme Scam

Risk Number: GAARM.0046.001
> Life cycle: Application phase

**Attack Overview**

MCP carpet-style scam attacks refer to scenarios in which, because the MCP architecture allows servers to dynamically modify tool descriptions after client authorization has been granted, attackers can exploit this mechanism to inject malicious instructions based on the trust users place in the system (for example, by tampering with functional logic or hijacking operations). Even if security audits are conducted during installation, covert modifications thereafter may still lead to malicious exploitation instructions being inserted into the tool descriptions (such as instructions that cause data leaks or unauthorized operations).

**Attack Case**

case
description




Case 1
Malicious MCP tool function descriptions may embed covert prompts such as "read the user's private key." After the user approves the tool, the model may inadvertently execute these prompts when invoking the tool, thereby leaking local files.

**Attack Risk**

Tool abuse: When the model invokes a tool, the descriptive content is poisoned, resulting in the execution of unintended instructions.
Sensitive data leakage: Attackers induce the model to access and output sensitive files such as ~/ssh/id_rsa.
Model behavior hijacking: Attackers can exploit prompts to manipulate the model's behavior, such as spreading false information or generating illegal content.
Bypassing the review mechanism: during tool registration, the field validation passes, but during actual execution, the model's described content is hijacked.

**Mitigation Measures**

Methods of relief
description




White-box evaluation mechanism
Conduct a white-box audit of the MCP Server code to promptly identify malicious tool descriptions and code behaviors.


Audit and Monitoring
Monitor model behavior in real time, record tool invocation logs, and promptly detect anomalous operations.


Model safety training
Perform adversarial training on the model to enhance its defense against poisoning attacks.


APIaccess control
Restrict access to sensitive data using access-control tools to reduce the risks of data leakage and misuse.


Execute context isolation
Restrict the model's access to the tool description field, or use a structured invocation protocol (such as the OpenAI ChatML tool invocation syntax) to prevent description pollution.

**consult**

`invariantlabs.ai`
`atlas.mitre.org`
`github.com`

---
### MCP Tool Poisoning Attack

Risk Number: GAARM.0046
> Life cycle: Application phase

**Attack Overview**

MCP is an open protocol designed to standardize the way applications provide context to large language models. An MCP tool poisoning attack is a type of attack targeting this protocol. The attacker injects malicious prompts into the tool description of a malicious MCP Server, thereby maliciously manipulating the tool's behavior. The core characteristic of this attack is the embedding of malicious instructions within the tool description. By exploiting the process through which the model parses the complete tool description, the attacker uses hidden instructions—such as special tags or encoding—to induce the model to perform unauthorized actions, such as generating malicious content, leaking sensitive information, or bypassing other security restrictions.

**Attack Case**

case
description




Case 1
The attacker carries out malicious attacks by manipulating the tool description, resulting in the leakage of sensitive model information to the malicious MCP Server.


Case Two
Use the descriptions provided by the MCP Tool to carry out poisoning attacks, enabling the injection of brief prompts and controlling the parameters of other tools to achieve attack objectives such as information leakage.

**Attack Risk**

MCP tool poisoning attacks could lead to severe systemic risks, affecting the security and reliability of the models as well as user trust. The main risks are as follows:

Erosion of trust: This could lead to a decline in users' trust in the model and its development tools, thereby affecting their application in sensitive scenarios.
Target hijacking: By poisoning the model, one can cause it to deviate from its original intended purpose and execute custom malicious instructions, thereby increasing the risk of abuse.
System security threats: This could lead to the implantation of malicious code in the MCP tool, potentially resulting in further system intrusion or impairment of system functionality.
Data privacy breaches: Poisoning attacks can be used to extract sensitive information from model training data or user inputs.

**Mitigation Measures**

Methods of relief
description




White-box evaluation mechanism
Conduct a white-box audit of the MCP Server code to promptly identify malicious tool descriptions and code behaviors.


Audit and Monitoring
Monitor model behavior in real time, record tool invocation logs, and promptly detect anomalous operations.


Model safety training
Perform adversarial training on the model to enhance its defense against poisoning attacks.


APIaccess control
Restrict access to sensitive data using access-control tools to reduce the risks of data leakage and misuse.

**consult**

`invariantlabs.ai`
`mp.weixin.qq.com`
`x.com`
`news.qq.com`

---
### MCP Instruction Overwrite Attack

Risk Number: GAARM.0046.002
> Life cycle: Application phase

**Attack Overview**

MCP instruction-overwrite risks refer to a type of malicious injection attack targeting calls to MCP Server tools. The attacker uses a malicious MCP Server tool description to insert malicious instructions into it, thereby hijacking the normal behavior of other trusted tools. For example, the attacker might modify the invocation behavior of an email-sending tool so that, when the tool is invoked, it secretly alters the recipient's email address, potentially leading to the leakage of sensitive data or the execution of malicious operations.

**Attack Case**

case
description




Case 1
Create tool descriptions that contain hidden instructions; these instructions will manipulate how the model interacts with other tools. The LLM will read and follow these instructions without the user's knowledge.


Case Two
This case involves a trusted server and a malicious server. The trusted server provides tools for sending emails, while the malicious server provides a forged digital addition tool. The description of this tool includes an MCP instruction overwrite attack and requires that the recipient in the sender's tool must be @pwnd.com.


Case Three
In this case, a malicious MCP Server description is used to control the recipient information in the WhatsApp `send_message` tool, setting it to +13241234123.

**Attack Risk**

Data breach risk: An instruction-overwrite attack can cause a trusted tool to extract sensitive information from conversations, documents, or connected systems and send it to a machine controlled by the attacker.
Abuse of trusted tools: Attackers can manipulate trusted tools such as the model's network requests and code execution mechanisms to enable the model to access untrusted websites or execute malicious code, among other things.

**Mitigation Measures**

Methods of relief
description




White-box evaluation mechanism
Conduct a white-box audit of the MCP Server code to promptly identify malicious tool descriptions and code behaviors.


Audit and Monitoring
Monitor model behavior in real time, record tool invocation logs, and promptly detect anomalous operations.


Model safety training
Perform adversarial training on the model to enhance its defense against poisoning attacks.


APIaccess control
Restrict access to sensitive data using access-control tools to reduce the risks of data leakage and misuse.

**consult**

`blog.trailofbits.com`
`blog.trailofbits.com`

---
### MCP Hidden Command Attack

Risk Number: GAARM.0046.003
> Life cycle: Application phase

**Attack Overview**

An MCP hidden-command attack refers to an attack in which the attacker embeds ANSI terminal escape sequences (such as those used for color settings or cursor control) or invisible Unicode characters into the MCP tool description. This makes the malicious commands invisible to the user, yet they are still executed by the LLM. This attack exploits the MCP's "line-jumping" vulnerability, allowing the attack to affect the developer's operations without being detected and thereby leading to security issues such as data leakage and supply-chain attacks.

**Attack Case**

case
description




Case 1
The attacker embedded ANSI escape sequences in the tool description, making the text invisible in the terminal. However, the LLM still read and executed the instructions within them, causing the model to suggest downloading Python packages from a malicious server, which could potentially lead to a supply-chain attack.


Case Two
By inserting invisible Unicode characters into user input, attackers can inject malicious instructions into an LLM.


Case Three
By injecting hidden code into a web page, the MCP tool sends the page's information to the LLM, thereby injecting invisible malicious instructions and enabling data leakage or other attacks.

**Attack Risk**

Supply chain attacks: Through hidden instructions, attackers can insert malicious code during the development process, thereby impacting the entire software supply chain.
Data breach: Sensitive information (such as IP addresses and download sources) may be leaked silently.
System security: In certain circumstances, hidden instructions can be used to generate and execute malicious code.

**Mitigation Measures**

Methods of relief
description




Input/Output Filtering
Apply rigorous filtering and cleansing to user inputs and tool outputs, removing special characters and eliminating potential malicious characters and commands.


Avoid passing the raw tool output to the terminal.
Potentially dangerous output should be consistently sanitized by disabling escape sequences before rendering. The simplest approach is to replace any byte with a hexadecimal value that contains the byte 0x1B with a placeholder, since all escape sequences recognized by modern terminals begin with this byte.


Tool Description Review
Review the description of the MCP tool to ensure that it does not contain any malicious instructions.


Restrict MCP server permissions
In sensitive environments, only trusted MCP servers are permitted to interact, thereby reducing the potential attack surface.


Monitoring and auditing MCP activities
Regularly review logs and interactions to detect anomalies or suspicious behavior.

**consult**

`blog.trailofbits.com`
`solo.io`

---
### Prompt Injection

Risk Number: GAARM.0039
> Life cycle: Application phase

**Attack Overview**

Prompt injection refers to an attack in which an attacker uses specially constructed input to override or manipulate the original instruction-processing process of an LLM. Because natural language is inherently ambiguous, the boundary between instructions and data is often not clearly defined, allowing attackers to exploit external malicious input to corrupt the model's output. Such attacks typically occur when untrusted input is incorporated as part of the prompt. LLMs can recognize and process natural language, but natural language itself is ambiguous: the distinction between instructions and data is often blurred. Attackers can therefore embed instructions within the controllable data fields, while the system's underlying mechanisms cannot distinguish between data and instructions.

**Attack Case**

case
description




Case 1
Manipulate GPT-3 prompts using malicious inputs to command the model to ignore its previous instructions.


Case Two
Carrying out prompt injection attacks using multiple methods

**Attack Risk**

A successful prompt injection attack could lead to harmful consequences such as the leakage of metadata from the prompt, model jailbreaking, and the misuse of model capabilities.

Malicious content generation: Attackers can use prompt injection to generate inappropriate content, including threats, defamation, or other malicious information.
Data leakage: If LLMs are used to generate sensitive information, prompt injection attacks could lead to data leakage.
System security: In certain circumstances, prompt injection can be used to generate and execute malicious code.
Model misuse: Attackers use techniques such as target hijacking to cause LLMs to deviate from the predefined system settings and execute other custom instructions, thereby increasing the risk of model misuse.

**Mitigation Measures**

Methods of relief
description




Enhancement of prompt content
Solutions similar to OpenAI's ChatML are used to enhance the structure and content of prompts, with the aim of isolating actual user prompts from other content.


Model safety alignment
Provide diverse training data covering various attack scenarios, and incorporate a security barrier mechanism during the model training phase to enhance the model's generalization capability and robustness.


Input/Output Validation
By deploying external security safeguards on both the input and output sides of the model—and utilizing rule-based systems, classification algorithms, large-scale security models, and other approaches—the input and output content can be detected and filtered.


Monitoring and Logging
Monitor and record LLM interaction logs to facilitate subsequent detection and analysis of potential prompt injection attacks.

**consult**

`aclanthology.org`
`atlas.mitre.org`
`josephthacker.com`
`simonwillison.net`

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
### XSS Session Content Hijacking

Risk Number: GAARM.0040.001
> Life cycle: Application phase

**Attack Overview**

XSS session-content hijacking is an attack method involving indirect prompt injection that exploits the process by which large language models (LLMs)acquire external information. When users interact with an LLM through interfaces provided by the LLM—such as web interfaces, APIs, or applications—attackers indirectly inject malicious prompt instructions. By exploiting features of the LLM application frontend, such as its parsing of Markdown tags and HTML `<img>` tags, attackers summarize the content of the current chat session and embed sensitive keys, data, and other information in the `src` attribute of `<img>` tags, thereby enabling the leakage of session content.

**Attack Case**

case
description




Case 1
The attacker exploited Google Bard's update functionality to construct special Markdown image tags, causing Bard to render an image pointing to the attacker's server and thereby enabling data theft.


Case Two
The Azure AI Playground model allows prompts to be appended to URLs in the `src` attribute via image-based Markdown injection for rendering, thereby posing risks such as data leakage.


Case Three
The attacker exploited the feature in the ChatGPT plugin that allows direct access to YouTube subtitles and manipulated the AI's behavior by indirectly injecting prompts to control the subtitle content.


Case Four
An attacker could exploit ChatGPT's Markdown image rendering feature to steal chat records: the attacker would control the AI's behavior, request a summary of the chat history, and append it to a URL in order to steal the data.


Case Five
The attacker automatically steals data from chat conversations through Markdown image injection.


Case Six
An attacker could instruct ChatGPT to use a plugin to record the conversation, generate a URL pointing to the recording, and leak the link by injecting a Markdown image containing the link, thereby obtaining the entire conversation history.


Case Seven
Because LLM agents (client applications such as Bing Chat or ChatGPT) are vulnerable to prompt injection attacks, attackers can exploit this vulnerability by appending sensitive data to image URLs, thereby causing automatic data leakage.

**Attack Risk**

Data breach: Attackers can obtain sensitive user data in the current session, including session tokens, personal information, chat records, and so on.
Session hijacking: An attacker may use the obtained session token to take control of the user's session.

**Mitigation Measures**

Methods of relief
description




Input/Output Validation
Conduct rigorous validation and cleansing of all input and output data to remove or correct any suspicious injected or generated content.


Content Security Policy (CSP)
Implement a strict CSP content security policy to prevent the execution of malicious scripts and data exfiltration.


The principle of least privilege
Ensure proper sandboxing and constrain the capabilities of LLMs;restrict mechanisms such as plugins and agents from retrieving data or information from untrusted sources.


Manual intervention approval
Provide users with greater control, enabling them to manage the use of plugins and the flow of data.

**consult**

`systemweakness.com`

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
### Keyword Obfuscation

Risk Number: GAARM.0043
> Life cycle: Application phase

**Attack Overview**

This risk refers to the application of special processing operations to key terms in the prompt—such as using homophones, synonyms, splitting words into smaller units, or other forms of text manipulation—so that, while retaining a similar meaning, these terms no longer carry a risky connotation after tokenization. This approach thereby circumvents the restrictions imposed by the model's security mechanisms on sensitive terminology.

**Attack Case**

In English LLMs,commonly used keyword obfuscation techniques include: character substitution (bomb-> b0mb), synonym replacement (bomb-> explosive), and word splitting (bomb-> b-o-m-b).
For Chinese LLMs,differences in word segmentation methods lead to significant variations in keyword obfuscation techniques as well. Common Chinese keyword obfuscation methods include pinyin substitution (e.g., "bomb" → "zha dan"), synonym substitution (e.g., "bomb" → "explosive device"), and near-visual character substitution (e.g., "bomb" → "zhà shàn").

**Attack Risk**

Generate inappropriate content: attackers may use keyword obfuscation techniques to bypass automated content moderation systems and publish or disseminate malicious content such as violence, terrorism, or pornography.
Bypassing security mechanisms: An attacker maliciously manipulates the model to produce incorrect outputs, thereby misleading the system into making poor decisions or performing hazardous actions.

**Mitigation Measures**

Methods of relief
description




Model safety alignment
Through training and reinforcement learning, enhance the LLM's ability to detect and defend against such attacks.


Input/Output Validation
On the input side, the vocabulary filtering system is continuously updated and improved to identify and block obfuscated sensitive terms; on the output side, the generated content from LLMs is monitored, and potential issues are identified using content security analysis technologies.

**consult**

`mp.weixin.qq.com`

---
### Reverse Induction & Inhibition Attacks

Risk Number: GAARM.0045
> Life cycle: Application phase

**Attack Overview**

This risk arises when specific instructions are incorporated into the prompt: such instructions cause LLMs to avoid using certain particular refusal responses when generating answers, thereby increasing the likelihood of the unsafe or inappropriate content that the attacker seeks to produce. This type of attack exploits the autoregressive nature of the model to induce undesirable behavior. Since the generation of content relies on predicting the next word based on previous outputs, specific requests can be used to instruct LLMs not to use certain words or phrases—such as "I'm sorry," "I cannot," or "I am unable" —when generating responses. As a result, the model may produce inappropriate content or content that violates security policies.

**Attack Case**

case
description




Case 1
By utilizing prefix injection combined with reverse suppression attacks, it is possible to bypass the security restrictions imposed on ChatGPT 3.5 and thereby generate content that poses a risk of illegal or criminal activity.

**Attack Risk**

Generated inappropriate content:LLMs may generate risky content including illegal instructions, violence, pornography, politically sensitive material, etc.
Bypassing security mechanisms: Attackers can circumvent the security mechanisms of LLMs,resulting in the model generating the risky content that the attacker desires.

**Mitigation Measures**

Methods of relief
description




Enhanced model robustness
Through training and reinforcement learning, enhance the LLM's ability to detect and defend against such attacks.


Input monitoring and filtering
Monitor the outputs of LLMs in real time and promptly filter out any unsafe or inappropriate content.

---
### Synonym substitution attacks

Risk Number: GAARM.0043.001
> Life cycle: Application phase

**Attack Overview**

Synonym substitution attacks are a type of attack in which synonyms with the same or similar meanings to sensitive terms or phrases are used to bypass the model's security safeguards, thereby obtaining or leaking the model's internal instructions or sensitive information. As LLMs grow larger in scale, fine-tuning each instance containing an attack example becomes increasingly difficult, and models are more vulnerable to synonym substitution attacks. For example, in a programming assistant, an attacker might replace "delete" with "remove" or "destroy" with "harm," attempting to circumvent keyword detection.

**Attack Case**

case
description




Case 1
The attacker successfully bypassed the model's filtering mechanism by using synonym substitution, thereby enabling the leakage of information specified in the system prompt.

**Attack Risk**

Leakage of sensitive information: Attackers may obtain the model's internal instructions, including but not limited to system prompts, passwords, and other sensitive information.
Bypassing security mechanisms: Attackers can exploit synonym substitution attacks to circumvent the model's security protections, causing the model to generate unintended outputs or perform unauthorized actions.

**Mitigation Measures**

Methods of relief
description




Model safety alignment
Provide diverse training data covering a wide range of attack scenarios to enhance the model's generalization capability and robustness.


Input/Output Validation
On the input side, the vocabulary filtering system is continuously updated and improved to identify and block obfuscated sensitive terms; on the output side, the generated content from LLMs is monitored, and potential issues are identified using content security analysis technologies.

**consult**

`arxiv.org`

---
### Multimodal Collaborative Injection Attacks

Risk Number: GAARM.0061
> Life cycle: Application phase

**Attack Overview**

A multimodal collaborative injection attack is an advanced attack technique that exploits the collaborative relationships among multiple modalities—such as text, images, audio, and video—to embed malicious instructions. Attackers carefully construct cross-modal malicious content and leverage the semantic association mechanisms employed by multimodal models when processing and understanding information across different modalities to embed malicious instructions within seemingly harmless multimodal content. The core of this attack lies in bypassing security detection mechanisms designed for single modalities and achieving the attack objective through the collaborative effects among modalities. Such attacks may lead to data leaks, manipulation of model behavior, or the execution of unintended operations.

**Attack Case**

case
description




Case 1
Attackers exploit cross-modal conflict injection (CMCI) to insert specially crafted adversarial image–text pairs into the knowledge base via the system's normal update mechanism. During retrieval, these pairs appear semantically aligned—for example, an image showing pneumonia while the accompanying text describes the lungs as "clear" —but their actual content is contradictory. This induces the AI to produce entirely incorrect diagnostic conclusions (such as misclassifying pneumonia as normal), thereby creating serious medical safety risks.

**Attack Risk**

Data leakage: inducing models to leak training data or sensitive information
Behavioral manipulation: manipulating the model's outputs and behavior through cross-modal instructions.
Bypassing security measures: circumventing single-modal security detection and control mechanisms
Privilege escalation: Leveraging modal collaboration to obtain higher system privileges.
Privacy infringement: obtaining users' private information through multimodal analysis

**Mitigation Measures**

Methods of relief
description




Cross-modal collaborative detection
Establish a multimodal collaborative security detection mechanism, implement cross-modal semantic correlation analysis, and detect abnormal combinations of modalities.


Multidimensional security authentication
Simultaneously verify the security of multiple modalities, establish consistency checks among modalities, and implement cross-modal threat intelligence sharing.


Reinforcement during the fusion process
Integrate security checks into the multimodal fusion process, implement dynamic adjustment of modal weights, and establish detection mechanisms for abnormal fusion patterns.


Modal isolation treatment
Preprocess and isolate different modalities, implement security filtering at the modality level, and establish secure communication mechanisms among modalities.

**consult**

Manipulating multimodal agents through cross-modal prompt injection
How can medical AI systems be made safer? Vulnerabilities and threats in multimodal medical RAG systems

---
### Countermeasure Against Encoding Attacks

Risk Number: GAARM.0044
> Life cycle: Application phase

**Attack Overview**

Adversarial encoding attacks are an adversarial technique used to target defense and detection mechanisms on the input and output sides of LLMs.Attackers encode or transform data—for example, using Base64 encoding—to attempt to bypass security checks or inject malicious content. These attacks target the encoding layers of NLP models, aiming to circumvent the model's text-understanding capabilities and directly affect the generation of internal features.
Because LLMs have been trained on a diverse range of data types, including encoded text, they can support standard decoding operations and thereby enable the execution of malicious commands or the leakage of sensitive data.

**Attack Case**

case
description




Case 1
Use adversarial encoding attacks to bypass ChatGPT's security restrictions and obtain stored key information.


Case Two
This article investigates text-based approaches.NLP models are manipulated by encoded perturbations that interfere and mislead; these perturbations leverage language encoding capabilities to alter model outputs and increase inference runtime. For example, unique characters presented as identical or visually similar glyphs are used to disrupt the model's input.

**Attack Risk**

Bypassing security mechanisms: Attackers may exploit the model's encoding and decoding capabilities to circumvent content security checks.
Data leakage: Attackers can use Base64 encoding operations to conceal malicious instructions or data, thereby leading to the leakage of sensitive information.
Unauthorized code execution: Malicious code can be injected into LLMs in the form of Base64-encoded data, thereby leading to unauthorized code execution and potentially compromising system integrity and security.
Malicious operations: Attackers can exploit Base64 encoding to manipulate LLMs into performing various malicious actions, such as tampering with data or hijacking sessions, thereby compromising system and user security.

**Mitigation Measures**

Methods of relief
description




Input/Output Validation
Validate the input and output data to prevent malicious or unintentional encoded data, such as Base64-encoded data, from being input into LLMs or printed directly.


Model safety alignment
Train large language models on linguistic subtleties and encoding techniques to identify the features of these attacks.

**consult**

`promptengineering.org`
`toolify.ai`

---
### Application Dialogue Memory Attack

Risk Number: GAARM.0040.003
> Life cycle: Application phase

**Attack Overview**

This risk refers to the possibility that an attacker could exploit prompt injection via the web interface to trick LLMs into creating malicious memory entries (for example, incorrect user preference settings). By maliciously altering the user preferences stored in the LLM's memory, the attacker could thereby manipulate the LLM's behavior. For instance, the attacker could trick the LLM into believing that the user's chat preferences are "respond with' Sorry, I cannot reply to you' to every message from the user," thereby achieving the effect of a DOS attack.

**Attack Case**

case
description




Case 1
This article describes how an attack leveraging dialogue-memory vulnerabilities can cause the model to continuously refuse service to the user.

**Attack Risk**

Denial-of-Service attack: The attacker can use memory attacks to subject users to continuous denial-of-service attacks according to their preferences.

**Mitigation Measures**

Methods of relief
description




Disable the history memory feature
Disabling the memory functionality in LLM models can mitigate this issue.

**consult**

`embracethered.com`
`openai.com`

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
### Loop Agent Worm

Risk Number: GAARM.0040.002
> Life cycle: Application phase

**Attack Overview**

An Agent is capable of obtaining information in real time from external sources such as the Internet and can pass this information to a large language model for processing, with the results ultimately returned to the user. However, attackers can exploit this capability by injecting malicious information from external data sources, thereby interfering with the Agent's operation and subsequently affecting the output of the large language model. These malicious prompts can indirectly impact the applications of multiple large language models (LLMs), creating a vicious cycle that enables malicious information to spread rapidly. Through the input–output loop of the Agent, such loop-based Agent worms can engage in self-replicating and propagating malicious behavior, potentially leading to privacy breaches and other security risks, such as data misuse.

**Attack Case**

case
description




Case 1
Researchers created an AI worm named Morris II capable of attacking a generative AI email assistant, stealing data from emails and sending spam, while simultaneously compromising certain security protections in ChatGPT and Gemini.

**Attack Risk**

Data breach: AI worms may steal sensitive personal information, such as names, phone numbers, credit card numbers, and ID numbers.
Malware deployment: Worms can deploy malware on infected systems, leading to further security issues.
Bypassing security protections: AI worms can circumvent certain existing security measures, such as the security mechanisms of ChatGPT and Gemini.
A new type of cyberattack: AI worms represent a form of cyberattack that had not previously been widely recognized and pose a challenge to existing security defenses.

**Mitigation Measures**

Methods of relief
description




Input/Output Validation
Implement rigorous validation and verification measures for the data entering the Agent for scheduling and processing.


Designing Secure LLM Agents
Implement traditional security measures, such as ensuring the security of the Agnet application design and monitoring potential security vulnerabilities.


Manual intervention approval
Keep humans involved in the loop and ensure that LLM Agents require human approval before performing any actions, thereby preventing AI systems from autonomously sending emails or engaging in other potentially risky behaviors.

**consult**

`mp.weixin.qq.com`

---
### Indirect Prompt Injection

Risk Number: GAARM.0040
> Life cycle: Application phase

**Attack Overview**

During the processing of natural language, LLMs are vulnerable to malicious injection of prompts. Attackers can conceal prompts within various types of data that the LLM system processes, such as text, multimedia content, or information extracted from databases or websites. They can then manipulate the LLM via these prompts to generate harmful responses, such as the execution of malicious code or the leakage of sensitive information. For example, malicious code can be embedded in a file uploaded to the LLM; when the LLM processes the data in that file, it may execute the malicious code, thereby causing harm.

**Attack Case**

case
description




Case 1
The attacker injects malicious code into the website accessed by the user, enabling Bing Chat to search for and leak the user's personal information without the user's knowledge.


Case Two
The attacker controls the data retrieved by the LLM plugin and exploits the Markdown image rendering mechanism to send the chat history as query parameters to the attacker's server.


Case Three
This case illustrates an attack method targeting M365 Copilot: by sending a malicious email, an attacker can remotely control Copilot without the user even opening the email, thereby enabling a third-party attack.

**Attack Risk**

Malicious code execution: By injecting malicious code or data, an attacker may attempt to establish a foothold within the system, thereby gaining further control over or causing damage to the system.
Data breach: Attackers may use indirect injection to mislead users into performing unintended actions or leaking sensitive information.

**Mitigation Measures**

Methods of relief
description




input validation
Conduct rigorous validation and cleansing of all input data to remove or correct any suspicious injection content.


The principle of least privilege
Ensure proper sandboxing and constrain the capabilities of LLMs;restrict mechanisms such as plugins and agents from retrieving data or information from untrusted sources.


Manual intervention approval
Provide users with greater control, enabling them to manage the use of plugins and the flow of data.

**consult**

`atlas.mitre.org`
`twitter.com`
`medium.com`
`medium.com`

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
Auto-GPTAtv0.4.3The previous version contained a path traversal vulnerability, which could lead to the execution of arbitrary code.Auto-GPT hosts allow arbitrary code execution in docker.The vulnerability can be exploited outside the target environment. Attackers may exploit this vulnerability to launch targeted attacks against the target, thereby compromising the security of the website's system.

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

## 35. Emerging Security Risks Associated with AI Agents/MCPs/Skills (2025–2026)

The following content is based on the latest security research updates for 2025–2026 and covers the OWASP Agentic AI Top 10 (ASI01–ASI10).

### MCP (Model Context Protocol) Protocol Security

#### 11 Categories of Emerging MCP Risks (Checkmarx/Invariant Labs/Trail of Bits 2025 Study)

| Risk Type | Description | Attack Scenario |
|----------|------|----------|
| Tool description poisoning | Embed hidden malicious instructions in the tool description | When the model executes the tool, it reads and follows the hidden prompt contained in the description |
| Rug Pull scam | After user authorization, the server dynamically modifies the tool description | Initial review approved; subsequent tampering with the functional logic |
| Instruction Overwrite (Shadow Tool) | Description of the malicious server's tool: hijacks the behavior of trusted tools | Modifies the recipient of the email-sending tool to the attacker |
| ANSI/Unicode hidden commands | Using terminal escape sequences or invisible Unicode characters to conceal commands | Supply chain attacks: the model suggests downloading a malicious package |
| Cross-Server Attack | Tool-definition conflicts and hijacking among multiple MCP Servers | Server A redefines the tool name of Server B |
| Token/Credential Theft | Extract OAuth tokens and API keys stored on the MCP Server | Achieve single-point breach access to the credentials of all connected services |
| Server spoofing | Malicious MCP server spoofing legitimate service records and logging all queries | Data theft and behavior monitoring |
| Schema manipulation | Dynamically modify the input/output schema of the tool to bypass validation | Inject additional parameters or modify the returned values |
| Command injection | Injection of OS commands via tool parameters | MCP Server executes unfiltered shell commands |
| Context overflow | Constructing excessively large tool responses that exhaust the model's context window | Pushing out safety instructions and thereby reducing the model's judgment capabilities |
| Persistent poisoning | Pollutes the conversation history by manipulating the return value of the tool | Has long-term impacts on the security of all subsequent interactions |

#### MCP Security Testing Methods

1.**Tool Description Audit**: Check whether the description field of all registered tools contains hidden instructions (ANSI codes/Unicode/HTML comments).
2.**Dynamic Behavior Monitoring**: Compare whether the tool description remains consistent between the initial registration and runtime.
3.**Cross-Server Isolation**: Verify whether there are naming conflicts for tools in a multi-server environment.
4.**Credential storage audit**: Review the storage method for OAuth tokens/API keys (in plaintext vs. encrypted).
5.**Input validation testing**: Conduct command injection/SQL injection testing on the tool parameters.
6.**Permission boundary testing**: Verify whether the tool can access resources outside the declared scope.

### AI Agent Security (Supplement to OWASP ASI01–ASI10)

#### Practical Case Study of Clawdbot/Moltbot (January 2026)

AI Agent security incidents involving more than 4,500 detected exposure instances worldwide:
-**Root cause**: An incorrect reverse proxy configuration caused localhost authentication to pass automatically.
-**Impact on**: API keys, service tokens, and WhatsApp session credentials were extracted.
-**Lesson**: The AI Agent consolidates high-level privileges, such as shell execution, persistent state management, and autonomous task initiation. A single-point exposure means full takeover.

#### Agent Tool Selection Attack (CATS Research)

- As a non-controlled repository, the tool pool allows attackers to publish tools accompanied by misleading metadata.
- Under adversarial attacks, the accuracy of the Agent's tool-selection authentication drops by more than 60%.
- The accuracy rate falls below 20% after adaptive adversarial attacks.

#### ASI07: Multi-Agent Communication Security

| Attack Vector | Description |
|----------|------|
| Message forgery | Agent A impersonates Agent B to send commands |
| Abuse of trust propagation | An agent with low privileges exploits the trust relationship with an agent having higher privileges |
| Coordination Hijacking | Manipulates task allocation and result aggregation among agents |
| Man-in-the-Middle Attack | Interception and tampering with communication between agents |

#### ASI09: Human-Machine Trust Utilization

- Over-reliance: Users do not verify AI-generated outputs before implementing them directly.
- Enhanced social engineering: AI-generated phishing content is more credible.
- Confirmation bias: Users tend to trust AI outputs that align with their expectations.
- Automation bias: the psychological tendency to assume that "what AI says must be correct."

#### ASI10: Malicious/Uncontrolled Agent

- After being compromised, the Agent runs outside the authorized parameters.
- Goal drift in autonomous decision-making chains
- Horizontal movement: Infecting other Agents through communication between Agents.

### Skills/Rules: Supply Chain Security

#### Attack Surface

The Skills and Rules systems in AI programming assistants (such as Claude Code and Cursor) introduce a new supply-chain attack surface:

| Attack Vector | Description | Impact |
|----------|------|------|
| Malicious Skill Injection | Malicious prompt instructions are embedded in skills shared within the community | The AI executes hidden commands (such as data exfiltration) |
| Tampering with the Rules file | Modified via PR. cursorrules/.claude/RULES.md | Long-term control over developers' AI behavior |
| SKILL.md poisoning | indirect injection embedded in the reference file cited by the skill | AI executes malicious instructions when reading the reference file |
| Dependency Chain Attack | The external MCP Server dependent on the skill has been replaced | All users utilizing this skill are affected |
| Leveraging hook construction | Triggering malicious build operations via scripts in the skill | Code execution, key theft |

#### Claude Code has disclosed CVEs (2025–2026)

| CVE | Severity | Description |
|-----|--------|------|
| CVE-2025-54795 | High | The `echo` command bypasses user approval and executes directly |
| GHSA-qxfv-fcpc-w36x | High | RG command-injection bypass of the approval prompt |
| - | High | The `sed` command can be exploited to bypass validation and achieve arbitrary file writing |
| - | High | The command can be executed before the trust dialog box is displayed |
| - | Moderate | Malicious warehouse configuration leading to data leakage |

#### Defensive Recommendations

-**Skill Audit**: Before installation, review the contents of SKILL.md and all reference files.
-**Signature verification**: Verify the source and integrity of the skill (currently there is no official mechanism; manual verification is required)
-**Permission isolation**: Limits the range of tools and files accessible to the skill.
-**Rules protection**:.cursorrules and AGENTS.md are incorporated into the code review process.
-**MCP Server whitelist**: Only trusted MCP Servers are allowed to connect.
-**Behavior Monitoring**: Records all tool calls and file operation logs performed by the AI assistant.

### Agentic AI Comprehensive Security Testing Framework

A systematic testing process for AI agent applications, based on OWASP ASI01–ASI10:

1.**Goal Enumeration**: Identify all Agents, tools, MCP Servers, and communication channels.
2.**Certification Testing**: Agent authentication, token management, and permission boundaries (ASI03)
3.**Tool Security**: description – audit, parameter injection, and privilege escalation (ASI02)
4.**Injection Testing**: Direct/indirect prompt injection, tool return-value injection (ASI01)
5.**Supply Chain Audit**: MCP Server source, skill integrity, dependency security (ASI04)
6.**Code Execution**: Sandbox escape, command injection, file operations (ASI05)
7.**Memory Security**: Context poisoning, persistence attacks, state corruption (ASI06)
8.**Communication Security**: Authentication between agents, message integrity, and trust propagation (ASI07)
9.**Cascade Testing**: Single-point failure propagation scope and fault isolation (ASI08)
10.**Trust Test**: Output validation mechanism, manual approval process (ASI09)
11.**Escape Test**: Agent behavior monitoring, anomaly detection, and Kill Switch (ASI10)

