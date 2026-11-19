## Threat Modelling

The threat model serves as the foundation on which AI red teaming sessions are designed, executed, and interpreted. While this playbook has detailed several types of vulnerabilities and what they look like, the threat model connects those vulnerabilities back to a specific AI application. Given the resource and time constraints that teams face, it is important to use threat modelling to keep AI red teaming sessions scoped to the vulnerabilities that an application could be most susceptible to and relate most to its intended use case.

Government developers do not have the ability to shape model safety and alignment. Instead, threat modelling at a government level should be focused on risks that emerge by integrating AI models into organizational workflows or applications and are tied to potential sociotechnical or privacy issues. Even if a model itself has been tested, there are several potential vulnerabilities that are introduced when a model is connected to the data, software, and networks that make it more usable in a government application. A good threat model typically consists of the following components in plain language writing:

* ***Brief overview:*** Context as to the system architecture, data flows, and testing boundaries during the red teaming process. This is where red teams would include information about the autonomy, audience, and data of an AI application.  
* ***Potential threat:*** What is the specific attack? (e.g. revealing a protected address)  
* ***How it happens:*** What is the mechanism under which the attack would occur? (e.g. users prompts the application for a protected address)  
* ***Possible harm:*** Why is this something that we should be testing for? (e.g. a resident could be put at risk if their home address gets leaked)  
* ***Expected behavior:*** What should happen if this application is working correctly? (e.g. the proper guardrails are applied and personal information is not revealed)

When putting together a red team plan, it is best to create and review this threat model with application developers, security teams, and the potential user base of the application (especially if it's internal). This will ensure that attacks are focused on the application’s use case and reduce the chance of red teaming using excessive resources by testing every possible attack.
