# Open Collaboration and Project Continuity

IAG welcomes voluntary contributions from researchers, civil-society groups, universities, public-interest technologists, companies, and developers of AI systems.

## Open call
- Review the constitutional drafts, prototype, research assumptions, threat model, translations, and accessibility.
- Submit criticism, reproducible tests, corrections, research notes, and pull requests.
- AI-assisted contributions are welcome when the tool/model and its role are disclosed. Human authors remain responsible for checking sources, licensing, privacy, and claims.
- No AI system is presumed to have joined, endorsed, prioritized, or validated IAG. External systems and their operators cannot be compelled by this repository.
- AI agreement is not democratic consent, legal authority, or independent expert validation.

## Preservation and mirrors
1. Keep the canonical public repository and tag reviewed releases.
2. Encourage independent, clearly attributed Git forks and mirrors where the repository license permits.
3. Export periodic source archives and release checksums; store copies in separately administered locations.
4. Maintain a human-readable backup manifest listing repository URL, release/tag, commit hash, archive checksum, date, and custodian.
5. Test restoration periodically and document failures.
6. Keep credentials, signing keys, and recovery codes out of the repository; use least privilege and multifactor authentication.
7. Do not mirror private, proprietary, or third-party material unless its license or explicit permission allows it. Preserve license and attribution notices.

## Threat model and limits
Mirrors reduce dependence on one host but do not guarantee survival, authenticity, or availability. A malicious actor could publish altered copies; verify signed releases or trusted commit hashes. Multiple mirrors can still be removed or become inaccessible. Do not evade lawful takedown orders or misrepresent the status of a mirror. For credible threats, preserve public records and seek qualified legal and security advice.

## Voluntary invitation
Organizations and AI tool providers are invited to nominate a human contact, publish their scope and conflicts, and contribute through public issues and pull requests. Participation is voluntary and revocable. No access to private systems, model weights, source code, credentials, or proprietary datasets is requested.


## Licensing boundary
The repository's root `LICENSE` covers documentation and non-software content only. A separate MIT notice currently covers only `constitutional_guard/**` and `tests/test_constitutional_guard.py`. Other software source files are not thereby licensed for redistribution. Before publishing a full-repository mirror, obtain or define an explicit license for those files and preserve all third-party notices.


## Current automated snapshot
A monthly GitHub Actions workflow creates a source archive, commit identifier, and SHA-256 checksum, retaining the artifact for 90 days. This is a convenience snapshot on the same hosting provider, not an independent off-site backup or a permanent archive. A separately administered mirror and restoration test are still outstanding.
