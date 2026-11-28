# AI Application Security – Application Phase – MCP Protocol Attacks

> Source: AISS Green Alliance Large Model Security Smart Chain Community | Extracted from ai-app-app.md
Risk category: MCP (GAARM.0046.x carpet-style scam / tool poisoning / instruction overwrite / hidden instructions)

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
