---
name: Salesforce is the source of truth
description: Prospect/client data lives in Salesforce — never duplicate, always read-fresh
type: reference
---

Salesforce is the system of record for ACME prospects, clients, and household relationships.

- Never copy data out of Salesforce into local files
- Every meeting note goes back into the Activity timeline within 24 hours
- Standard objects: Account = Household, Contact = Individual, Opportunity = Engagement Stage
- Custom field `Investable_Assets__c` on Account is the source of truth for the $5M minimum check — refresh-read before any pricing conversation
- Reports of record: "Pipeline by Advisor", "Households YTD", "Referral Sources"
