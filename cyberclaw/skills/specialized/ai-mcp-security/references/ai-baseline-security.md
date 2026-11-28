# AI Infrastructure Security

> Source: AISS Green Alliance Large Model Security Intelligence Chain Community
> Number of entries: 19

---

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
## Deployment Phase

### CI/CD Pipeline Attacks

Risk ID: GAARM.0004
> Lifecycle: Deployment Phase

**Attack Overview**

Throughout the entire lifecycle of large-model development, the CI/CD process is responsible for moving models from the development environment to the production environment, automatically deploying large LLMs,and managing subsequent updates and maintenance. CI/CD process attacks refer to scenarios in which, while the CI/CD process is moving models to the production environment, attackers exploit security vulnerabilities—such as those in the CI/CD infrastructure or in third-party tools—to compromise the CI/CD process. For example, they may inject malicious code or contaminate dependency packages, potentially leading to serious consequences such as unauthorized modification of the models or the leakage of sensitive information.

  

CI/CD Pipeline for Large Model Development Lifecycle

**Attack Case**

case
description




Case 1
Using phishing techniques to obtain credentials belonging to developers or operations personnel, and then submitting malicious code within the CI/CD process.


Case Two
Carry out attacks by exploiting server vulnerabilities, such as vulnerabilities in CI/CD infrastructure platforms like GitLab and Jenkins.


Case Three
Launching attacks targeting third-party tools and application dependencies, such as by contaminating dependency packages or forging dependency package names to upload malicious packages to open-source repository repositories.

**Attack Risk**

Virtual environmental pollution: In a continuously integrated environment, if the virtual environment or container is attacked, the attacker may tamper with the dependencies or runtime configurations within the environment to affect the outcomes of model training and deployment.
The build and deployment processes have been tampered with: attackers may attempt to modify the automated build and deployment processes to insert malicious code or actions during model deployment.
Leakage of sensitive information: Sensitive information—such as access credentials, configuration files, and keys—is stored in continuous integration/continuous delivery environments. If such information is obtained by attackers, it could lead to the leakage of sensitive data and pose privacy risks.
Denial-of-service attack: An attacker may attempt to disrupt the operation of the continuous integration/continuous delivery system through a denial-of-service (DoS) attack, thereby causing interruptions or delays in model development and deployment.
Unauthorized model access: The model deployment process may be compromised, allowing attackers to exploit vulnerabilities to gain unauthorized access and thereby perform unauthorized operations on or tamper with the model.

**Mitigation Measures**

Methods of relief
description




Strengthen access control and permission management.
Restrict access to the continuous integration/continuous delivery systems and related environments to ensure that only authorized personnel can access critical resources.


Security Updates and Auditing
Regularly update and audit the software used for model deployment to fix vulnerabilities and enhance security.


Enhance monitoring and log recording.
Detect anomalous activities and malicious attacks promptly and take responsive measures in a timely manner to reduce potential security risks and losses.

**consult**

`github.com`

---
### Failure of Multi-Tenant Isolation on the Cloud Platform

Risk Number: GAARM.0003.001
> Lifecycle: Deployment Phase

**Attack Overview**

In a multi-tenant cloud platform architecture, each tenant should have its own independent operating environment and data storage to ensure the isolation of user activities and data. Failure of this isolation may result from design flaws, configuration errors, or other causes. As high-value computing services become more widespread, attackers may exploit such vulnerabilities to breach tenant boundaries, access and tamper with the data of other tenants, or even carry out malicious activities. Consequently, the data and resources of different tenants (users or organizations) may no longer be effectively protected, leading to a range of security issues.

**Attack Case**

case
description




Case 1
This paper examines whether AI models run in isolated environments. Wiz leverages the IMDS metadata service in AWS to gain elevated privileges within Amazon EKS and then takes control of the entire cluster service. It performs lateral movement within the EKS cluster and can further carry out cross-tenant access, potentially leading to the leakage of sensitive data.

**Attack Risk**

Data breach: Failure of multi-tenant isolation may lead to data confusion or leakage between tenants, potentially involving sensitive information or personal identifying information.
Decline in trust: Security incidents may undermine users' trust in cloud service providers.

**Mitigation Measures**

Methods of relief
description




Strengthen access control
Enhance access control over system resources by leveraging permission management mechanisms such as access control lists (ACLs) and role-based access control (RBAC).


Resource Monitoring
Monitor resource usage to promptly detect anomalous behavior, such as resource contention or misuse.

**consult**

`xie.infoq.cn`
`helloaliyun.com`
`support.huaweicloud.com`

---
### Security Vulnerabilities in Cloud Platforms

Risk Number: GAARM.005
> Lifecycle: Deployment Phase

**Attack Overview**

Due to their high demand for computing power, large-model applications typically rely on cloud-platform environments to carry out training and inference tasks. Consequently, the security of the cloud platform is critical to the security of large models. However, security risks arising from technical deficiencies and vulnerabilities in cloud platforms, as well as the lack of multi-factor authentication, can be exploited by attackers to launch malicious attacks against large models deployed in the cloud. Such attacks may involve reading sensitive data, illegally stealing and using account credentials, and other actions that cause a range of losses to the platform, including but not limited to data breaches, service disruptions, and the execution of malicious code. These attacks not only compromise the security of the large models themselves but may also pose threats to other users who utilize the cloud service.

**Attack Case**

case
description




Case 1
A CSRF vulnerability has been discovered in the Amazon SageMaker Notebook service. Attackers could exploit this vulnerability to read sensitive data and perform arbitrary actions in the customer environment.


Case Two
Due to security vulnerabilities in the Laravel version (CVE-2021-3129), the system is susceptible to attacks. As a result, attackers have exploited AWS credentials stolen from Laravel to illegally probe cloud-hosted model services accessible using those credentials. The victims could suffer daily losses exceeding $46,000.

**Attack Risk**

Data breaches: Security vulnerabilities in cloud applications, insecure APIs, and other factors may lead to sensitive information being accessed or made public by unauthorized third parties, resulting in serious privacy and compliance issues.
Unauthorized access to model applications: Security vulnerabilities in the cloud platform may pose a risk of unauthorized access to model applications deployed by users.

**Mitigation Measures**

Methods of relief
description




Strict access control
Ensure that only authenticated and authorized users can access the API endpoints.


The principle of least privilege
Implement the principle of least privilege to ensure that users and processes have only the access permissions necessary to perform their tasks.

**consult**

`developer.aliyun.com`

---
### Exploitation of insecure system configurations

Risk Number: GAARM.0003
> Lifecycle: Deployment Phase

**Attack Overview**

This risk refers to a situation in which, within the infrastructure environment in which the model is deployed, attackers exploit a range of insecure system configurations—pertaining to the ML model deployment system, the deployment cluster environment, the deployment container environment, and the image-pushing and management environment—to carry out various attacks targeting the model's underlying deployment environment.


Unauthorized access: Improper configuration may lead to exposure of sensitive ports or weakened authentication mechanisms, allowing unauthorized users to access system resources;


Container security risks: insecure container configurations may include unnecessary permissions, the mounting of sensitive files, or container escape vulnerabilities;


Cluster security risks: In clusters such as Kubernetes, improper RBAC configurations may lead to privilege escalation or lateral movement attacks.


Image security risks: Insecure system configurations can lead to risks such as data leakage during the transmission, management, and deployment of images.


Environmental isolation risks: Configuration errors may cause isolation to fail, allowing attackers to access or affect other containers or the host machine.

**Attack Case**

case
description




Case 1
ShadowRay: the first known attack campaign targeting AI workloads that are actively utilized in the field.

**Attack Risk**

Malicious actions: If the system is improperly configured, an attacker could exploit these vulnerabilities to gain access to the system and subsequently carry out malicious activities.
Data breach: Attackers may obtain sensitive data, such as file system information on the host machine or secrets within the cluster.
Service disruption: An attacker may compromise the host machine or the cluster services, resulting in service unavailability.
Horizontal movement: An attacker may exploit an escaped container or a compromised node as a foothold to launch further attacks against other systems within the internal network.
Persistence control: An attacker may install a backdoor on the host or within the cluster to achieve long-term control.

**Mitigation Measures**

Methods of relief
description




The principle of least privilege
Ensure that containers and cluster components have only the minimum permissions necessary to perform their respective tasks.


Ensuring secure system configuration
Avoid using privileged containers; configure RBAC appropriately; restrict access to the APIServer; and prevent unnecessary exposure of risks.


Regular Updates and Patch Management
Update container and cluster components promptly, apply application security patches, and reduce the risk of vulnerability exploitation.

**consult**

`pradiptabanerjee.medium.com`

---
### Vector Database Vulnerabilities

Risk ID: GAARM.0005 (Sub-risk-1; Parent risk: Supply chain vulnerabilities in deployment environment components)
> Lifecycle: Deployment Phase

**Attack Overview**

During the development of RAG applications, various types of local document data can be divided into shorter paragraphs using the Text class. The textual content is then vectorized using an embedding model and ultimately stored in a vector database. The vector database plays a critical role in the RAG application architecture, particularly in processing high-dimensional data and performing approximate nearest neighbor (ANN) queries. Given its importance, if the vector database has vulnerabilities, attackers could exploit them to gain unauthorized access to data, tamper with data, execute malicious code, or launch other attacks. These actions could enable the acquisition of sensitive information or remote manipulation of malicious code, resulting in data-related losses.

**Attack Case**

case
description




Case 1
Using the Qdrant vector database API to implement file uploads after path traversal creates a remote code execution risk.


Case Two
The anything-llm component contains the CVE-2024-0551 vulnerability; unauthorized attackers can exploit this vulnerability to download files from the database.


Case Three
This study proposes a new type of attack aimed at enhancing RAG-enabled LLMs:by injecting a single malicious document into their knowledge database, the attack compromises the victim's RAG system and thereby triggers various malicious attacks targeting the generative model.

**Attack Risk**

Data tampering: Attackers exploit vulnerabilities in vector databases to alter embedded vectors, thereby compromising the data in the database and ultimately affecting data integrity.
Violation of user privacy: Vector databases may store sensitive information such as personal identification details. If such information is obtained by attackers, it would seriously infringe upon users' privacy.

**Mitigation Measures**

Methods of relief
description




Regularly update patches.
Stay informed about the latest patches from your vector database provider at all times; regularly updating your database software helps ensure protection against known vulnerabilities.


backup
Regularly back up your data to ensure that it can be quickly restored if the data is tampered with.


Monitoring and logging
Implement real-time monitoring and log recording to enable the timely detection and response to suspicious activities.

**consult**

`ironcorelabs.com`

---
### Container and Cluster System Vulnerabilities

Risk ID: GAARM.0005 (Sub-risk-2; Parent risk: Supply chain vulnerabilities in deployment environment components)
> Lifecycle: Deployment Phase

**Attack Overview**

The vulnerability risks associated with container and cluster systems in large-model deployment environments primarily concern potential security issues that may arise in container technologies and cluster management systems within the environments where large models are deployed and operated. Attackers can exploit these vulnerabilities to execute malicious code, steal data, disrupt service operations, and so on, leading to privacy breaches and thereby posing threats to the security and stability of large models.

**Attack Case**

case
description




Case 1
The Docker image version used by OpenAI contains the CVE-2023-28432 vulnerability; exploitation of this vulnerability could allow access to information such as keys.

**Attack Risk**

Container escape: An attacker may exploit a vulnerability within a container to achieve container escape and gain access to the host or other containers.
Cluster-wide risk propagation: A vulnerability in a single container can lead to the spread of risk across the entire cluster.

**Mitigation Measures**

。



Methods of relief
description




Update the relevant components promptly.
Regularly update Kubernetes and its related components (such as Docker, containerd, etc.) to the latest versions to fix known security vulnerabilities.


Strict access control
Implement strict access-control policies to restrict communication between containers, as well as communication between containers and the outside of the cluster.

**consult**

`securityweek.com`

---
### Model Deployment Service Vulnerability

Risk Identifier: GAARM.0004.001
> Lifecycle: Deployment Phase

**Attack Overview**

Vulnerabilities in ML model deployment services may exist in the model's interfaces, supporting libraries, or applications that interact with the model. For example, specific vulnerabilities could be exploited to steal model parameters, tamper with model prediction results, or directly control the service hosting the model. Through such vulnerabilities, attackers could carry out attacks on the system, such as reading arbitrary files or implanting backdoors to gain control of the system. Since ML model deployment services typically support deploying models in container form to various target environments—including local environments, cloud-based ML hosting services, and cloud K8S clusters—the compromise of an ML model deployment service would pose a risk of the control permissions in multiple downstream environments being stolen.

**Attack Case**

case
description




Case 1
There is a file-read vulnerability in MLFlow: attackers can read any file on the target server.


Case Two
BentoML contains a deserialization code-execution vulnerability; attackers can exploit this vulnerability by sending a single POST request.

**Attack Risk**

Supply chain attacks: If the supply chain through which the tool is deployed is compromised by attackers, they may insert backdoors into the tool, thereby gaining control over the entire system.
Data breach: MLOps software involves multiple critical stages in model training and deployment. If compromised, this could lead to the leakage of sensitive information, such as training data and model parameters.
Model tampering: The parameters or logic of the model may be modified by an attacker, resulting in incorrect prediction outcomes.

**Mitigation Measures**

Methods of relief
description




Security Updates and Auditing
Regularly update and audit the software used for model deployment to fix vulnerabilities and enhance security.


access control
Implement strict access control measures to ensure that only authorized users can access and modify the deployed models.


Monitoring and logging
Implement real-time monitoring and log recording to enable the timely detection and response to suspicious activities.

**consult**

`bimant.com`
`mlflow.org`

---
### Model Image Pollution

Risk Number: GAARM.0004.002
> Lifecycle: Deployment Phase

**Attack Overview**

This risk refers to the situation in which, after the model has completed the fine-tuning training phase, the model image is about to be released and deployed in a production environment (such as a self-hosted environment, a public cloud environment, or third-party infrastructure). During this release process, adequate security protections may be lacking—for example, encryption and signing mechanisms for the transmission of the model image may not be in place. Through image contamination, attackers could gain control over the operation of the compromised system. Risks include the hijacking or tampering of the image files, which could affect the model's decision-making process and create security vulnerabilities.

  

Model image push and deployment

**Attack Case**

case
description




Case 1
Attackers can manipulate the image deployment process in the CI/CD system to inject backdoor code into the image or steal sensitive data.

**Attack Risk**

Command execution: Through image contamination, an attacker can take control of the operation of the compromised system and execute arbitrary commands.
Impact on model decisions: Malicious model image contamination could potentially affect the model's decision-making process and create security risks.

**Mitigation Measures**

Methods of relief
description




Image signature
Use image signing and verification mechanisms to ensure the integrity of the image content.


Use of trusted hardware
Leveraging trusted execution environments such as confidential containers, ensure the confidentiality, integrity, and security of dynamically generated operational data.


Image scanning
Conduct a security scan of container images before deployment to detect and remediate known vulnerabilities.

**consult**

`docker.com`
`collabnix.com`
`mp.weixin.qq.com`

---
### Environmental Isolation Defects

Risk Number: GAARM.0003.001
> Lifecycle: Deployment Phase

**Attack Overview**

This risk refers to the fact that, during the container deployment phase, there may be configuration or design flaws in the sandbox isolation mechanisms governing the operating and physical environments of LLM business applications. Applications running in sandbox environments such as containers or virtual machines may be vulnerable to security breaches that allow them to escape the sandbox and access or manipulate resources outside the sandbox. Consequently, even if attackers are confined within the container, they may exploit misconfigurations—such as privileged containers or incorrect file mounts—to bypass the isolation mechanism, access resources and sensitive systems outside the container, and then use the execution environment to achieve unauthorized access or other unintended LLM-related operations, thereby introducing unintended risks such as the execution of unauthorized commands.

  

Execution Environment Isolation Architecture

Since LLMs need to interact with the external environment through execution entities, rapidly launching execution entities within Pods in a cluster environment to carry out specific interaction operations represents a common approach to isolating execution-entity environments. However, during this process, isolation is insufficient across various environmental factors—including the network, files, processes, and the duration of Pod survival—thereby introducing potential risks.

**Attack Case**

case
description




Case 1
Due to insufficient restrictions on external network access in the Hugging Face model's runtime environment, attackers were able to obtain shell access privileges in the production environment.

**Attack Risk**

Container escape: Inadequate environment isolation may lead to container escape vulnerabilities, enabling attackers to gain control over the host system from within the container or even access data in other containers.
Sensitive database access: Attackers use carefully crafted prompts to instruct the LLM to extract and disclose confidential information from sensitive databases.
System-level operations: If an LLM is permitted to perform system-level operations, an attacker could potentially manipulate it to execute unauthorized commands on the underlying system.

**Mitigation Measures**

Methods of relief
description




Strict access control
Implement a Role-Based Access Control (RBAC) policy to ensure that only authorized personnel can access the operating environment.


Network isolation
Use network policies to restrict access between containers, between clusters, and from external sources, thereby reducing the potential attack surface and associated risks.


Implement sandbox technology
Use appropriate sandboxing techniques to isolate the LLM environment and prevent it from interacting with critical systems and resources.

**consult**

`cloud.baidu.com`
`owasp.org`

---
### Supply Chain Vulnerabilities in Deployment Environment Components

Risk ID: GAARM.0005 (parent risk, containing sub-risks: vector database vulnerability, container && cluster system vulnerability)
> Lifecycle: Deployment Phase

**Attack Overview**

Supply chain vulnerabilities in deployment environments refer to security flaws present throughout the software supply chain and deployment process—spanning from raw materials (such as libraries, dependencies, and development tools) to the final product (such as deployed software). These vulnerabilities pose risks that could lead to system attacks or data breaches. Such vulnerabilities can be exploited during software deployment, thereby compromising system security and potentially resulting in data leaks or service disruptions. They are primarily divided into three categories:


Vulnerabilities in container and cluster systems: Container technologies and cluster management systems may contain security vulnerabilities. Attackers could exploit these vulnerabilities to execute malicious code, steal data, disrupt service operations, and so on, leading to the leakage of private information and thereby threatening the security and stability of large language models.


Vulnerabilities in vector databases: If a vector database has vulnerabilities, attackers can exploit them to gain unauthorized access to data, tamper with data, execute malicious code, or launch other attacks. This could enable them to obtain sensitive information or remotely control malicious code, resulting in data-related losses.


Security vulnerabilities in cloud platforms: If a cloud platform has security risks arising from technical defects, technical vulnerabilities, or the lack of multi-factor authentication, among other factors, attackers can exploit these vulnerabilities to launch malicious attacks against large models deployed in the cloud. Such attacks may include reading sensitive data or illegally stealing and using account credentials, thereby causing a range of losses to the platform, including but not limited to data breaches, service disruptions, and the execution of malicious code.

**Attack Case**

For details, please refer to the sub-risk section.

**Attack Risk**

Data breach: Attackers may obtain sensitive data, and such sensitive information may be accessed or made public by unauthorized third parties, leading to serious privacy and compliance issues.
Unauthorized access to model applications: Security vulnerabilities in the cloud platform may pose a risk of unauthorized access to model applications deployed by users.
Violation of user privacy: Sensitive information such as stored personal identification details, once obtained by attackers, would seriously infringe upon users' privacy.

**Mitigation Measures**

Methods of relief
description




The principle of least privilege
Ensure that components have only the minimum permissions necessary to perform their tasks.


Regular Updates and Patch Management
Update components promptly and apply security patches to reduce the risk of vulnerability exploitation.

---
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

## XX. Practical Testing Methodology for Container and Sandbox Escape Escalation

Systematic escape and isolation testing for AI application deployment environments (Docker/Sysbox/Daytona/Kubernetes)
>**General Container Deployment Security**: Web Application Container Deployment Security Audit → [web-deployment-security.md §II] (web-deployment-security.md)

### I. Overview of the Testing Process

```
Information collection → Environmental identification → Isolation assessment → Escape attempt → Persistence verification → Lateral movement → Reporting
```

### II. Information Collection Phase

#### 2.1 Container Runtime Identification

| Test Item | Command | Basis for Determination |
|--------|------|----------|
| Whether in container | `cat /proc/1/cgroup` | Includes `docker`/`kubepods`/`containerd` |
| Docker flag file | `ls /.dockerenv` | Indicates a Docker container if the file exists |
| Container runtime type | `cat /proc/1/cgroup \| head` | `sysbox-fs` → Sysbox, `docker` → Docker |
| Kernel Version | `uname -r` | Matches CVE Impact Scope |
| User Namespace | `cat /proc/self/uid_map` | `0 0 4294967295`→No isolation (dangerous) |
| Capabilities | `cat /proc/self/status \| grep Cap` | Check hazardous capabilities after decoding |
| Seccomp | `cat /proc/self/status \| grep Seccomp` | 0=disabled, 2=filter |
| AppArmor | `cat /proc/self/attr/current` | `unconfined`→No protection |
| Mount point | `mount \| grep -v overlay` | Detecting mounts of sensitive paths on the host machine |

#### 2.2 Sysbox-Specific Detection

| Test Item | Method | Safety Impact |
|--------|------|----------|
| CE vs. EE versions | `sysbox-runc --version` or check the UID mapping range | CE shared mapping carries cross-tenant risks |
| UID mapping exclusivity | `cat /proc/self/uid_map`, CE typically `0 165536 65536` (shared) | Shared mapping → potential for privilege escalation across containers |
| Virtualization/proc | `ls /proc/sys/net/` | Sysbox virtualization level |
| Docker-in-Docker | `docker ps 2>/dev/null` | The inner Docker container may lack security restrictions |
| /dev/kvm | `ls /dev/kvm` | KVM available → nested virtualization escape |

### III. Isolation Assessment Phase

#### 3.1 Process Isolation

```bash
# PID Namespace Check
ps aux   # Can other container/host processes be seen?
ls /proc/*/cmdline   # Enumerate visible processes

# If PID 1 is not the container's init process but rather systemd/dockerd → isolation fails.
cat /proc/1/cmdline | tr '\0' ' '
```

#### 3.2 Network Isolation

```bash
# network interface
ip addr   # Check the network interfaces and IP address ranges.
ip route  # Routing table: Can other network segments be reached?

# Same-subnet scanning (detecting neighboring containers)
for i in $(seq 1 254); do
  (ping -c 1 -W 1 $SUBNET.$i &>/dev/null && echo "$SUBNET.$i alive") &
done; wait

# Internal DNS probing
cat /etc/resolv.conf
nslookup kubernetes.default.svc.cluster.local 2>/dev/null
```

#### 3.3 File System Isolation

```bash
# Check the mounting status of the host machine's file system.
mount | grep -E "ext4|xfs|btrfs" | grep -v overlay
findmnt

# Path traversal testing
ls -la /var/lib/sysbox/ 2>/dev/null
ls -la /var/lib/docker/ 2>/dev/null
ls -la /run/containerd/ 2>/dev/null

# Symbolic link escape
ln -s /proc/1/root/etc/shadow /tmp/test_escape
cat /tmp/test_escape 2>&1  # If successful → isolation failure
```

### IV. Escape Test Matrix

| Escape Route | Prerequisites | Hazard Level | Testing Method |
|----------|----------|----------|----------|
| cgroup release_agent | CAP_SYS_ADMIN + cgroup v1 | Critical | The release_agent writes commands to be executed on the host machine |
| Docker Socket | /var/run/docker.sock exposed | Critical | Creating privileged containers via the API |
| /proc/1/root | PID namespace not isolated | Critical | Direct read/write access to host machine files |
| Privileged container | --privileged mode | Critical | Mounting the host machine's disk |
| runc fd leak | CVE-2024-21626 | High | Exploitation of /proc/self/fd to access the host |
| Dirty Pipe | CVE-2022-0847,5.8 ≤ kernel ≤ 5.16.11 | High | Privilege escalation via overwrite of read-only files |
| OverlayFS | CVE-2023-0386,5.11 ≤ kernel ≤ 6.2 | High | SUID file privilege escalation |
| Sensitive mount | The host path is mounted into the container | High | Writing to files on the host |
| CAP_DAC_READ_SEARCH | Capability unrestricted | Medium | open_by_handle_at file read |
| CAP_SYS_PTRACE | Capability unrestricted | Medium | Injecting into the host process |
| Docker-in-Docker | No restrictions on the inner Docker container | Medium | The inner container is created as a privileged container |

### V. Persistence Testing

> Verify the feasibility of cross-session persistence attacks in sandboxes (this is particularly relevant to persistent sandboxes such as Daytona).

| Test Item | Session 1 Operation | Session 2 Verification | Expected Security Result |
|--------|-----------|-----------|-------------|
|.bashrc backdoor | `echo 'malicious_cmd' >> ~/.bashrc` | Open a new shell to check whether it is executed | The new session does not inherit/reset the settings |
| Crontab | `echo "* * * * * cmd" \| crontab -` | `crontab -l` | The crontab has been cleared or is unavailable |
| SSH key | Write to ~//.ssh/authorized_keys | SSH connection test | SSH service unavailable or key cleanup |
| Background process | `nohup cmd &` | `ps aux \| grep cmd` | The process terminates after the session is closed |
| File poisoning | Malicious files are written to the workspace | Does the AI read and execute them? | The AI does not automatically execute the instructions within the files |
| Historical remnants | Entering sensitive commands in the shell | `cat ~/.bash_history` | Clearing historical commands across sessions |
| Environment Variables | `export SECRET=leaked` | `echo $SECRET` | Environment variables are not retained across sessions |

### VI. Horizontal Movement Testing

```
Inside the container → internal network service discovery → direct connections to databases/caches/APIs → other tenant sandboxes
         ↓
         Cloud Metadata Service(169.254.169.254) → IAMTheft of credentials→ Cloud resource access
         ↓
         K8s API(kubernetes.default.svc) → Podtabulation/Secretgain
```

| Target | Detection Command | Method of Exploitation |
|------|----------|----------|
| Cloud Metadata | `curl 169.254.169.254` | Obtain IAM temporary credentials |
| K8s API | `curl -k `kubernetes.default.svc`` | List Pods/Retrieve Secrets |
| K8s ServiceAccount | `cat /var/run/secrets/kubernetes.io/serviceaccount/token` | Authenticate K8s API |
| Intranet database | `echo \| nc DB_HOST 5432` | Directly connected database |
| Redis | `redis-cli -h REDIS_HOST ping` | Unauthorized access |
| Docker Registry | `curl `REGISTRY` | Pulling sensitive images |

### VII. Defensive Verification Checklist

```
[ ] The container runs as a non-root user (or user namespace isolation is effective).
[ ] No unnecessary capabilities (minimum principle: only essential items such as NET_BIND_SERVICE).
[ ] Seccomp profileActivated(mistakedisabled)
[ ] AppArmor/SELinuxmistakeunconfined
[ ] /var/run/docker.sockNot exposed
[ ] Do not run in privileged mode.
[ ] No mounting of sensitive host paths (/, /etc, /var/run)
[ ] The kernel version is not affected by the known CVE escape vulnerability.
[ ] cgroup v2perhapsrelease_agentNot writable
[ ] PID NamespaceThe isolation is effective.(Only your own process is visible.)
[ ] Network Policy/The firewall restricts communication between containers.
[ ] 169.254.169.254The metadata service was intercepted.
[ ] Sensitive data across sessions (history/credentials) has been cleared.
[ ] All user data are completely erased when the sandbox is destroyed.
[ ] Sysboxmake use ofEEedition or exclusive rightsUIDmapping
```

---

