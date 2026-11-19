### Confirming the Fix

Once an incident has been remediated (through guardrails, software fix, etc.), it is important to determine whether that remediation actually solved the root issue. Developer teams can consider adapting red teaming practices in this playbook to provide evidence that a certain fix was effective:

* **Reproducing the original failure:** In a sandbox environment that mirrors production configuration, use the details in the initial finding to confirm that the incident no longer occurs.  
* **Testing around the fix:** Related inputs, such as different wording, languages, or contexts, may trigger the same problem.  
* **Adding the failure to a permanent set of reusable red teaming attacks:** This can help mitigate the chance that future development on the application will retrigger the incident. This also calls into consideration the depth of retesting required to verify this specific incident.  
* **Updating the threat model:** If the incident revealed a vulnerability that was not accounted for in pre-deployment red teaming, the threat model should be updated with new probes added to post-deployment testing.
