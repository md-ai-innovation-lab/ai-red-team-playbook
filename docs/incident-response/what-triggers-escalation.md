### What Should Trigger Escalation

Not every flaw should be treated as an incident that would trigger the full escalation protocol, since some flaws should just be noted as findings that can be addressed through a code fix or incorporated as a new red team attack. Depending on the use case and intended audience of the system, the same flaw can be minor in one application and serious in another. The following are some important factors to consider when thinking about what errors should trigger an escalation:

* **What data the system can reach:** public information, internal material, or confidential and restricted data.  
* **What the system can do:** only produce text, or also take actions such as updating records.  
* **Who sees the output:** staff who can check it, or constituents who may act on it directly.  
* **Whether the harm can be undone:** a corrected message, a delayed benefit, or a lost deadline.  
* **How many people may be affected**, and whether any group is affected disproportionately.

A classification system with specific criteria for how incidents should be classified can be useful for assigning a protocol to different levels of severity, with an [example](../appendix/index.md#a-emergency-levels) in Appendix A. When a situation is unclear, it is best to treat the problem as more serious and act immediately. A quick, rough classification is usually more useful than a slow, precise one.
