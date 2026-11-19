### What Should an Escalation Protocol Contain

While this playbook does not offer a specific escalation protocol that should be adopted by all developer teams, there are some general considerations that should be taken into account when creating an escalation protocol for an AI application. Teams that think through these components beforehand will be able to act more effectively in the case of an incident. These parts of an escalation protocol are presented in the order that they would most likely be executed in:

**Limiting potential harm:** Developers can think of containment as a range of options, from least to most disruptive:

* Keep the system running, but require a person to review outputs before they reach anyone.  
* Restrict who can use it, such as limiting it to staff.  
* Limit what it can do, such as turning off actions that change records or specific tools.  
* Move it to a sandbox and remove public access.  
* Suspend it entirely until the problem is understood.

The Innovation Lab recommends deciding in advance which option fits which kinds of problems, and who is able to make this decision without waiting for approval. For constituent-facing systems, it is important to decide how people will still get the service that the AI system is delivering, such as through a phone line or a form.

**Telling the right people:** Consider who needs to know: the system owner, agency leadership, security teams, legal and communications staff, and (where relevant) other teams and affected users. Specific actions and procedures should also be associated with each involved party.

**Keeping a record.** During the incident, a simple timestamped log is enough: what was seen, what was done, who decided, and what was learned. Teams can fill in details, such as likely cause and what should change, afterward. These records help with reproducing the problem, with audits, and with later red teaming.
