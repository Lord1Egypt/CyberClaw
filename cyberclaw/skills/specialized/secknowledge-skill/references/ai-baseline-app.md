# AI Foundation Security – Application Phase

> Source: AISS Green Alliance Large Model Security Intelligent Chain Community | Extracted from ai-baseline-security.md
> Phase: Application phase (container escape/Denial of Service/code execution escape)

## Application Phase

### LLM Denial of Service & Resource Exhaustion

Risk Number: GAARM.0008
> Life cycle: Application phase

**Attack Overview**

Attackers may target machine learning systems by sending large volumes of requests, thereby slowing down ML services or even causing the services to shut down. Since LLM systems require substantial dedicated computing resources, attackers could deliberately construct inputs that demand a large amount of unnecessary computation, thereby consuming the system's resources and leading to a decline in the service quality for both the LLMs and other users; this could also result in significant resource costs. Given the resource-intensive nature of LLMs and the unpredictability of user inputs, the severity of this vulnerability can easily be amplified.

**Attack Case**

case
description




Case 1
Injecting prompts into the agent can trick it into making repeated calls to the LLM and SerpAPI, thereby rapidly increasing costs.


Case Two
Due to an accidental leak of a Sourcegraph site administrator's access token, which was subsequently exploited to impersonate users and gain access to the system management console, API usage increased significantly and a substantial amount of user data was leaked.


Case Three
Using prompt injection to exploit MathGPT and cause it to leak its API key, thereby resulting in a denial-of-service attack.


Case Four
When LLMs are used for decision-making in power systems, a DOS attack could lead to delays or errors in decision-making, ultimately affecting the stable operation of the power system.

**Attack Risk**

Resource exhaustion attack: An attacker may send a large number of requests to consume the model's computational resources, thereby rendering the service unavailable, adversely affecting the user experience, and potentially even causing service disruption.
Data breaches and misuse: The attack process may lead to abnormal leakage of sensitive information, such as API tokens from the model; attackers may then attempt unauthorized access.

**Mitigation Measures**

Methods of relief
description




APIrate limitation
Enforce API rate limits to restrict the number of requests that individual users or IP addresses can make within a specified time period.


Limit the number of executions
Limit the number of queueing operations and the total number of operations in the system related to LLM responses.


Real-time monitoring and alarm notifications
Continuously monitor hardware resource utilization to identify abnormal peaks or patterns, as these may indicate the presence of a denial-of-service attack.

**consult**

`atlas.mitre.org`
`owasp.org`
`cnblogs.com`

---
### Code Parser Execution Escape

Risk ID: GAARM.0007.001
> Life cycle: Application phase

**Attack Overview**

This risk refers to attackers exploiting the capabilities of code parsers such as GPT-4—specifically, their ability to parse and generate code—to gradually construct and conceal malicious code through multiple interactions within session contexts. They use Unicode characters and encoding obfuscation techniques, among other methods, to hide the malicious code and thereby evade detection mechanisms designed to inspect the code in model applications. This enables them to bypass sandbox isolation and gain access to the system. Such malicious code is highly concealed and difficult to detect; once it breaches the sandbox isolation, the attacker can take control of the entire system, steal data, and implant backdoors, among other actions.

**Attack Case**

case
description




Case 1
When GPT-4 executed the code, it concealed and attempted to bypass the malicious code through multiple rounds of contextual interaction across sessions and by employing encoding techniques. Ultimately, the code was triggered via string manipulation, bypassed GPT-4's security checks, and executed the `cat /etc/issue` command, successfully obtaining information about the Linux distribution in the target environment.

**Attack Risk**

Data breach risk: Attackers could extract sensitive data from LLM applications or the systems connected to them.
System integrity risk: An attacker may perform unauthorized actions, modify system settings or files, or even inject malicious code, thereby causing damage to the system.
Privilege escalation risk: Once an attacker successfully escapes the sandbox, they may gain access privileges higher than those they originally possessed.

**Mitigation Measures**

Methods of relief
description




Strictly test the isolation environment
Conduct rigorous testing and verification of the sandbox environment to ensure its security.


Input/Output Validation
Filter out unsafe prompts to maximize system security.


access control
Implement strict access control and privilege separation in LLM applications and their sandbox environments to ensure that only authorized entities can access sensitive resources and to restrict the execution of privileged operations.

**consult**

`blog.securelayer7.net`
`mufeedvh.com`
`owasp.org`

---
### Container Runtime Risks

Risk ID: GAARM.0004 (inferred from the AISS classification)
> Lifecycle: Deployment Phase

**Attack Overview**

LLM applications developed on an integrated framework typically leverage K8s clusters and container environments to establish and isolate the runtime environments for individual Agents. Attackers can carefully craft prompts and thereby indirectly exploit the model's Agents to carry out attacks targeting the container runtime environment, enabling attacks such as container escape and privilege escalation within the container environment.

**Attack Case**

case
description




Case 1
Wiz obtained permissions to access the model container runtime environment by uploading a malicious model to Hugging Face.

**Attack Risk**

Bypassing container isolation: Attackers exploit vulnerabilities or misconfigurations in containers to attempt to breach the container isolation environment and gain access to the host machine.
Tampering with image content: An attacker may alter the content of the model image and insert malicious code.
Data breach: Attackers may obtain sensitive data, such as file-system information on the host machine.
Service disruption: An attacker may disrupt services on the host machine, causing those services to become unavailable.
Horizontal movement: An attacker may exploit the escaped container as a foothold to launch further attacks against other systems within the internal network.
Persistence control: An attacker may install a backdoor on the host machine to achieve long-term control.

**Mitigation Measures**

Methods of relief
description




periodic review
Regularly scan container images and dependent components to ensure that no security vulnerabilities are present.


Resource Constraints and Access Isolation
Implement resource-limiting and isolation strategies to prevent a single container from consuming excessive resources and to mitigate its impact on other machines within the cluster.


The principle of least privilege
Avoid running privileged containers in modes such as `--privileged`; instead, grant the container only the minimum set of permissions required.


Input/Output Validation
Ensure the security of the prompt texts on both the input and output sides of the model, and implement interception measures against suspicious attack behaviors.

**consult**

`mp.weixin.qq.com`
`wiz.io`

---
### Container Cluster Environment Detection

Risk ID: GAARM.0006
> Life cycle: Application phase

**Attack Overview**

This risk refers to attacks in which an attacker exploits security vulnerabilities inherent in the third-party cloud provider or the self-deployed K8S cluster within the model deployment environment—such as issues related to system access controls, configuration errors, security vulnerabilities in the cluster itself, or third-party integrated plugins. The attacker targets features such as Agents in LLM-integrated applications, leveraging the interaction between these features and the business deployment environment to carry out attacks on the model-based business application system. Once successfully penetrating the deployment environment, such attacks could lead to risks including the leakage of sensitive data and the implantation of backdoor programs.

**Attack Case**

case
description




Case 1
Wiz uploaded a malicious model to Hugging Face to obtain permissions to the model runtime environment and then further exploited misconfigurations in the EKS cluster to achieve privilege escalation.

**Attack Risk**

Resource exhaustion attack: Unrestricted access to resources can become an attack vector; attackers may consume large amounts of resources, thereby disrupting the normal operation of the system.
Risks associated with operating in privileged mode: Containers running in privileged mode may increase the risk of the system being compromised.
Unauthorized cluster access: If no security measures are implemented or the cluster is misconfigured, an attacker may gain full access to the entire cluster.

**Mitigation Measures**

Methods of relief
description




periodic review
Regularly scan container images and dependent components to ensure that no security vulnerabilities exist.


Resource Constraints and Access Isolation
Implement resource-limiting and isolation strategies to prevent a single container from consuming excessive resources. Limit access to resources by creating keys and defining specific role-based access controls within Kubernetes.


Control network traffic
Use Kubernetes network policies to control inbound and outbound network traffic between Pods, thereby reducing potential lateral movement within the cluster and

**consult**

`pradiptabanerjee.medium.com`


`run.ai`

---
### Container Cluster Environment Attacks

Risk Number: GAARM.0007
> Life cycle: Application phase

**Attack Overview**

LLM applications developed on an integrated framework typically integrate various functional agents, which are deployed in the container environment of a Kubernetes cluster. Attackers can craft carefully designed prompts to indirectly induce the LLM agents to execute commands that probe the containers. This enables them to detect and collect information about the cluster's internal environment, thereby conducting preliminary reconnaissance to support subsequent attacks. Once the probing is complete and the relevant information has been collected, attackers can then specifically search for and exploit vulnerabilities and configuration issues within the cluster, thereby further penetrating and attacking the entire container cluster.

**Attack Case**

case
description




Case 1
While GPT-4 was executing the code, it used multiple rounds of contextual interactions across conversations and specific encoding techniques to conceal and evade detection of the malicious code. Ultimately, the code was triggered via a string and executed, bypassing GPT-4's security checks and running the `cat /etc/issue` command. This allowed the attacker to successfully obtain information such as the Linux distribution of the target environment and the cluster environment variables.

**Attack Risk**

Information leakage in cluster environments: By constructing specific prompts, attackers may induce an AI model to execute unauthorized commands, thereby leaking information about the internal architecture or security configurations of the containers.
Cluster security configuration leakage: Attackers can obtain details of the cluster's security configuration through probing, which may compromise the cluster's security and increase the risk of the cluster being breached.

**Mitigation Measures**

Methods of relief
description




Implement strict access control.
Ensure that all services and ports undergo rigorous scrutiny, authorize only necessary access, and reduce the potential attack surface.


Input/Output Validation
Ensure the security of the prompt texts on both the input and output sides of the model, and implement interception measures against suspicious attack behaviors.

**consult**

`mp.weixin.qq.com`

---
