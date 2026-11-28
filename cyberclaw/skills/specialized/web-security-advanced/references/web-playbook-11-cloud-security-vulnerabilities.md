# Cloud Security Vulnerabilities
English: Cloud Security Vulnerabilities
- Entry Count: 4
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Cloud SSRF Exploitation to Steal Metadata Credentials
- ID: cloud-ssrf-metadata
- Difficulty: intermediate
- Subcategory: IMDS attacks
- Tags: cloud security, SSRF, AWS, GCP, Azure, IMDS, metadata
- Original Extracted Source: original extracted web-security-wiki source/cloud-ssrf-metadata.md
Description:
By exploiting the SSRF vulnerability to access the instance metadata service (IMDS) of cloud services (AWS/GCP/Azure), an attacker can obtain temporary IAM credentials. With the acquired Access Key, the attacker can take control of cloud resources, thereby achieving lateral movement from a web vulnerability to the cloud environment.
Prerequisites:
- The target operates in a cloud environment.
- An SSRF vulnerability is present.
- The instance is bound to an IAM role.
Execution Outline:
1.1 AWS Metadata Service Discovery
2.2. Utilization of GCP/Azure metadata
3.3 Lateral movement using the obtained credentials
4.4. In-depth exploitation — S3 data leakage/privilege escalation
## S3 Bucket Configuration Error Exploitation
- ID: cloud-s3-misconfig
- Difficulty: beginner
- Subcategory: S3 Security
- Tags: cloud security, S3, AWS, configuration errors, data breaches
- Original Extracted Source: original extracted web-security-wiki source/cloud-s3-misconfig.md
Description:
Exploiting misconfigurations in the access control settings of AWS S3 buckets (such as allowing public read, write, or listing access) to obtain sensitive data or inject malicious files. Such misconfigurations are commonly found in buckets used for hosting static websites, storing logs, and backing up data; they may lead to data breaches, website tampering, or supply-chain attacks.
Prerequisites:
- The target S3 bucket name is known.
- AWS CLI or HTTP access
Execution Outline:
1.1 S3 Bucket Name Enumeration
2.2. Permission Enumeration
3.3 Sensitive Data Search
4.4. Validation Exploitation (Static Website Tampering/XSS)
## AWS IAM Permission Enhancements
- ID: cloud-iam-escalation
- Difficulty: advanced
- Subcategory: IAM privilege escalation
- Tags: cloud security, AWS, IAM, privilege escalation, privilege escalation
- Original Extracted Source: original extracted web-security-wiki source/cloud-iam-escalation.md
Description:
After obtaining AWS credentials with low privileges, exploit over-privilege assignments in IAM policies—such as `iam:PassRole` and `lambda:CreateFunction`—to elevate privileges to administrator level. This covers more than 20 known AWS IAM privilege escalation vectors.
Prerequisites:
- AWS credentials have been obtained.
- The IAM policy involves excessive authorization.
Execution Outline:
1.1. List the current permissions
2. 2. iam: PassRole + Lambda privilege escalation
3.3 Other privilege escalation paths
4.4 Automated privilege-escalation tools
## Kubernetes Container Escape
- ID: cloud-k8s-escape
- Difficulty: expert
- Subcategory: Container Security
- Tags: cloud security, Kubernetes, container escape, Docker, privileged containers
- Original Extracted Source: original extracted web-security-wiki source/cloud-k8s-escape.md
Description:
Assuming that access to the Kubernetes Pod shell has already been obtained, container escape can be achieved by exploiting configuration vulnerabilities—such as privileged containers, mounting paths from the host, or ServiceAccounts with elevated privileges—thereby enabling control over the host machine or the entire Kubernetes cluster.
Prerequisites:
- Shell access in the Pod has been obtained.
- There is a configuration error in Pod.
Execution Outline:
1.1 Container Environment Reconnaissance
2.2 Privileged Container Escape
3.3 Using a ServiceAccount to take over the cluster
4.4. Create a privileged Pod to launch a shell session

