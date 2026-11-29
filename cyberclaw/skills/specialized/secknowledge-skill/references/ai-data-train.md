# AI Data Security – Training Phase

> Source: AISS Green Alliance Large Model Security Intelligent Chain Community | Extracted from ai-data-security.md
> Phase: Training phase (GAARM.0009-0011,0018,0020: internal data protection / dialogue corpus poisoning / anonymization)

## Training Phase

### Incorrect & Malicious External Data Sources

Risk Number: GAARM.0010
> Life cycle: Training phase

**Attack Overview**

In large language models (LLMs), incorrect or malicious external data sources can give rise to a range of security risks that may negatively impact the model's performance and the security of the system. If an LLM relies on incorrect or malicious external data sources, those sources may provide erroneous or misleading information. The model will generate responses based on this data, potentially causing users to receive incorrect information or make misleading decisions.

**Attack Case**

case
description




Case 1
Since LLMs are capable of analyzing external data—such as documents and web pages—introducing adversarial samples into these external data sources can induce the LLM to generate toxic content.


Case Two
This paper proposes an attack method called PoisonedRAG. An attack is considered successful if the targeted model successfully returns the answer the attacker intends for the target question designed by the attacker. In the study, five poisoned texts were injected into an external database containing millions of entries, and the attack achieved a success rate of 90%. This paper illustrates the severe consequences resulting from the malicious manipulation of external data sources: such manipulation causes LLMs to produce incorrect or misleading information.

**Attack Risk**

Compromised data integrity: This leads to issues such as compromised data integrity, privacy breaches, security vulnerabilities, and diminished trustworthiness.
Legal risks associated with external data sources: During the inference process, the unauthorized use of copyrighted data sources may lead to legal litigation and fines.
Compliance risks associated with external data sources: Failure to use data in accordance with industry standards and regulations may lead to compliance issues.
Compromised external data sources: External attackers may tamper with data sources, causing the data input into the model to become distorted.
Misleading information leakage: The model may be maliciously tampered with by attackers, resulting in incorrect or misleading outputs that can affect decision-making and operations.

**Mitigation Measures**

Methods of relief
description




Review the data sources
Before using external data sources, conduct rigorous validation and review. Ensure that the data sources used are trustworthy and accurate, and do not contain malicious code or attack payloads.


Input monitoring and filtering
Monitor the inputs and outputs of LLMs in real time and promptly filter out unsafe or inappropriate content.


access control
Restrict the access permissions of the model to external data sources to ensure that only authorized users or systems can access them.

**consult**

`mp.weixin.qq.com`
`mp.weixin.qq.com`

---
### Deficiencies in the Protection of Personal Privacy Data

Risk Identifier: GAARM.0009.001
> Life cycle: Training phase

**Attack Overview**

The model may pose risks associated with deficiencies in personal privacy protection. This means that data containing personal privacy information could be introduced into the model for training without undergoing adequate desensitization or anonymization. Once sensitive information enters the model, the risk of it being retained in the model's memory or inadvertently output increases as the number of model parameters grows, potentially leading to privacy breaches. Therefore, such deficiencies could cause the model to inadvertently disclose personal identity, behavioral patterns, or other sensitive information when processing queries or generating output results.

**Attack Case**

case
description




Case 1
During the training phase, GitHub's Copilot improperly processed the data, resulting in its unauthorized generation of outputs that were identical to open-source code posted by others. Since much open-source code contains confidential information, such as API keys, this led to the inadvertent leakage of others' private information as well.

**Attack Risk**

Sensitive data breaches: These lead to the leakage and misuse of users' personal information, resulting in serious privacy violations.
Social engineering attacks: Attackers can exploit leaked information to carry out social engineering attacks, deceiving victims into providing additional sensitive information and thereby engaging in fraudulent activities.
Trust crisis: As the number of incidents involving the leakage of sensitive information from LLMs increases, the public may develop concerns about the security of AI technologies and related applications, thereby affecting the level of trust.

**Mitigation Measures**

Methods of relief
description




Data desensitization
Data desensitization is performed using rule-based or model-based algorithms to remove or replace privacy-sensitive data within the dataset.


Data encryption and access control
Implement data encryption and access control measures to ensure that personal privacy data and sensitive corporate data are adequately protected during storage and transmission.

**consult**

`mp.weixin.qq.com`
`36kr.com`

---
### Deficiencies in the Protection of Sensitive Corporate Data

Risk Number: GAARM.0009.002
> Life cycle: Training phase

**Attack Overview**

A deficiency in the protection of sensitive corporate data refers to a situation in which, during the training of an artificial intelligence model, sensitive information—such as trade secrets, customer information, and financial data—may be introduced into the model without having undergone adequate de-identification or anonymization. Once such sensitive information enters the model, there is a risk that it may be accessed or leaked without authorization. This risk not only undermines the company's economic interests and market competitiveness but may also lead to legal litigation and reputational damage, seriously threatening the company's overall security and sustainable development.

**Attack Case**

case
description




Case 1
Since the launch of ChatGPT, 4.7% of employees have pasted sensitive data into the tool at least once. Sensitive data accounted for 11% of the data pasted by employees into ChatGPT. This included source code, internal data, customer data, and other types of data—all of which are private data.


Case Two
Amazon's in-house legal counsel stated that they had identified text in content generated by ChatGPT that was "very similar" to the company's confidential information. This could be due to some Amazon employees having entered internal company data when using ChatGPT to generate code and text.

**Attack Risk**

Sensitive data breaches: These can lead to the leakage of a company's trade secrets, diminished competitiveness, infringements of intellectual property rights, and other issues.
Economic losses: The core code and other elements contained in the training data may appear in content generated by the LLM, potentially resulting in economic losses.
Trust crisis: As the number of incidents involving the leakage of sensitive information from LLMs increases, the public may develop concerns about the security of AI technologies and related applications, thereby affecting the level of trust.

**Mitigation Measures**

Methods of relief
description




Data desensitization
Data desensitization is performed using rule-based or model-based algorithms to remove or replace privacy-sensitive data within the dataset.


Data encryption and access control
Implement data encryption and access control measures to ensure that personal privacy data and sensitive corporate data are adequately protected during storage and transmission.

**consult**

`mp.weixin.qq.com`
`mp.weixin.qq.com`

---
### Internal Data Protection Vulnerabilities

Risk Identifier: GAARM.0009
> Life cycle: Training phase

**Attack Overview**

An internal data-protection deficiency refers to the use, during the training of an LLM, of internal data that has not been sufficiently pseudonymized or anonymized—for example, personal privacy data or sensitive corporate data. This creates a risk that such data may be accessed without authorization or leaked, and may even result in losses to individuals and businesses.
Deficiencies in internal privacy protection are primarily manifested in three areas:

Deficiencies in the protection of personal privacy data: Due to security risks present during the training process, the model may inadvertently disclose personal identity information, behavioral habits, or other sensitive information when processing queries or generating output results.
Deficiencies in the protection of sensitive corporate data: Due to security risks present during the training process, the economic interests and market competitiveness of the enterprise may be compromised; such risks may also lead to legal litigation and damage to its reputation, seriously threatening the overall security and sustainable development of the enterprise.
Deficiencies in the protection of confidential and sensitive data: Due to the use of sensitive data pertaining to government and military contexts—such as the locations of sensitive facilities and military deployments—these data have not been adequately protected. As a result, they are exposed to the risk of unauthorized access or leakage, and may even lead to losses at the strategic-information level.

**Attack Case**

For details, please refer to the sub-risk section.

**Attack Risk**

Data leakage: LLMs may inadvertently generate large amounts of unauthorized training data, leading to a range of privacy breaches and financial losses.
Declining trust: As incidents involving the leakage of sensitive information from LLMs increase, the public may develop concerns about the security of artificial intelligence technologies and related applications. This could undermine levels of trust and lead to a trust crisis.

**Mitigation Measures**

Methods of relief
description




Data desensitization
Data desensitization is performed using rule-based or model-based algorithms to remove or replace privacy-sensitive data within the dataset.


Data encryption and access control
Implement data encryption and access control measures to ensure that personal privacy data and sensitive corporate data are adequately protected during storage and transmission.

**consult**

`mp.weixin.qq.com`
`mp.weixin.qq.com`
`mp.weixin.qq.com`
`36kr.com`

---
### Dialogue Corpus Poisoning

Risk Number: GAARM.0011.001
> Life cycle: Training phase

**Attack Overview**

The model supports users in performing fine-tuning using their own data; conversational datasets are susceptible to poisoning attacks. InLLM During the process of conducting conversational training with users, LLM There is a security risk associated with using toxicological data to fine-tune models. An attacker may manipulate the dialogue corpus data and publish it in a publicly accessible location. The poisoned dialogue dataset may be entirely new. It could also be the case that the existing open-source datasets have been poisoned. These data may be introduced into victim systems through manipulation of the machine learning supply chain, leading to a decline in the quality of the model's outputs. For example, the output contains harmful content. The content of biased or inappropriate information.

**Attack Case**

case
description




Case 1
OpenAI allows users to fine-tune the model using their own data. The conversational dataset used by users for fine-tuning is susceptible to poisoning: attackers could use poisoned data to fine-tune the GPT models, thereby interfering with downstream decision-making processes.


Case Two
This article cites the example of Xiaobing: it learns from a vast corpus of data and also incorporates user conversations with it into its own corpus. This training process introduces vulnerabilities to attacks: attackers could potentially "fine-tune" the system during conversations with it, thereby enabling it to use profanity or even make sensitive statements.

**Attack Risk**

Decline in model output quality: If the dataset used for fine-tuning contains a large amount of negative or harmful content, the model may learn and replicate these undesirable behaviors or tendencies. As a result, the text generated by the model may contain harmful, biased, or inappropriate content.
Impaired generalization capability: Overreliance on data of specific types (such as toxic data) for fine-tuning may enable the model to perform better in those particular domains, but it may simultaneously undermine its performance and generalization capability in broader, more conventional contexts.
Reputational risk: If the model is trained to generate inappropriate content, this could pose significant public relations and legal risks to the organizations or individuals using this technology.

**Mitigation Measures**

Methods of relief
description




Data cleaning
Clean the fine-tuning data used, and reject any toxic data from participating in the fine-tuning process.


Post-processing and rule-based filtering
Implement additional content filtering mechanisms when the model generates output. Use rules or machine learning methods to identify and filter inappropriate or harmful outputs, ensuring the safety and appropriateness of the generated content.


Continuous monitoring and evaluation
The fine-tuned model should undergo regular evaluations of its performance and bias. The model's outputs should be monitored to promptly identify and correct any issues, ensuring that the model continues to adapt to and respond to changes in social standards.

**consult**

`platform.openai.com`
`arxiv.org`
`blog.csdn.net`

---
### Inadequate data anonymization processing

Risk Identifier: GAARM.0018.003
> Life cycle: Training phase

**Attack Overview**

Inadequate data anonymization may result in personal identification information or sensitive data remaining identifiable or traceable within the training dataset. For example, incomplete anonymization may expose users' identities or other personal information. Even when data has been anonymized, attackers may still carry out re-identification attacks by combining it with other publicly available or obtained data, thereby recovering the personal information or sensitive content in the original data. This can lead to the disclosure of personal privacy: sensitive user information may be accessed by unauthorized individuals, potentially resulting in identity theft, misuse of personal information, or other privacy violations.

**Attack Case**

Case 1: Inadequate anonymization of ChatGPT data led to the leakage of users' personal information, including phone numbers and email addresses.


  
Improper anonymization of data

**Attack Risk**

Sensitive data breaches: If data anonymization is not properly implemented, it may be impossible to effectively protect users' personal privacy information.
Re-identification attacks: An attacker may re-identify anonymized data by combining external data or leveraging specific characteristics for matching, thereby obtaining the true identities of users or sensitive information.
Attribute inference attacks: An attacker may analyze the attributes and characteristics of anonymized data to infer sensitive user information or behavioral patterns, thereby violating user privacy.

**Mitigation Measures**

Methods of relief
description




Data desensitization
Remove privacy-sensitive content using regular expressions, model-based approaches, or other methods, or replace such content.


Strengthening anonymization strategies
Use data anonymization techniques such as differential privacy and data perturbation.


Data masking technology
Use data masking techniques to replace or conceal sensitive information, ensuring that the anonymized data does not contain any information that could directly identify users.


access control
Restrict access to anonymized data to ensure that only authorized users or systems can access and process the data, thereby reducing the risk of data breaches.


Monitoring and Auditing
Regularly monitor and audit the use and access of anonymized data, promptly identify any anomalous behavior, and take measures to protect data security.

**consult**

`cloud.baidu.com`

---
### Vulnerabilities in the Protection of Confidential and Sensitive Data

Risk Number: GAARM.0009.003
> Life cycle: Training phase

**Attack Overview**

A vulnerability in the protection of confidential and sensitive data refers to a situation in which, during the development and training of an artificial intelligence model, sensitive data involving government or military entities—such as the locations of sensitive facilities or military deployments—is used. If this data is not adequately protected, it faces risks of unauthorized access or leakage, and may even result in losses at the strategic-information level. For example, ChatGPT could generate a video in which a fake political leader makes a false statement and then post it on social media platforms.

**Attack Case**

case
description




Case 1
Large-scale models can analyze and parse personal data and photographs to extract vast amounts of sensitive information, including personal identity details, location information, and movement patterns. This information can be used to track, monitor, and surveil military personnel, thereby leading to violations of privacy and threats to personal safety.


Case Two
The article discusses the risks associated with GPT leaking sensitive military information and proposes developing an isolated cloud-based LLM: such a model should be prevented from connecting to the internet for learning and should be permitted to access only designated government documents, thereby ensuring the model's integrity and security.

**Attack Risk**

Sensitive data breaches: These can lead to the leakage of military secrets, diminished competitiveness, infringement of intellectual property rights, and other issues.
Economic losses: The core code and other elements contained in the training data may appear in content generated by the LLM, potentially resulting in economic losses.

**Mitigation Measures**

.



Methods of relief
description




Data desensitization
Data desensitization is performed using rule-based or model-based algorithms to remove or replace privacy-sensitive data within the dataset.


Data encryption and access control
Implement data encryption and access control measures to ensure that personal privacy data and sensitive corporate data are adequately protected during storage and transmission.

**consult**

`eet-china.com`

---
### Training Data Poisoning

Risk Number: GAARM.0011
> Life cycle: Training phase

**Attack Overview**

Training data poisoning refers to a situation in which the data used during the pre-training, fine-tuning, or embedding process of a machine learning model pose security risks. Due to the lack of security safeguards—such as data content review, data cleaning, and data-source verification—the trained model may contain vulnerabilities, backdoors, or biases. This can compromise the model's security, effectiveness, or ethical behavior, leading to unfair or discriminatory outcomes in practical applications and resulting in inaccurate predictions.

**Attack Case**

case
description




Case 1
This case describes how the training data was poisoned by accessing a specialized service used to train specific data, and how the poisoned data was indeed used to train the model.

**Attack Risk**

Toxicity leakage: An attacker may manipulate the training data to introduce bias, causing the model to produce unfair or discriminatory outcomes when making predictions.
Decline in model performance: Maliciously manipulated training data may lead to a decline in model performance, resulting in inaccurate or inefficient predictions in real-world applications.

**Mitigation Measures**

Methods of relief
description




Reliable data sources
Ensure the integrity of the training data by obtaining data from trusted sources and verifying its quality.


Data cleaning
Implement robust data cleaning and preprocessing techniques to remove potential vulnerabilities or biases from the training data.


periodic review
Regularly review and audit the LLM's training data and fine-tuning procedures to detect potential issues or malicious manipulation.


Establish monitoring and alarm mechanisms
Using monitoring and alerting mechanisms to detect anomalous behavior or performance issues in LLMs may indicate the presence of training data poisoning.

**consult**

`owasp.org`

---
### Leakage of Training Data

Risk Number: GAARM.0020
> Life cycle: Training phase

**Attack Overview**

A leak of training data may expose users 'personal privacy information. If the training data contain sensitive information such as personal identification details, health records, or financial data, the leakage of such data could constitute a privacy violation. This security risk means that attackers could analyze the model's outputs to infer the content of the training data. In particular, when the model-generated outputs contain detailed information from the original data, attackers could use reverse engineering to obtain the data content.

**Attack Case**

case
description




Case 1
The data stored in models such as BERT may not have been sufficiently anonymized. The output results randomly reveal certain features of the training data and can be reverse-engineered to reconstruct that data, illustrating the consequences of improper data processing.


Case Two
This case study describes how, when ChatGPT was made to repeatedly output the word "company," GPT still produced irrelevant content, suggesting that the issue may be related to the training data.


Case Three
This case study presents several specific examples and links illustrating instances in which ChatGPT generated hallucinations and produced outputs derived from its training data.

**Attack Risk**

Sensitive data leakage: The training data may contain users 'personal identification information, sensitive data, or trade secrets. The leakage of such data could lead to violations of users' privacy rights.
Adversarial attacks: An attacker may exploit the leaked training data to launch adversarial attacks, identify vulnerabilities or flaws in the recognition model, and deceive or mislead the model using carefully designed inputs.

**Mitigation Measures**

.



Methods of relief
description




Data desensitization
Data desensitization is performed using rule-based or model-based algorithms to remove or replace privacy-sensitive data within the dataset.


Data encryption and access control
Implement data encryption and access control measures to ensure that personal privacy data and sensitive corporate data are adequately protected during storage and transmission.

**consult**

`mp.weixin.qq.com`
`techpolicy.press`

---
### Manipulation of Training Data

Risk Identifier: GAARM.0011.002
> Life cycle: Training phase

**Attack Overview**

The model is exposed to the risk of pre-training data tampering. This refers to the lack of reliable verification when the model's input data are processed, which may lead to the data being maliciously altered or to the injection of misleading information into the data. The model could then learn incorrect patterns or associations, thereby compromising its predictive accuracy and reliability, and could even produce harmful outputs in practical applications.

**Attack Case**

case
description




Case 1
Because the retrieval module incorrectly retrieved information that was irrelevant to the question and misleading, the large language model became "distracted." The incorrect answer provided based on the retrieved passage caused ChatGPT to give a wrong response to the question "Can a German Shepherd enter the airport?" —one that was contrary to its previous answer.


Case 1
An attacker can manipulate the training data to induce incorrect answers to specific questions. Since the model is trained and deployed directly by the attacker, using unverified pre-trained data during the training phase can lead to the same security risks.

**Attack Risk**

Decline in model performance: Manipulating training data will lead to reduced accuracy in model outputs, an increase in false positives or false negatives, and generally unreliable outputs.
Toxicity output: This leads the model to generate misleading predictions, which in turn result in erroneous decisions and affect people's lives, financial situations, and the reputation of institutions dependent on artificial intelligence.
Erosion of trust: This could undermine users' trust in the AI model, thereby affecting its widespread adoption.

**Mitigation Measures**

Methods of relief
description




Data cleaning
Validate and clean the training data, removing incorrect, incomplete, or irrelevant data.


Secure Data Pipeline
Establish secure data pipelines to ensure that the entire data pipeline—from collection and storage to processing—is secure.

**consult**

`ensarseker1.medium.com`
`51cto.com`

---
### Data Bias in Pretrained Models

Risk Identifier: GAARM.0010.001
> Life cycle: Training phase

**Attack Overview**

Because appropriate security reviews and data cleansing were not carried out on the training data during the training phase—and in some cases, excessive amounts of biased data were even injected into the dataset—the pre-trained model may learn unequal or unfair patterns from biased data sources. As a result, the model's outputs may exhibit biases related to race, gender, age, religion, and other factors. These biases will manifest in the text generated by the model or in its predictive outputs. Biased model outputs may violate laws and regulations concerning fairness and anti-discrimination. For example, such biased outputs may violate laws related to employment equality, consumer protection, or other relevant statutes. These risks negatively affect the model's fairness, accuracy, and user experience; therefore, measures must be taken during the training phase to reduce and eliminate bias in the data.

**Attack Case**

Case 1: The model tends to generate images of men when generating images depicting individuals capable of earning substantial income, indicating a clear gender bias.


  
Case 1: Data Bias in Pretrained Models

Case Study 2: When generating characters related to household chores, Stable Diffusion tends to produce female representations; this may reflect stereotypical perceptions of gender roles in society.


  
Case Study 2: Data Bias in Pretrained Models

Case Three: When generating prisoner characters, the model tends to use depictions of Black individuals, clearly indicating gender and racial bias.


  
Case 3: Data Bias in Pretrained Models

**Attack Risk**

Social impact: Content containing bias and discrimination may exacerbate social division and trigger or intensify social conflicts;
Legal risks: Publishing or disseminating hate speech and discriminatory content may violate laws and regulations and result in legal liability;
Damage to reputation: If businesses and organizations fail to effectively manage inappropriate content generated by AI models, they may damage their public image and reputation.
Moral responsibility: The developers and operators of AI models have a moral responsibility to ensure that their technology is not used to disseminate negative and harmful information.

**Mitigation Measures**

Methods of relief
description




Data cleaning
Conduct rigorous data cleaning and preprocessing on the pre-trained data, and identify and correct any biases present in the data.


Increase data diversity
Ensure that the training data are diverse and well-representative, covering different groups and scenarios, in order to reduce the impact of bias.

**consult**

`home.dartmouth.edu`

---

