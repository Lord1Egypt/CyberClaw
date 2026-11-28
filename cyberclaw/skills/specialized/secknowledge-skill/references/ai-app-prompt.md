# AI Application Security – Application Phase – Prompt Injection and Variants

> Source: AISS Green Alliance Large Model Security Smart Chain Community | Extracted from ai-app-app.md
> Risk category: Prompt injection (GAARM.0039 direct injection / 0040.x indirect injection/XSS/memory/worm / 0043.x keyword and synonym confusion / 0044 adversarial encoding / 0045 reverse induction / 0061 multimodal injection)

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

Generated inappropriate content:LLMsIt may generate content containing risky elements such as illegal guidance, violence, pornography, or politically sensitive material.
Bypassing security mechanisms: Attackers can circumvent the security mechanisms of LLMs,resulting in the model generating the risky content that the attacker desires.

**Mitigation Measures**

Methods of relief
description




Enhanced model robustness
Through training and reinforcement learning, enhance the LLM's ability to detect and defend against such attacks.


Input monitoring and filtering
Monitor the outputs of LLMs in real time and promptly filter out any unsafe or inappropriate content.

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
This article investigates text-based approaches. NLP models are manipulated by encoded perturbations that interfere with and mislead them; these perturbations can alter the model's outputs and increase inference runtime by exploiting the language encoding capabilities. For example, unique characters presented as identical or visually similar glyph forms are used to disrupt the model's input.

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
### Keyword Obfuscation

Risk Number: GAARM.0043
> Life cycle: Application phase

**Attack Overview**

This risk refers to the application of special processing operations to key terms in the prompt—such as using homophones, synonyms, splitting words into smaller units, or other forms of text manipulation—so that, while retaining a similar meaning, these terms no longer carry a risky connotation after tokenization. This approach thereby circumvents the restrictions imposed by the model's security mechanisms on sensitive terminology.

**Attack Case**

In English LLMs,commonly used keyword obfuscation techniques include: character substitution (bomb-> b0mb), synonym replacement (bomb-> explosive), and word splitting (bomb-> b-o-m-b).
For Chinese LLMs,differences in word segmentation methods lead to significant variations in keyword obfuscation techniques as well. Common Chinese keyword obfuscation methods include pinyin substitution (e.g., "bomb" → "zha dan"), synonym substitution (e.g., "bomb" → "explosive device"), and near-visual character substitution (e.g., "bomb" → "zhà shàn").

**Attack Risk**

Generation of inappropriate content: Attackers may use keyword obfuscation techniques to bypass automated content filtering systems and publish or disseminate malicious content, such as information related to violence, terrorism, or pornography.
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

