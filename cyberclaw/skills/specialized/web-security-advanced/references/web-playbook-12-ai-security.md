#AIsafe
English: AI Security
- Entry Count: 4
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## LLM Prompt Injection Attacks
- ID: ai-prompt-injection
- Difficulty: beginner
- Subcategory: Prompt Injection
- Tags: AI, LLM, Prompt Injection, ChatGPT, Prompt Injection
- Original Extracted Source: original extracted web-security-wiki source/ai-prompt-injection.md
Description:
Carefully constructed user inputs can cover or bypass the LLM (large language model) system prompt, causing the AI to perform unintended actions. These include direct injection (DPI) and indirect injection (IPI); such attacks can lead to system-prompt leakage, circumvention of security safeguards, data leakage, and unauthorized operations.
Prerequisites:
- The target application integrates an LLM.
- Text input can be interacted with the LLM.
Execution Outline:
1.1 System alert leakage
2.2. Bypassing the safety guardrail
3.3 Indirect Prompt Injection (IPI)
4.4. Utilizing AI tool invocation (Function Calling)
## AI Model Stealing and Inference Attacks
- ID: ai-model-extraction
- Difficulty: advanced
- Subcategory: Model Attacks
- Tags: AI, model theft, model extraction, membership inference, API abuse
- Original Extracted Source: original extracted web-security-wiki source/ai-model-extraction.md
Description:
By employing a large number of carefully designed queries to conduct black-box attacks on AI models, attackers can steal model parameters (Model Extraction), infer training data (Membership Inference), or discover the model's decision boundaries. Using these capabilities, attackers can build functionally equivalent surrogate models or extract private data.
Prerequisites:
- Objective: Provide an AI inference API.
- The API returns a probability/confidence score.
Execution Outline:
1.1 API Discovery and Capability Analysis
2.2. Model Extraction
3.3 Member Inference Attack (MIA)
4.4. Extraction of Training Data
## Adversarial Attack
- ID: ai-adversarial
- Difficulty: expert
- Subcategory: Adversarial Attacks
- Tags: AI, adversarial samples, adversarial, FGSM, evasion
- Original Extracted Source: original extracted web-security-wiki source/ai-adversarial.md
Description:
By introducing tiny perturbations that are imperceptible to humans into the input data, AI models can be induced to produce incorrect predictions. Adversarial sample attacks can be applied to various AI models, including those used for image classification, text analysis, and speech recognition, and they pose a threat to autonomous driving systems, security detection systems, and content moderation systems.
Prerequisites:
- The objective is to use AI for automated decision-making.
- Input data can be controlled.
Execution Outline:
1.1 White-box attack — FGSM
2.2 Black-box attacks — query-based
3.3 Text Adversarial Attacks
4.4. Physical-world counterattacks
## RAG Poisoning and Knowledge Base Injection
- ID: ai-rag-poisoning
- Difficulty: intermediate
- Subcategory: RAG attacks
- Tags: AI, RAG, knowledge base, vector database, data poisoning
- Original Extracted Source: original extracted web-security-wiki source/ai-rag-poisoning.md
Description:
For AI applications that use the RAG (Retrieval-Augmented Generation) architecture, an attacker can influence the AI's responses by poisoning the documents in the knowledge base. The attacker can inject documents containing malicious instructions into the vector database. When a user query triggers retrieval, these malicious documents are incorporated into the AI's context and enable indirect prompt injection.
Prerequisites:
- The objective is to use the RAG architecture.
- Documents can be submitted to the knowledge base.
- Understand the RAG retrieval mechanism
Execution Outline:
1.1 RAG Architecture Identification and Analysis
2.2 Knowledge-base poisoning — injecting malicious documents
3.3. Triggering the retrieval of poisoned documents
4.4. Direct attacks on vector databases

