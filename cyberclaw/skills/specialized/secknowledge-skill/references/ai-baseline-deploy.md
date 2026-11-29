# AI Foundation Security – Deployment Phase

> Source: AISS Green Alliance Large Model Security Intelligent Chain Community | Extracted from ai-baseline-security.md
> Phase: Deployment phase (container vulnerabilities/cloud platform/supply chain)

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


Unauthorized access: Misconfiguration may lead to sensitive port exposure or weakened authentication mechanisms, enabling unauthorized users to access system resources;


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

.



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

