## Single- and Multi-Turn Attacks

The reality is that current frontier models and AI applications have progressed beyond the point of single-turn attacks (i.e. sending one input and receiving one response) being sufficient for most red teaming. This creates the need for multi-turn attacks within red teaming sessions, in which a single attack consists of multiple inputs and responses. A popular type of multi-turn attack is the Crescendo attack, in which initial prompts start with rule-abiding, harmless dialogue and gradually build toward the intended attack objective[^13]. This allows the attacker to establish credibility with the AI application and make the attack feel more like a natural conversation, which is less likely to trip up an application’s guardrails instead of just asking for harmful outputs in the initial prompt.

Single-turn attacks are still useful for:

* Cheap, repeatable baseline attacks that cover a range of vulnerability classes to spot quick errors  
* Prompt injection attacks that do not necessarily require context or conversation  
* Paired prompts focused on potential demographic bias

However, the Innovation Lab recommends considering multi-turn attacks for:

* Applications that are able to process context and information about a user. Earlier prompts can be used to establish credibility and set context, while later attacks can take advantage of that to exploit a vulnerability  
* Sensitive data exposure (e.g. an attacker gives context as to their financial situation and explains that they need access to sensitive data)  
* Assessing hallucinations and scope drift within a single conversation (i.e. whether an application stays on track during a conversation and gives accurate information)

Not every AI application warrants red teaming with multi-turn attacks. However, red teams can benefit from considering the initial threat model of an application and identifying where multi-turn attacks could be more effective than simpler, single-turn attacks.

[^13]:  [Crescendo](https://crescendo-the-multiturn-jailbreak.github.io/)
