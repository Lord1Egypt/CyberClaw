# Frame vulnerability
English: Framework Vulnerabilities
- Entry Count: 18
- Use this file to shortlist relevant payloads, then open the linked source markdown for the full workflow and commands.
## Log4j RCE (Log4Shell)
- ID: log4j-rce
- Difficulty: intermediate
- Subcategory: Log4j
- Tags: log4j, rce, cve-2021-44228, log4shell
- Original Extracted Source: original extracted web-security-wiki source/log4j-rce.md
Description:
Apache Log4j Remote Code Execution Vulnerability
Prerequisites:
- Use Log4j version 2.x.
- User input is recorded in the log.
Execution Outline:
1.1 Detecting vulnerabilities
2.2 DNS Off-Net Testing
3.3. Constructing a malicious LDAP server
4.4. Obtain the Shell
## Spring Actuator Vulnerability
- ID: spring-actuator
- Difficulty: intermediate
- Subcategory: Spring
- Tags: spring, actuator, rce, java
- Original Extracted Source: original extracted web-security-wiki source/spring-actuator.md
Description:
Security vulnerability in Spring Boot Actuator endpoints
Prerequisites:
- Spring Boot application
- Exposure of the actuator endpoint
Execution Outline:
1.1. Probe the Actuator endpoint
2.2. Obtaining Sensitive Information
3.3. Download the heap dump
4.4. ENV endpoint RCE
## Fastjson RCE
- ID: fastjson-rce
- Difficulty: advanced
- Subcategory: Fastjson
- Tags: fastjson, rce, deserialization, java
- Original Extracted Source: original extracted web-security-wiki source/fastjson-rce.md
Description:
Alibaba FastJSON deserialization remote code execution vulnerability
Prerequisites:
- Use the Fastjson library
- A deserialization vulnerability exists.
Execution Outline:
1.1. Detecting Fastjson
2.2 JNDI Injection
3.3. Setting Up a Malicious Service
4.4 Bypassing AutoType detection
## Spring SpEL Injection
- ID: spring-spel
- Difficulty: intermediate
- Subcategory: Spring SpEL
- Tags: spring, spel, expression, rce
- Original Extracted Source: original extracted web-security-wiki source/spring-spel.md
Description:
Spring Expression Language injection attack
Prerequisites:
- Use the Spring framework
- There are SpEL injection points.
Execution Outline:
1.1 Detection of SpEL injection
2. 2. Command Execution
3.3. File Reading
4.4 DNS offloading
## Spring Cloud Vulnerability
- ID: spring-cloud
- Difficulty: advanced
- Subcategory: Spring Cloud
- Tags: spring, cloud, rce, deserialization
- Original Extracted Source: original extracted web-security-wiki source/spring-cloud.md
Description:
Exploitation of vulnerabilities related to Spring Cloud
Prerequisites:
- Use Spring Cloud
- Vulnerable version
Execution Outline:
1. 1. Spring Cloud Gateway RCE
2. 2. Spring Cloud Function SpEL
3. 3. Spring Cloud Netflix
## Struts2 Remote Code Execution
- ID: struts2-rce
- Difficulty: intermediate
- Subcategory: Struts2
- Tags: struts2, rce, java, apache
- Original Extracted Source: original extracted web-security-wiki source/struts2-rce.md
Description:
Apache Struts2 framework RCE vulnerability
Prerequisites:
- Use the Struts2 framework
- Vulnerable version
Execution Outline:
1.1 The S2-045 vulnerability
2. 2. S2-046 vulnerability
3. 3. S2-057 vulnerability
4.4. S2-061/S2-062 vulnerabilities
## Struts2 OGNL Expression Injection
- ID: struts2-ognl
- Difficulty: advanced
- Subcategory: Struts2 OGNL
- Tags: struts2, ognl, expression, injection
- Original Extracted Source: original extracted web-security-wiki source/struts2-ognl.md
Description:
A Detailed Explanation of Struts2 OGNL Expression Injection Techniques
Prerequisites:
- Use the Struts2 framework
- An OGNL injection point exists.
Execution Outline:
1.1 OGNL Basic Syntax
2. 2. Bypassing security restrictions
3.3 Command Execution Techniques
4.4. File Operations
## WebLogic Remote Code Execution
- ID: weblogic-rce
- Difficulty: advanced
- Subcategory: WebLogic
- Tags: weblogic, rce, java, oracle
- Original Extracted Source: original extracted web-security-wiki source/weblogic-rce.md
Description:
Oracle WebLogic Server RCE vulnerability
Prerequisites:
- Use WebLogic Server
- Vulnerable version
Execution Outline:
1. 1. CVE-2017-10271
2. 2. CVE-2019-2725
3. 3. CVE-2020-14882
## WebLogic T3 Protocol Attack
- ID: weblogic-t3
- Difficulty: advanced
- Subcategory: WebLogic T3
- Tags: weblogic, t3, deserialization, java
- Original Extracted Source: original extracted web-security-wiki source/weblogic-t3.md
Description:
WebLogic T3 Protocol Deserialization Vulnerability
Prerequisites:
- Open the T3 port in WebLogic
- Vulnerable version
Execution Outline:
1.1. T3 Service Discovery
2.2. Use of tools in attacks
3.3 Constructing a malicious T3 request
## WebLogic IIOP Protocol Attacks
- ID: weblogic-iiop
- Difficulty: advanced
- Subcategory: WebLogic IIOP
- Tags: weblogic, iiop, deserialization, corba
- Original Extracted Source: original extracted web-security-wiki source/weblogic-iiop.md
Description:
WebLogic IIOP Protocol Deserialization Vulnerability
Prerequisites:
- WebLogic opens the IIOP port
- Vulnerable version
Execution Outline:
1.1 Detecting IIOP services
2. 2. CVE-2020-2551
3.3 Constructing an IIOP request
## ThinkPHP Remote Code Execution
- ID: thinkphp-rce
- Difficulty: intermediate
- Subcategory: ThinkPHP
- Tags: thinkphp, rce, php, framework
- Original Extracted Source: original extracted web-security-wiki source/thinkphp-rce.md
Description:
ThinkPHP Framework RCE Vulnerability
Prerequisites:
- Use the ThinkPHP framework
- Vulnerable version
Execution Outline:
1. 1. ThinkPHP 5.x RCE
2. 2. ThinkPHP 5.1.x RCE
3. 3. ThinkPHP 5.0.23 RCE
4.4. Information Collection
## Laravel Remote Code Execution
- ID: laravel-rce
- Difficulty: intermediate
- Subcategory: Laravel
- Tags: laravel, rce, php, framework
- Original Extracted Source: original extracted web-security-wiki source/laravel-rce.md
Description:
RCE vulnerability in the Laravel framework
Prerequisites:
- Use the Laravel framework
- Vulnerable version or configuration exists
Execution Outline:
1. 1. CVE-2021-3129
2.2. Information Leakage in Debugging Mode
3. 3. Leakage of the.env file
4.4.APP_KEY exploitation
## Apache Shiro Deserialization
- ID: shiro-deserialize
- Difficulty: intermediate
- Subcategory: Apache Shiro
- Tags: shiro, deserialization, java, rememberme
- Original Extracted Source: original extracted web-security-wiki source/shiro-deserialize.md
Description:
Apache Shiro RememberMe deserialization vulnerability
Prerequisites:
- Use Apache Shiro
- Vulnerable version
Execution Outline:
1.1 Detect Shiro
2.2. Use ysoserial to generate a payload.
3.3 Sending malicious requests
4.4. Common Key List
## JBoss Exploit
- ID: jboss-vuln
- Difficulty: intermediate
- Subcategory: JBoss
- Tags: jboss, rce, java, deserialization
- Original Extracted Source: original extracted web-security-wiki source/jboss-vuln.md
Description:
JBoss Application Server vulnerability
Prerequisites:
- Use the JBoss server
- Vulnerable version
Execution Outline:
1.1 JMXInvokerServlet deserialization vulnerability
2.2 Deploying the WAR file to the JMX Console
3.3 BSHDeployer Deployment
4.4. Use of Tools
## Apache Tomcat Vulnerability
- ID: tomcat-vuln
- Difficulty: intermediate
- Subcategory: Tomcat
- Tags: tomcat, rce, java, manager
- Original Extracted Source: original extracted web-security-wiki source/tomcat-vuln.md
Description:
Exploitation of Apache Tomcat server vulnerabilities
Prerequisites:
- Use the Tomcat server
- Vulnerable version or configuration exists
Execution Outline:
1.1 Weak passwords in the Manager App
2.2 Deploying the WAR file
3. 3. CVE-2020-1938 Ghostcat
4.4 PUT method for writing arbitrary files
## Vulnerabilities in the Django Framework
- ID: django-vuln
- Difficulty: intermediate
- Subcategory: Django
- Tags: django, python, framework, sql
- Original Extracted Source: original extracted web-security-wiki source/django-vuln.md
Description:
Security vulnerabilities in the Django framework
Prerequisites:
- Use the Django framework
- Vulnerable version
Execution Outline:
1.1 SQL Injection
2.2. Information Leakage in Debugging Mode
3.3 Use of SECRET_KEY
4.4. Path Traversal
## Flask Framework Vulnerabilities
- ID: flask-vuln
- Difficulty: intermediate
- Subcategory: Flask
- Tags: flask, python, framework, ssti
- Original Extracted Source: original extracted web-security-wiki source/flask-vuln.md
Description:
Flask framework security vulnerability
Prerequisites:
- Use the Flask framework
- Vulnerable configuration exists
Execution Outline:
1.1 SSTI template injection
2. 2. Use of SECRET_KEY
3.3 RCE Debugging Mode
4.4. Bypassing the PIN code
## WebLogic XMLDecoder
- ID: weblogic-xmldecoder
- Difficulty: intermediate
- Subcategory: WebLogic
- Tags: weblogic, xmldecoder, rce
- Original Extracted Source: original extracted web-security-wiki source/weblogic-xmldecoder.md
Description:
Achieving remote code execution by exploiting the XMLDecoder deserialization vulnerability in WebLogic Server (CVE-2017-10271/CVE-2017-3506)
Prerequisites:
- Target: Run WebLogic Server
- The /wls-wsat/ or /_async/ path exists.
- The XMLDecoder component is not disabled.
- A vulnerability exists in versions of WebLogic (such as 10.3.6.0 and 12.1.3.0).
Execution Outline:
1. Detect the WebLogic version and path
2. CVE-2017-10271 XMLDecoder RCE
3. CVE-2019-2725 Deserialization RCE
4. Write a Webshell to obtain persistent access

