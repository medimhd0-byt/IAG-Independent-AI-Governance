# Signed Constitutional Checkpoints

## What this workflow provides

The `Signed constitutional checkpoints` workflow runs on pushes to `main`, monthly, and manually. It creates a SHA-256 manifest for tracked repository files, creates a checksum for that manifest, and uses GitHub Artifact Attestations to attach verifiable build provenance to the manifest.

The attestation uses GitHub Actions OIDC identity and the `attestations: write` permission. It is not a long-lived private signing key stored in repository secrets.

## Verification

After a successful workflow run, download the artifact named `signed-constitutional-checkpoint-<commit-sha>`. With a recent GitHub CLI:

```bash
gh attestation verify checkpoint-manifest.json --repo medimhd0-byt/IAG-Independent-AI-Governance
sha256sum -c checkpoint-manifest.sha256
```

The attestation verifies the GitHub workflow provenance for the subject. The checksum detects changes to the downloaded manifest. Keep the artifact and verification output outside the repository if an independent evidence copy is required.

## Critical limitations

- The artifact is currently retained by GitHub for 90 days; it is not a permanent archive.
- This is not an independently administered mirror. The repository owner and GitHub remain trust dependencies.
- A repository administrator able to alter workflows and repository settings remains a privileged actor. Branch protection and independent review are still required.
- The manifest covers tracked files in the checked-out commit. It does not prove that a deployed service runs those exact files.
- It does not prove constitutional compliance, legal validity, or that no records were omitted before the checkpoint.
- No real-world decision may rely on this workflow as a substitute for human review, appeal, or independent audit.

## Required next hardening

1. Enable branch protection on `main`: pull requests, at least one approval, required CI checks, up-to-date branches, conversation resolution, and blocked force pushes/deletions.
2. Configure a second independently controlled destination for checkpoint digests and attestation receipts (for example, a separate organization/account with separate administrators and retention controls).
3. Periodically verify attestations from an independent machine and publish verification receipts.
4. Conduct an external security review of workflow permissions, third-party actions, key custody, and recovery procedures.

This is an assurance prototype, not proof against a fully compromised GitHub account or platform.
