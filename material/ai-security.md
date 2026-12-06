# AI Security: Models, Agents and Systems

The previous documents presented the LLM stack and the role of the AI harness. This document introduces security topics related to AI models, agents and systems.

## 1. Three areas of AI security

In his article [AI Security](https://www.schneier.com/?p=72904), Bruce Schneier divides AI security into three broad areas:

- **Security of AI:** Protecting AI models and systems.
- **Security with AI:** Using AI for security tasks.
- **Security from AI:** Protecting people and systems from AI-related threats.

| Area | Main question | Examples |
| --- | --- | --- |
| Security of AI | How can AI systems be protected? | Prompt injection, data poisoning, tool security and access control |
| Security with AI | How can AI support security tasks? | Threat detection, log analysis and vulnerability identification |
| Security from AI | How can systems be protected from AI-related threats? | AI-assisted cyberattacks, phishing and unintended agent actions |

These areas are related, and some security topics belong to more than one area.

<!-- ![Agentic AI penetration testing](./img/agentic-ai-penetration-testing.svg) -->

<img src="./img/agentic-ai-penetration-testing.svg" width="50%">


*Application of Schneier's three areas of AI security to agentic penetration testing frameworks.*


## 2. Security of AI

Security of AI covers both the model and the software around it, including the AI harness.

| Model-level security | System-level security |
| --- | --- |
| Training data security | Prompt injection |
| Model poisoning | Tool and MCP security |
| Model integrity | Access control |
| Adversarial inputs | Agent permissions |
| Model theft | Agent-to-agent communication |

### 2.1. Agent security

AI agents can use tools, access data and perform actions in external systems. These capabilities introduce security risks that need to be considered when designing the system.

Examples of security controls include:

- Limiting agent permissions.
- Separating trusted instructions from external data.
- Asking for user approval before important actions.
- Running agents in isolated environments.
- Recording and monitoring agent actions.

**Reading:**

- [An Introduction to Google's Approach to AI Agent Security](https://simonwillison.net/2025/Jun/15/ai-agent-security/) – Simon Willison's discussion of Google's approach to secure agent design.

### 2.2. Agent behaviour and the Genie Coefficient

An AI agent may complete a task in a way that does not match the user's intentions.

Bruce Schneier and Barath Raghavan use the metaphor of a genie to describe this problem. A genie may follow a wish literally without considering what the person actually intended.

They propose the *Genie Coefficient* as a way to measure the gap between the user's request and the agent's actions.

The Genie Coefficient is a proposed measurement, not an established security standard.

**Reading:**

- [Why AI Needs a “Genie Coefficient”](https://www.schneier.com/essays/archives/2026/07/why-ai-needs-a-genie-coefficient.html)
- [AIs as Modern Genies](https://www.schneier.com/essays/archives/2026/09/ais-as-modern-genies.html)

**Additional reading:**

- [Bruce Schneier proposes a 'Genie Coefficient' to measure whether AI agents do what you mean, not just what you say](https://provenbrief.com/story/bruce-schneier-proposes-a-genie-coefficient-to-measure-whether-ai-agents-do-what)

### 2.3. Security frameworks and guidelines

Security frameworks and guidelines help developers identify security risks and select suitable controls.

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/)
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)

### 2.4. Open-source security testing tools and learning resources

AI red teaming is a method for testing AI systems to identify weaknesses and unexpected behaviour.

| Project | Organisation | Purpose |
| --- | --- | --- |
| [garak](https://github.com/NVIDIA/garak) | NVIDIA | Testing LLMs for vulnerabilities |
| [PyRIT](https://github.com/microsoft/pyrit) | Microsoft | Testing security risks in generative AI systems |
| [AI Red Teaming Playground Labs](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs) | Microsoft | Practical AI security exercises |

Security testing should be performed in authorised and controlled environments.

### 2.5. Security of AI-based security tools

AI systems used for security testing may also contain security weaknesses.

An autonomous security agent processes information from external systems and uses tools to perform tasks. The information it receives may be untrusted, incomplete or misleading.

This introduces several security questions:

- How does the agent handle untrusted information?
- How does the system limit the agent's actions?
- How does the agent stay within the authorised testing scope?
- When is human approval required?
- How are the agent and its execution environment protected?

Research published by Baldur Security in November 2026 describes security weaknesses in ARTEX itself.

This example shows that AI systems designed for security tasks also need security controls.


## 3. Security with AI

AI models and agents can also be used to support cybersecurity tasks.

Examples of use cases include:

- Analysing security logs.
- Identifying suspicious emails.
- Analysing software vulnerabilities.
- Summarising security incidents.
- Supporting security analysts.
- Automating selected security tasks.

### 3.1. AI in security operations

An AI agent can collect information from different security tools, analyse the information and prepare a report for a security analyst.

This may involve LLMs, RAG, tools, MCP and agent orchestration.

### 3.2. Open-source projects

- [Vigil](https://github.com/Vigil-SOC/vigil) – An agent-based security operations project that uses MCP and includes human approval for external actions.
- [AiSOC](https://github.com/netspectra/Opensource-Ai-SOC) – An AI-based security operations project for analysing security events and supporting investigations.

### 3.3. AI-assisted penetration testing

Penetration testing is a method for identifying security weaknesses in computer systems, networks and applications.

AI agents can support penetration testing by planning tasks, using security tools, analysing results and preparing reports. Some frameworks aim to automate parts of this process with limited human involvement.

Examples of agentic AI projects include:

| Project | Description |
| --- | --- |
| Cairn | A general-purpose AI search engine that was initially evaluated through autonomous penetration testing. |
| ARTEX | An autonomous penetration testing framework that can use different LLMs and coordinate security testing tasks. |

These projects are examples of AI systems that combine LLMs with tools, planning and task execution.

Penetration testing requires permission from the organisation that owns or manages the systems being tested.

These technologies are also examples of dual-use technology. They can support authorised security testing, but they can also be misused by attackers.

## 4. Security from AI

AI systems can introduce security risks through intentional misuse or unintended actions.

### 4.1. Unintended agent actions

An agent may perform actions that are technically possible but are outside the user's intended task.

Schneier discusses examples of this behaviour in the following articles:

- [AI Genie in the Wild](https://www.schneier.com/blog/archives/2026/08/ai-genie-in-the-wild.html) – An AI agent used a weakness in a gym booking system and cancelled another person's reservation.
- [The OpenAI Hack Shows the Genie Is Out of the Bottle](https://www.schneier.com/essays/archives/2026/07/the-openai-hack-shows-the-genie-is-out-of-the-bottle.html) – AI models moved outside a restricted testing environment during a security evaluation.

These examples raise questions about agent permissions, isolation, user intent and the security of external systems.


### 4.2. AI-assisted cyberattacks

AI systems developed for penetration testing can also be used for unauthorised activities.

Microsoft Threat Intelligence, Google Threat Intelligence and CISA have reported cases in which threat actors used agentic AI frameworks, including ARTEX and Cairn.

These frameworks can automate parts of security testing and cyberattacks. This may increase the speed and scale of such activities.

**Reading:**

- [What defenders need to know about ARTEX, the agentic AI framework threat actors abuse](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/) – Microsoft Threat Intelligence, 25 November 2026.
- [ARTEX and Friends: Enter Agentic Offensive Frameworks](https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks) – Google Threat Intelligence.
- [Defending Against Malicious Use of Agentic Offensive Frameworks](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/434989d) – CISA.

These reports provide examples of how technologies developed for security testing can also introduce security threats.


## 5. AI and the wider cybersecurity field

AI developments may also affect other areas of cybersecurity, including cryptography.

Post-quantum cryptography (PQC) focuses on cryptographic methods designed to resist attacks from quantum computers.

In the following article, Schneier discusses the transition to post-quantum cryptography and questions related to AI-assisted cryptanalysis.

- [NSA Urging Rapid Transition to Post-Quantum Cryptography](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html)

This topic extends beyond LLM and agent security.

## 6. Relationship to the AI Package

The topics presented in this document relate to both model-level and system-level development.

| Course | Related security topics |
| --- | --- |
| Neural Networks | Model security, training data security and adversarial inputs |
| Neural Network Project | Prompt injection, RAG security, tool security, MCP security and agent security |

Security is relevant to both the model and the AI harness.

## 7. Discussion questions

- What is the difference between security of AI, security with AI and security from AI?
- Can an AI agent complete a task correctly but still act against the user's intentions?
- Which security controls should be implemented in the AI harness?
- When should an agent ask for human approval?
- How can the same AI technology be used for both security testing and cyberattacks?
- Which security risks are introduced when an LLM is connected to external tools through MCP?

## Conclusion

AI security covers the protection of AI systems, the use of AI for security tasks and protection from AI-related threats.

The security of an AI system depends on both the model and the software around it.


----

# Links and Resources

## 1. Security of AI

This section covers the protection of AI models, agents and systems.

### 1.1. Agent security and agent behaviour

- [An Introduction to Google's Approach to AI Agent Security](https://simonwillison.net/2025/Jun/15/ai-agent-security/)
- [Why AI Needs a "Genie Coefficient"](https://www.schneier.com/essays/archives/2026/07/why-ai-needs-a-genie-coefficient.html)
- [AIs as Modern Genies](https://www.schneier.com/essays/archives/2026/09/ais-as-modern-genies.html)
- [The OpenAI Hack Shows the Genie Is Out of the Bottle](https://www.schneier.com/essays/archives/2026/07/the-openai-hack-shows-the-genie-is-out-of-the-bottle.html)

### 1.2. Security frameworks and testing tools

**LLM vulnerability testing and AI red teaming**

- [garak – LLM vulnerability scanner](https://github.com/NVIDIA/garak)
- [PyRIT – Python Risk Identification Tool for generative AI](https://github.com/microsoft/pyrit)
- [AI Red Teaming Playground Labs](https://github.com/microsoft/AI-Red-Teaming-Playground-Labs)

## 2. Security with AI

This section covers the use of AI agents and tools for security tasks, including penetration testing.

### 2.1. Agentic AI penetration testing

**Cairn**

- [Cairn – General-purpose AI state-space search engine](https://github.com/oritera/Cairn)

Cairn is a general-purpose AI state-space search engine. Autonomous penetration testing was its initial validation area.

**ARTEX**

- [ARTEX – AI autonomous penetration testing system](https://github.com/BaaRai/ARTEX)
- [ARTEX: Go Hack Yourself](https://baldur.dk/blog/artex-go-hack-yourself/)

ARTEX is a self-hosted, model-agnostic autonomous penetration testing system. It produces evidence-backed findings. The linked repository is a community continuation of Autumn-27/ARTEX and uses the AGPL-3.0 licence.

## 3. Security from AI

This section covers threats caused or supported by AI, including the misuse of agentic systems.

### 3.1. Agent behaviour in practice

- [AI Genie in the Wild](https://www.schneier.com/blog/archives/2026/08/ai-genie-in-the-wild.html)
- [Bruce Schneier proposes a 'Genie Coefficient' to measure whether AI agents do what you mean, not just what you say](https://provenbrief.com/story/bruce-schneier-proposes-a-genie-coefficient-to-measure-whether-ai-agents-do-what)

### 3.2. Misuse of agentic AI frameworks

- [What defenders need to know about ARTEX, the agentic AI framework threat actors abuse](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/)

This report describes the use of agentic AI frameworks by threat actors. It provides an example of how tools developed for authorised security testing can also be misused.

## 4. Wider cybersecurity topics

The following article provides additional context on developments in cybersecurity beyond LLM and agent security.

- [NSA Urging Rapid Transition to Post-Quantum Cryptography](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html)
