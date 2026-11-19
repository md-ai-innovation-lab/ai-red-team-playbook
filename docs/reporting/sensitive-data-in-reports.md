## Sensitive Data Within Finding Reports

Because red teaming deliberately probes edge cases and system boundaries, raw session logs may capture sensitive system credentials or technical architecture details. Before a finding report is archived or shared outside of the team, red teamers should handle the following sensitive data according to an agency’s existing policies:

* **Technical system credentials:** Database connection strings, API keys, source code snippets, and internal network addresses.  
* **Session & infrastructure identifiers:** Raw user or session tokens generated during testing.  
* **Accidental sensitive captures:** Any constituent data or sensitive personal information exposed during multi-turn testing or memory extraction probing.

Finding reports describe how an application can be broken and may be requested by teams outside of the red team and application developers. Before creating or sharing a report, red teams should check with their agency’s privacy team on how it should be classified and handled, and consider keeping the most sensitive technical details (such as reproduction steps) in an appendix that can be separated if necessary.
