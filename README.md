# Cyber-Security-P1


# CTI quality criteria scoring

## 1. Completeness of each CTI product (article)
is the expected information there? boolean
* Publication date present? 1
* Threat actor present? 1
* Sector / country present? 1
* Malware family present? 1
* Tool present? 1
* Mitre attack present? 1
* References present? 1
* Depth word amount >= 400 words? 1

## 2. Timeliness 
currentDate - publicationDate = output in days
Normalize to 0-1 scale

## 3. Reliability
Reliability is hardcoded and means that trusted sources are more reliable than untrusted sources, such as the big CTI vendors has 1.0 while e.g. hackernews that refers to other sources has 0.6 and blogs by a single person has 0.2:
* Talos CTI 1.0
* DFIR report 1.0
* Google threat analysis group (GTIG) 1.0

* Hackernews 0.6 (not included in our data pull)
* Blog by a single person: 0.2 (not included in our data pull)

## 4. Interoperability
Interoperability is how easy the cti is to consume by other systems.
E.g. STIX, MISP, json is easy to consume, so they get 1.0.
E.g. CTI product reports in html is hard to consume, so they get 0.4.
* Note: CTI product reports could get different scores based on if there are consumeable IOC's in the report appending, external link to github etc.

## 5. Actionability
Actionability is how easy the cti is to act on.
* Indicator of compromise (IOC) present? 1
* Mitre attack TTP present? 1
* CVE present? 1
* threat actor present? 1
* service present? 1

## Streamlit 

### Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Run

```bash
streamlit run app.py
```

Then open http://localhost:8501.


## 10 latest CTI products selected per 06-12-2026

Talos CTI
https://blog.talosintelligence.com/the-good-chocolate/
{"Most relevant role": "CTI Analyst, CISO, SOC Analyst}
reconnaissance, vulnerability exploitation, attack infrastructure, and defensive recommendations

https://blog.talosintelligence.com/countering-ai-with-ai-reconstructing-uat-10147s-observed-operational-attack-chain/
{"Most relevant roles": ["CTI Analyst", "DFIR, "Soc Analyst", "Penetration Tester"]}
forensic investigation. The central focus is reconstructing a threat actor's operational attack chain using forensic evidence and AI-assisted analysis

https://blog.talosintelligence.com/the-times-they-are-a-changing-a-look-at-evolving-third-party-testing-in-the-agentic-ai-era/
{"roles": ["CISO", "SOC-analyst"]}
?? CISO is probably fine...

https://blog.talosintelligence.com/oh-is-it-thanksgiving-i-hadnt-noticed/
{"roles": ["Communications team, CISO"]}
Newsletter like, Communicating cybersec info

https://blog.talosintelligence.com/the-gr"eat-escape-tradecraft-insights-from-an-agentic-swarm/
{"roles": ["CTI Analyst", "Soc Analyst", "Pen-tester"]}
Very analytical.

https://blog.talosintelligence.com/securing-grandmas-groceries-with-pierre-cadieux/
{"roles": [CISO] [Communication-team]}

https://blog.talosintelligence.com/the-internet-needs-a-nap-and-you-do-too/
{"roles": ["CISO", "CTI Analyst", "SOC", "DFIR"?]}
Very informative, but also fairly technical.

https://blog.talosintelligence.com/the-challenge-of-defending-against-bulletproof-dead-drops-on-public-blockchains/
{"roles": ["CTI Analyst", "Soc Analyst", "DFIR"]}

https://blog.talosintelligence.com/uat-12643-suspected-north-korea-aligned-actor-blends-blockchain-resilience-with-targeted-infostealing/
{"roles": ["CTI Analyst", "DFIR", "Soc Analyst", "Pen-tester"]}

https://blog.talosintelligence.com/java4shell/
{"roles": ["Soc Analyst", "Penetration Tester", "CISO", "CTI-analyst"]}

DFIR Report
https://thedfirreport.com/2026/08/24/bengalseo-part-1-anatomy-of-the-operation/
{"roles": ["CTI Analyst", "Soc Analyst", DFIR]}


https://thedfirreport.com/2026/06/29/from-bing-search-to-ransomware-bumblebee-and-adaptixc2-deliver-akira-3/
{"roles": ["CTI Analyst", "DFIR", "Soc Analyst"]}

https://thedfirreport.com/2026/05/11/flash-alert-etherrat-and-tuktuk-c2-end-in-the-gentleman-ransomware/
{"roles": ["CTI Analyst", "DFIR", "Soc Analyst"]}

https://thedfirreport.com/2026/04/22/bissa-scanner-exposed-ai-assisted-mass-exploitation-and-credential-harvesting/
{"roles": ["CISO", "CTI Analyst", "Soc Analyst" "Penetration Tester" "DFIR"]}
CISO based on the scale of the attacks

https://thedfirreport.com/2026/02/23/apache-activemq-exploit"-leads-to-lockbit-ransomware/
{"roles": [ "DFIR", "Soc Analyst" "Pen-tester", "CTI-analyst"]}

https://thedfirreport.com/2025/12/17/cats-got-your-files-lynx-ransomware/
{"roles": ["CTI Analyst", "DFIR", "Soc Analyst", "Pen-tester"]}


https://thedfirreport.com/2025/09/29/from-a-single-click-how-lunar-spider-enabled-a-near-two-month-intrusion/
{"roles": ["CTI Analyst", "DFIR", "Soc Analyst", "Pen-tester"]}

https://thedfirreport.com/2025/09/08/blurring-the-lines-intrusion-shows-connection-with-three-major-ransomware-gangs/
{"roles": ["CTI Analyst", "DFIR", "Soc Analyst", "Pen-tester"]}

https://thedfirreport.com/2025/08/05/from-bing-search-to-ransomware-bumblebee-and-adaptixc2-deliver-akira-2/
{"roles": ["CTI Analyst", "DFIR", "Soc Analyst"]}

https://thedfirreport.com/2025/07/14/kongtuke-filefix-leads-to-new-interlock-rat-variant/
{"roles": ["CTI Analyst", "DFIR", "Soc Analyst"]}

Google Threat Intelligence Group
https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-vsphere/
{"roles": ["CTI Analyst", "DFIR", "Soc Analyst" "CISO" or "Pen-tester"]}

https://cloud.google.com/blog/topics/threat-intelligence/cold-relic-a-case-study-in-impersonation-and-compromise/
{"roles": ["CTI Analyst", "DFIR", "Soc Analyst" "CISO", "Communications Team"]}

https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold/
{"roles": ["CISO", "CTI Analyst", SOC analyst, "DFIR"]}

https://cloud.google.com/blog/topics/threat-intelligence/llmjacking-monetizing-compromised-cloud-models/
{"roles": ["CISO", "CTI Analyst", "Soc Analyst", "Pen-test"]}

https://cloud.google.com/blog/topics/threat-intelligence/shutting-the-door-on-the-xcpe-botnet/
{"roles": ["CTI Analyst", "Soc Analyst", "Communication Team"]}

https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks/
{"roles": ["CISO", "CTI Analyst", "Soc Analyst", "Penetration Tester", "DFIR"]}

https://cloud.google.com/blog/topics/threat-intelligence/armory-castle-exploits-beyondtrust/
{"roles": ["CISO", "CTI Analyst", "DFIR", "Soc Analyst", "Penetration Tester"]}

https://cloud.google.com/blog/topics/threat-intelligence/investigating-ephemeral-supply-chain-tampering/
{"roles": ["CISO", "CTI Analyst", "DFIR", "Soc Analyst"]}

https://cloud.google.com/blog/topics/threat-intelligence/vulnerability-discovery-and-exploitation-trends-in-the-ai-era/
{"roles": ["CISO", "CTI Analyst", "Penetration Tester"]}

https://cloud.google.com/blog/topics/threat-intelligence/defending-against-active-exploitation-of-citrix-netscaler-adc-and-gateway-appliances/
{"roles": ["CISO", "CTI Analyst", "DFIR", "Soc Analyst", "Penetration Tester", "Communication Team"]}


## Validatin articles per 11-12-2026

Includes the 15 RSS feed articles that were not in the labeled test dataset.

### Talos CTI 5 articles
1. https://blog.talosintelligence.com/microsoft-oob-cve-2026-105519/ (2026-12-11)
{"roles": ["Soc Analyst", "CTI Analyst"]}
2. https://blog.talosintelligence.com/planning-for-the-holidays-and-your-next-cybersecurity-event/ (2026-12-10)
{"roles": ["CISO", "Communication Team"]}
3. https://blog.talosintelligence.com/cve-2026-142748-nemesiis-exploitation/ (2026-12-10)
{"roles": ["Soc Analyst", "Penetration Tester"]}
4. https://blog.talosintelligence.com/microsoft-patch-tuesday-for-december-2026/ (2026-12-08)
{"roles": ["Soc Analyst", "CTI Analyst", "Penetration Tester"]}
5. https://blog.talosintelligence.com/artex-and-beyond/ (2026-11-13)
{"roles": ["CISO", "DFIR", "CTI Analyst", "Soc Analyst"]}

### Google Threat Intelligence Group 10 articles
6. https://cloud.google.com/blog/topics/threat-intelligence/from-edge-appliances-to-fileless-windows-residency-plume-castle-deploys-flashhill-bootkit-and-coldstart-memory-only-framework/ (2026-12-10)
{"roles": ["DFIR", "Soc Analyst", "Penetration Tester", "CTI Analyst"]}
7. https://cloud.google.com/blog/topics/threat-intelligence/shinyhunters-renewed-mass-exploitation-campaign-targeting-oracle-peoplesoft/ (2026-09-25)
{"roles": ["Soc Analyst", "DFIR", "Penetration Tester", "CTI Analyst"]}
8. https://cloud.google.com/blog/topics/threat-intelligence/hardening-code-pipelines-and-ci-cd-infrastructure/ (2026-09-24)
{"roles": ["CISO", "Communication Team", "Soc Analyst"]}
9. https://cloud.google.com/blog/topics/threat-intelligence/from-prompting-to-autonomy-the-evolution-of-adversarial-ai/ (2026-09-08)
{"roles": ["CISO", "Communication Team", "Soc Analyst"]}
10. https://cloud.google.com/blog/topics/threat-intelligence/financially-motivated-threat-actor-breeze-comet-targets-brazil/ (2026-09-01)
{"roles": ["Soc Analyst", "CISO", "CTI Analyst"]}
11. https://cloud.google.com/blog/topics/threat-intelligence/distinct-clusters-target-individuals-of-interest-to-russia/ (2026-08-20)
{"roles": ["CISO", "Communication Team", "DFIR", "CTI Analyst"]}
12. https://cloud.google.com/blog/topics/threat-intelligence/staying-ahead-of-adversarial-ai-through-agentic-source-code-review/ (2026-08-18)
{"roles": ["DFIR", "Soc Analyst", "Penetration Tester"]}
13. https://cloud.google.com/blog/topics/threat-intelligence/unc6671-targets-financial-services-and-enterprise-cloud-environments/ (2026-08-06)
{"roles": ["Communication Team", "Soc Analyst", "CTI Analyst"]}
14. https://cloud.google.com/blog/topics/threat-intelligence/mitigation-guidance-for-supply-chain-compromise/ (2026-07-30)
{"roles": ["Communication Team", "Soc Analyst", "CISO", "CTI Analyst"]}
15. https://cloud.google.com/blog/topics/threat-intelligence/updated-cyber-threat-actor-naming-system/ (2026-07-24)
{"roles": ["CISO", "CTI Analyst"]}
