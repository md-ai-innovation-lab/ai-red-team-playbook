### Depth of Post-Deployment Testing

While this table discusses how red teaming setup varies from pre-deployment to post, it is also important to understand the depth of testing that is useful when an application changes. Retesting provides more evidence that AI systems are working as intended and gives an opportunity to course correct if necessary, but performing a full red team for every change to an application is burdensome and not recommended. Finding a middle ground requires determining when it is fitting to conduct lightweight, manual probing vs. a full red team of an AI application.

**Lightweight manual probing:** a person spending a short, bounded amount of time checking that a live system still behaves as it did (using the isolated test copy). They send a handful of prompts, usually ones already known to matter.

**Full red teaming:** the full planned process as detailed in this playbook, starting with an updated threat model and creating attacks that focus more specifically on discovering new potential failures from an application.

While the specific procedure varies by an application’s use case and architecture, the following questions can help the red teamer determine the appropriate depth of testing:

**Lightweight manual probing is enough when:**

* Did only something routine change, such as a prompt tweak, a re-indexed policy document, or a minor model point release?  
* Are you checking known failure modes (a previously fixed jailbreak, a statute number, a counterfactual name swap) rather than looking for new ones?  
* Are you adding a new source of data (website, PDF) that is similar to existing information that the application pulls from?  
* Is the system read-only, with a human reviewing outputs?

**Escalate to full red teaming when:**

* Did capabilities or permissions change (write access, new tools, model-family switch)?  
* Are you trying to discover unknown failure paths, such as multi-turn attacks or poisoned documents, rather than confirm known ones?  
* Is the application now processing different types of data (especially granting access to sensitive PII)?  
* Has an incident or a cluster of feedback flags suggested a pattern the manual probes cannot explain?  
* Does this change meaningfully alter the threat model of this application (e.g. introducing a new potential vulnerability class)?
