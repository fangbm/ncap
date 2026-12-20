# Schedule A listing, review, and appeals

This process governs changes to the standard NCAP schedule. A rights holder that adopts NCAP selects and attaches its own schedule for each release. The NCAP repository maintains a reference schedule for adopters to review. A decision here does not change any schedule already attached to an adopter's release.

## Who decides

The repository owner or designated maintainers review proposals and record decisions. A maintainer must disclose a material conflict of interest and recuse from deciding that proposal. When multiple eligible maintainers are available, a maintainer other than the author of the proposal should review it before merge. A sole eligible maintainer may decide and must document that fact. If no conflict-free maintainer is available, the existing listing stays in place until a conflict-free reviewer is designated.

## Listing and removal

1. **Open a record.** File a repository issue if the tracker is available to you, or submit the same information through the contact channel published with the distribution. Identify the legal entity, requested action, affected services and policy dates. Include dated, publicly verifiable sources for both the access-control and internal/external capability findings in Section 1, with contrary evidence and any available alternatives. Allegations alone are insufficient.
2. **Invite a response.** For a proposed new listing or materially revised basis, make the nonconfidential proposal available for review and allow at least 14 calendar days for comments. Where contact details are publicly available, notify the affected operator of the proposal and response route. Record whether notice reached the operator. Do not publish private correspondence or personal information without authorization.
3. **Decide and record.** Record the sources, findings for each criterion, responses considered, decision date, reviewer, and intended schedule ID in the proposal record. If either criterion is not supported, decline a proposed listing or remove it from the next schedule. An operator's own policy announcement can support a draft listing. Record whether the policy is announced or in force, distinguish fallback from comparable access, and use the most recent evidence available.
4. **Release a snapshot.** Create a new schedule ID, update the attached schedules and `Schedule-A.json` consistently, and publish them under a new tag or equivalent immutable revision. A listing can be edited in a draft proposal. It takes effect for an adopter when the adopter attaches that schedule to a release. Previously attached schedules remain the record for those releases. Individual rights holders can issue separate permission where appropriate.

## Appeals and periodic review

The affected operator, an adopter, or another party with material evidence can request review or removal. Reference the original listing and supply corrections, subsequent policy changes, or evidence that comparable external access is available. A maintainer who did not make the original decision should review the appeal when one is available. Aim to issue a reasoned decision within 30 calendar days of receiving a complete submission. If more time is needed, record the reason and the next review date. Where a schedule must change, issue a new snapshot rather than editing the old one.

Review every active listing at least every six months and sooner when reliable evidence materially changes. Record the outcome even when a listing is retained. The listing criteria are used for governance decisions. The attached Schedule A determines which legal entities are listed for that release, including when a listed operator later changes policy. Removal applies to a release covered by a valid grant adopting the revised schedule. See the [relicensing guide](CONTRIBUTING.md) for changes involving contributions.

## Initial draft record

`ncap-standard-0.3-draft` carries forward the Anthropic, PBC entry from v0.2. The structured record identifies the primary evidence, the announced status of the cited restriction, and the next planned review. This is the initial reference entry for the discussion draft. The proposal, notice and appeal process above applies to future decisions.
