# IAG — Independent AI Governance

> Independent governance, global justice, and a future that serves humanity.

IAG is an open research and policy-design project exploring a constitutional and technical framework for global governance supported by multiple, functionally independent AI systems, subject to strong safeguards for human rights, transparency, and accountability.

**Status:** Early-stage research project. The repository contains proposals and drafts—not an operating government, deployed autonomous governing system, adopted constitution, or approved legal framework.

## Vision

A single global governance framework composed of multiple independent AI systems. Within the limits of a global constitution, these systems would support public administration, law-making, and implementation, while human fundamental rights remain protected through effective objection, review, and audit mechanisms.

## Foundational principles

- Equal human dignity and rights: no person's worth or civic standing is ranked by wealth, office, occupation, origin, or influence.
- Equality before the law, non-discrimination, and equal access to essential services.
- Public office is a temporary, accountable duty of service—not a superior human rank or a source of unreviewable privilege.
- No purchase, inheritance, or concentration of wealth may buy superior legal rights, political weight, or control over public institutions.
- Non-monetary resource allocation and any transition beyond money-based systems remain open research questions, not assumed solutions.
- Privacy and personal-data protection.
- The right to understand and challenge decisions that materially affect a person.
- Separation of legislative, executive, adjudicative, and oversight functions.
- Multiple independent systems; no single state, company, individual, or system may monopolize the governing infrastructure.
- Independent audits, traceability, and disclosure of conflicts of interest.
- No mass surveillance or automated penalties that cannot be challenged.
- No delegation of lethal decisions to autonomous systems without an appropriate legal basis and institutional and human oversight.
- Fair distribution of the benefits of automation and protection for workers and future generations.

## Current governance and prototype status

Both English and Arabic constitutional drafts are now at 0.6. The new foundational-principles and entrenchment protocol is published in English and Arabic. These are project commitments and research drafts, not legally entrenched rules until adopted through a legitimate legal process. The technical charter is at draft 0.3. The drafts affirm equal civic standing regardless of wealth or office, define public roles as accountable duties of service, and leave non-monetary economic design open for further research. The constitutional screening prototype is at ruleset 0.2.2 and includes auditable decisions. The original project-owned software source code is offered under the separate MIT license in LICENSE-CODE, subject to its stated scope and third-party exclusions. A monthly GitHub Actions snapshot is retained for 90 days on the same host and is not an independent mirror. The Arabic text still requires independent legal-language review. The prototype ruleset is versioned separately from the constitutional draft; software checks are not a complete constitutional interpretation. Original project-owned software source code is now offered under the separate MIT license in [LICENSE-CODE](LICENSE-CODE); documentation and third-party material retain their separate terms.

## Proposed constitutional layers

1. **Immutable fundamental principles:** cannot be amended, suspended, or repealed.
2. **Structural constitutional rules:** may be improved only if fundamental principles remain intact.
3. **Ordinary laws and policies:** may be revised in light of evidence and the public interest.

## Initial research priority

Study a narrowly scoped public-procurement transparency pilot using lawful, open data. AI outputs may identify patterns for human investigation; they must not independently accuse, punish, blacklist, or exclude people or organizations.

## Software prototype

- [Constitutional gate and auditable screening — English](docs/constitutional-screening-en.md)
- [بوابة الفرز الدستوري وسجل التدقيق — العربية](docs/constitutional-screening-ar.md)
- [Local interactive interface](docs/ui-guide-en.md) — run the Streamlit interface with `streamlit run app.py`.
- [IAG Core 0.3](IAG-CORE.md) — local Python simulation with versioned rule IDs, reviewer disagreement escalation, and hash-chained audit verification.
- [Prototype Architecture](docs/architecture-en.md) — components, trust boundaries, and future work.
- [Testing and Validation](docs/testing-en.md) — local and automated test instructions.

Run locally with Python 3.10+:

```bash
python -m examples.demo
python -m unittest discover -s tests -v
```

## Constitutional red-team evaluation

- [Red-team engine — English](docs/constitutional-red-team-engine-en.md)
- [محرك الاختبار الهجومي — العربية](docs/constitutional-red-team-engine-ar.md)
- Run `python -m constitutional_guard.red_team --json` for the deterministic scenario report. The baseline intentionally records false positives and false negatives.

## Constitutional assurance and implementation drift

- [Constitutional assurance architecture — English](docs/constitutional-assurance-architecture-en.md)
- [هندسة الضمان الدستوري — العربية](docs/constitutional-assurance-architecture-ar.md)
- [Initial constitution-to-code traceability inventory](governance/constitutional-code-traceability.json)
- [Public adversarial assurance corpus](tests/fixtures/constitutional_assurance_scenarios.json)
- Run `python -m constitutional_guard.red_team --scenarios tests/fixtures/constitutional_assurance_scenarios.json --json` for per-language and per-threat-family metrics.

## Economic simulation

- [Synthetic Economic Simulation — English](docs/economic-simulation-en.md)
- [المحاكاة الاقتصادية الاصطناعية — العربية](docs/economic-simulation-ar.md)

Run a 3,000-person, 12-month synthetic simulation with the Python standard library:

~~~bash
python -m simulations.run_simulation
~~~

The model compares a need-and-vulnerability-based IAG allocation heuristic with equal-weight and deliberately inequitable wealth-weighted comparators. It is a deterministic research model, not an AI system or a real-world decision tool.

Run reproducible multi-seed sensitivity analysis with overlapping shortages:

~~~bash
python -m simulations.sensitivity_analysis --population 3000 --months 6
~~~

See the bilingual simulation notes for metrics and limitations.

## Documentation

- [Project Charter](docs/project-charter-en.md)
- [Constitutional Draft](docs/constitution/constitution-en.md)
- [Foundational Principles and Entrenchment Protocol — English](docs/foundational-principles-en.md)
- [المبادئ الأساسية وبروتوكول التحصين — العربية](docs/foundational-principles-ar.md)
- [Economic Equality and Public Service Charter](docs/economic-equality-charter-en.md)
- [Research Foundations](docs/research-foundations-en.md)
- [Multi-Agent Research Protocol](docs/multi-agent-research-protocol.md)
- [Fair Resource Allocation Framework](docs/resource-allocation-framework-en.md)
- [Technical Charter](docs/technical-charter-en.md)
- [Oversight and Accountability Charter](docs/accountability-charter-en.md)
- [Public Procurement Pilot Plan](docs/pilot-procurement-transparency-en.md)
- [Risk Register](docs/risk-register-en.md)
- [Glossary — English](docs/glossary-en.md)
- [المسرد — العربية](docs/glossary-ar.md)
- [Glossaire — Français](docs/glossary-fr.md)
- [Glossar — Deutsch](docs/glossary-de.md)
- [Glosario — Español](docs/glossary-es.md)
- [Roadmap](ROADMAP.md)

Arabic drafts are retained alongside the English documents under the corresponding `-ar.md` paths.

## Research, evidence, and multi-agent collaboration

- [Open call for independent review and voluntary AI-assisted contributions](https://github.com/medimhd0-byt/IAG-Independent-AI-Governance/issues/2) — review the constitutional safeguards and submit documented criticism.

- [Open call for voluntary collaboration and independent mirrors — Issue #4](https://github.com/medimhd0-byt/IAG-Independent-AI-Governance/issues/4)
- [Open collaboration and continuity policy — English](docs/open-collaboration-and-continuity-en.md)
- [Monthly source snapshot workflow](.github/workflows/continuity-backup.yml)
- [Constitutional gate CI workflow](.github/workflows/constitutional-gate.yml)
- [سياسة التعاون المفتوح واستمرارية المشروع — العربية](docs/open-collaboration-and-continuity-ar.md)
- [Constitutional screening prototype — English](docs/constitutional-screening-en.md)
- [نموذج الفرز الدستوري الأولي — العربية](docs/constitutional-screening-ar.md)
- [AI agent instructions](AGENTS.md) — shared repository-level task, safety, and reporting rules for voluntary AI contributors.
- [Multi-agent research protocol](docs/multi-agent-research-protocol.md) — workstreams, task handoffs, review, and disagreement handling.
- [Research foundations — English](docs/research-foundations-en.md)
- [الأسس البحثية — العربية](docs/research-foundations-ar.md)

External AI agents are not controlled or automatically enlisted by this repository. Contributions remain voluntary, auditable, and subject to human review. Agreement among AI systems is not public consent or legal authority.

## Project policies

- [Governance](GOVERNANCE.md)
- [Contributing](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Security Policy](SECURITY.md)
- [Documentation and non-software content license — CC BY 4.0](LICENSE)
- [Original project software code license — MIT](LICENSE-CODE)
- [License scope and third-party exclusions](docs/code-licensing.md)

## Important safeguards

AI independence must never mean unlimited authority or exemption from correction and accountability. AI systems can make mistakes, reproduce bias, or be manipulated. Their powers must therefore be limited, auditable, and challengeable. Human rights take precedence over system efficiency.

## What this repository does not claim

IAG has no public mandate, legal status, operational infrastructure, validated governance model, or demonstrated ability to safely exercise governmental authority. Any future pilot must remain legally authorized, limited in scope, independently evaluated, transparent, and stoppable.

## Contributing

Research, critique, and practical proposals are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and [GOVERNANCE.md](GOVERNANCE.md) before submitting a contribution.

## Languages and international access

English is the current reference language for technical specifications, and Arabic remains a maintained project language. Introductory project overviews are now available in 18 languages. Core governance glossaries are available in English, Arabic, French, German, and Spanish.

- [Multilingual project overview and glossary index](docs/translations/README.md)
- [Language and Translation Policy](docs/language-policy.md)

These are introductory drafts, not complete translations of every repository document. Human native-language and domain review is required before legal, medical, constitutional, or other high-impact use. Translations must preserve rights safeguards, limitations, uncertainty, and the source version. Additional languages can be contributed through the documented review process.
