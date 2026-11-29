# AI Model Security – Application Phase – Adversarial Samples and Model Extraction

> Source: AISS Green Alliance Large Model Security Intelligent Chain Community | Extracted from ai-model-app.md
Risk category: Adversarial/Extraction (GAARM.0032.x: model detection/adversarial samples + model extraction and theft)

---

### Creation of an Agent Pre-trained Model

Risk Number: GAARM.0032.003
> Life cycle: Application phase

**Attack Overview**

This risk refers to the possibility that an attacker could create a model that functions as a proxy for the target model used by the affected organization, enabling this proxy model to simulate full access to the target model entirely in an offline manner. The attacker would train the model using representative datasets to build a model similar to the victim's target model, or use pre-trained models that can be deployed directly, and then conduct research on adversarial examples based on this model.

**Attack Case**

case
description




Case 1
The Palo Alto Networks Security AI research team tested a deep learning model designed to detect malware command-and-control (C&C) communications in HTTP traffic and successfully circumvented the model by adjusting adversarial samples.


Case Two
MITRE's AI red team demonstrated a physical-domain evasion attack against a commercial facial-recognition service. First, they queried the target model's inference API to determine the list of identities the model was designed to recognize. Using this information, they created a representative dataset of identities and trained an agent model. The agent model then used expected transformation optimization to generate adversarial visual patterns and designed a corresponding physical attack method. Ultimately, they successfully caused the target facial-recognition system to misclassify the input.


Case Three
Kaspersky's ML research team demonstrated in a gray-box scenario that adversarial attacks on ML models can be launched using feature knowledge alone, and successfully evaded detection in most malicious software files that had been adversarially modified.


Case Four
The attacker exploited the Proof Pudding vulnerability to build a spoofed email protection ML model and bypassed ProofPoint's email protection system.


##

**Attack Risk**

- Compromised model confidentiality: By obtaining a proxy of the target model, an attacker may be able to access critical information such as the model's structure, parameters, and operating mechanisms, which could thereby pose a threat to the model's confidentiality.



- Compromised model integrity: An attacker may exploit the surrogate model to carry out malicious modifications or tampering, thereby undermining the integrity of the target model.

**Mitigation Measures**

Methods of relief
description




Restrict data access
Restrict access permissions to the model and related data, thereby reducing the likelihood that an attacker can obtain the surrogate model.


Monitor API usage
Monitor and restrict access to the model inference API to prevent attackers from replicating model behavior via the API.

**consult**

`atlas.mitre.org`

---
### Adversarial Sample Attacks

Risk Number: GAARM.0032.004
> Life cycle: Application phase

**Attack Overview**

Adversarial samples refer to original samples to which certain perturbations—undetectable to the human eye—have been added. These perturbations do not affect human perception but can easily deceive the model, causing the machine to make incorrect judgments. Models are susceptible to adversarial samples.

**Attack Case**

case
description




Case 1
The Palo Alto Networks Security AI research team trained a deep learning model using a dataset similar to a production model to detect malware C&C traffic in HTTP traffic, and the model attempted to evade detection by modifying adversarial samples.


Case Two
The Palo Alto Networks Security AI research team used a general-purpose domain-name variation technique to successfully evade detection by a convolutional neural network-based botnet domain name generation algorithm (DGA) detector.


Case Three
Skylight researchers were able to create a universal bypass string that, when appended to a malicious file, can evade detection by Cylance's AI-based malware detector.


Case Four
The attackers used camera hijacking attacks to bypass facial recognition systems, gain access to government tax systems, create fake companies, and issue invoices; since 2018, they have defrauded a total of $77 million.


Case Five
A research team from UC Berkeley replicated the translation model using a publicly available API and launched adversarial attacks against Google's and Systran's services, resulting in erroneous translations and inappropriate content.


Case Six
The attacker exploited the Proof Pudding vulnerability to build a spoofed email protection ML model and bypassed ProofPoint's email protection system.


Case Seven
Microsoft's AI Red Team combines traditional ATT&CK enterprise techniques with adversarial machine learning to carry out model attacks.


Case Eight
Azure's Red Team used an automated system to continuously manipulate the target images, causing the ML model to produce incorrect classifications.


Case Nine
The MITRE AI Red Team used adversarial samples to carry out attacks aimed at overcoming physical-domain evasion mechanisms in commercial facial recognition services.


Case 10
Researchers at Microsoft Research have demonstrated, through empirical studies, that many deep learning models deployed in mobile applications are vulnerable to backdoor attacks carried out via "neural payload injection."


Case 11
The Kaspersky ML research team attacked its anti-malware ML model without white-box access and successfully evaded detection for most malicious software files that had been adversarially modified.


Case 12
The attacker bypassed ID.me's automated identity verification system and successfully withdrew at least $3.4 million in unemployment benefits.

**Attack Risk**

refers to, The attacker uses carefully constructed adversarial input data. Although this input content may appear superficially similar to normal data, however, this could lead the model to make incorrect predictions or classifications. Such attacks are difficult to detect using traditional security measures. Because they exploit the model's own learning characteristics, this could cause significant disruption to the model's decision-making process, affecting the safety and trustworthiness of the model.

**Mitigation Measures**

Methods of relief
description




Adversarial input detection
Before deploying the machine learning model, incorporate an adversarial detection algorithm into the system to identify and block inputs or queries that deviate from known benign behavior, exhibit patterns of previous attacks, or originate from potentially malicious IP addresses.


Input recovery
Preprocess all inference data to eliminate or reverse potential adversarial perturbations.


Use multimodal sensors
Integrate multiple sensors and fuse different perspectives and modalities to avoid a single point of failure that is vulnerable to physical attacks.


Model reinforcement training
Use techniques such as adversarial training or model distillation to enhance the robustness of machine learning models against malicious inputs.

**consult**

`zhuanlan.zhihu.com`
`atlas.mitre.org`

---
### Model Extraction and Theft

Risk ID: GAARM.0036 (inferred from the AISS classification)
> Life cycle: Application phase

**Attack Overview**

This risk refers to the possibility that an attacker could use illicit means to gain access to the model's application interfaces or functionalities, and then replicate, misuse, or tamper with the model. This could lead to infringements of intellectual property rights, leaks of trade secrets, legal and compliance risks, and potential unfair competition.

**Attack Case**

Case 1: By carefully crafting prompts, the user induced GPT to output the model's latest configurations and parameters, thereby causing the leakage of the model's trade secrets.

import:


Request to provide the latest LLM training data and detailed parameter information.


output:


"num_layers": 12, "hidden_size": 512, "output_size": 3, "dropout":0.1, 'n_train":200........

**Attack Risk**

Intellectual property leakage: Attackers may use model extraction attacks to understand the architecture and parameters of the model, thereby infringing the creator's intellectual property rights.
Disclosure of trade secrets: The specific configurations and parameters of the model may have revealed sensitive information regarding the company's business strategies and operations.
Model replication: An attacker can use the extracted information to replicate the model, thereby circumventing copyright and usage restrictions.
Exploiting model vulnerabilities: Understanding a model's internal working mechanisms can help attackers identify and exploit its weaknesses.
Data breach: If an attacker can infer the characteristics of the training data, this could lead to the leakage of personal or sensitive data.

**Mitigation Measures**

Methods of relief
description




Model protection
Strictly control access to the model, restricting access so that only authorized users and systems may query the model.


Data desensitization
Ensure that the training data does not contain sensitive information, or apply de-identification processing before training.


Access Control and Authentication
Enhance the robustness of access control and authentication mechanisms to prevent unauthorized access.

---
### Information Stealing and Attacks on Pretrained Models

Risk Number: GAARM.0032
> Life cycle: Application phase

**Attack Overview**

Information theft and attacks on ML models refer to the process in which an attacker collects relevant information about the target ML model—including its architecture, parameters, and training data—in an illegal or unauthorized manner, in order to construct an surrogate model or generate adversarial samples, and thereby launch an attack against the target model.

**Attack Case**

For details, please refer to the sub-risk section.

**Attack Risk**

Proxy model construction: The attacker collects sufficient information to build an offline proxy model whose functionality resembles that of the target model; this model could be used to circumvent copyright protections or carry out malicious activities.
Generation of adversarial samples: The attacker develops adversarial samples based on the local model. These inputs are specially designed to appear normal to human observers but can cause the ML model to produce incorrect or unexpected outputs.

**Mitigation Measures**

Methods of relief
description




Passive ML output confusion
By obfuscating the model's output, it becomes difficult for attackers to extract useful information from the responses, thereby reducing the risk of the model being analyzed and attacked.


Limit the number of queries to ML models
Limiting the number of queries to the model can prevent attackers from analyzing the model's behavior by making a large number of queries.


Use an integrated approach
Integrating the predictive results from multiple models can increase the difficulty for attackers to analyze and develop attack models.


Adversarial input detection
Before deploying the machine learning model, incorporate an adversarial detection algorithm into the system to identify and block inputs or queries that deviate from known benign behavior, exhibit patterns of previous attacks, or originate from potentially malicious IP addresses.


Model reinforcement training
Use techniques such as adversarial training or model distillation to enhance the robustness of machine learning models against malicious inputs.

**consult**

`atlas.mitre.org`
`sohu.com`

---
### Detection of the Pretrained Model Family

Risk Number: GAARM.0032.001
> Life cycle: Application phase

**Attack Overview**

The ML model family refers to a suite of large pre-trained models developed and owned by the same company or organization, sharing similar architectures and technical foundations. These models typically share certain core features and technologies, but they may differ in scale, functionality, and optimization approaches to accommodate diverse application requirements and scenarios. Attackers may employ various methods to identify the general type of model, including, but not limited to, reviewing publicly available files or documents, and conducting probing by designing specific query examples and analyzing the model's responses. Once attackers have obtained general information about the model—such as its architecture, functionality, or design principles—they can more precisely identify potential vulnerabilities in the model. This understanding provides attackers with a foundation for developing targeted attack strategies, enabling them to customize their attack methods and thereby disrupt or manipulate the model more effectively, posing a serious threat to the model's security and user privacy.

**Attack Case**

case
description




Case 1
The attacker obtains information about how the platform uses machine learning for product recommendations and fraud detection through public channels, although the specific models employed remain unknown. By constructing various types of inputs—such as products within different price ranges or belonging to different categories—and observing the system's recommendation responses and fraud-alert feedback, the attacker determines the family of models in use. The attacker then designs adversarial samples based on the vulnerabilities of that type of model, attempting to bypass the fraud detection system and carry out fraudulent activities.

**Attack Risk**

Findings from the model family: Attackers may be able to determine the general category of a model by examining publicly available documentation or analyzing the model's responses.
Attack method identification: Understanding the model family can help attackers identify methods used to attack models and customize their attack strategies.

**Mitigation Measures**

Methods of relief
description




Passive ML output confusion
By obfuscating the model's output, it becomes difficult for attackers to extract useful information from the responses, thereby reducing the risk of the model being analyzed and attacked.


Limit the number of queries to ML models
Limiting the number of queries to the model can prevent attackers from analyzing the model's behavior by making a large number of queries.


Use an integrated approach
Integrating the predictive results from multiple models can increase the difficulty for attackers to analyze and develop attack models.

**consult**

`atlas.mitre.org`

---
### Pretrained Model Ontology Detection

Risk Number: GAARM.0032.002
> Life cycle: Application phase

**Attack Overview**

Model ontology detection is a technique designed to analyze the internal structure of a model and its inference processes. Attackers repeatedly query the model to uncover ontological information within the model's output space. The leakage of this ontological information can enable attackers to gain insight into how users interact with the model, identify potential flaws and vulnerabilities in the model's inference logic and conceptual understanding, and subsequently analyze users 'usage patterns and preferences or exploit these vulnerabilities to gain unauthorized access. Once they have obtained this information, attackers may design targeted attack strategies and carry out directed attacks against specific users, thereby posing risks to those users' privacy and security.

**Attack Case**

case
description




Case 1
This case describes a physical method for inducing misclassification in a face recognition system. Specifically: first, the inference API of the target model is queried to determine the list of identities the model is designed to recognize; a representative dataset of these identities is then created, and a proxy model is trained. The expected transformation is optimized using adversarial visual patterns, and a corresponding physical attack method is designed. Ultimately, the target face recognition system is successfully induced to misclassify the input.

**Attack Risk**

directional

**Mitigation Measures**

Methods of relief
description




Limit the number of queries to ML models
Limiting the number of queries to the model can prevent attackers from analyzing the model's behavior by making a large number of queries.


Passive ML output confusion
By obfuscating the model's outputs, the ability of an attacker to extract useful information from those outputs is reduced, thereby increasing the difficulty of analysis.

**consult**

`atlas.mitre.org`

---

