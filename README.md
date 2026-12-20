# NO CAPTURE Software Licenses

Version 0.6 is a discussion draft for general-purpose code repositories. Choose one of five source-sharing tiers and one of two exclusion modes. **Entity-only** applies Schedule A and the prohibition on knowing pass-through. **Entity + System** also applies Schedule C to knowing processing with specifically identified AI systems. Each combination has its own `LicenseRef-` identifier.

| Tier | Entity-only | Entity + System | Source obligation | Structural reference |
| --- | --- | --- | --- | --- |
| Permissive | [Permissive](LICENSE-NCAP-Permissive.md) | [Permissive-System](LICENSE-NCAP-Permissive-System.md) | Allows closed-source distribution. Preserve the license, notices, and applicable schedules. | [MIT](https://opensource.org/license/mit) |
| File | [File](LICENSE-NCAP-File.md) | [File-System](LICENSE-NCAP-File-System.md) | Share covered files when distributing them or their binaries. | [MPL 2.0](https://www.mozilla.org/en-US/MPL/2.0/) |
| Component | [Component](LICENSE-NCAP-Component.md) | [Component-System](LICENSE-NCAP-Component-System.md) | Share distributed modifications of the component. Shipping it in a combined application requires allowing replacement. | [LGPLv3](https://opensource.org/license/lgpl-3-0) |
| Program | [Program](LICENSE-NCAP-Program.md) | [Program-System](LICENSE-NCAP-Program-System.md) | Share the corresponding source when distributing an integrated program. | [GPLv3](https://opensource.org/license/gpl-3-0) |
| Network | [Network](LICENSE-NCAP-Network.md) | [Network-System](LICENSE-NCAP-Network-System.md) | Also offer eligible remote users the source of the modified version they interact with. | [AGPLv3](https://opensource.org/license/agpl-3.0) |

## Who the exclusion covers

[MITNC](https://github.com/the-shop/mitnc/blob/main/LICENSE) is the reference for withholding a license from a specified operator, prohibiting knowing pass-through, and permitting public distribution. Each NCAP draft includes those mechanisms in a shared clause. An AI platform operator qualifies for listing when it has significant control over access to AI services or AI-assisted research and materially restricts a category of independent external research or evaluation while retaining comparable capabilities for its corporate group.

Schedule A lists the legal entities excluded for that release. The rule also covers controlled affiliates and people acting on their behalf in connection with the relevant conduct. The standard schedule lists Anthropic, PBC based on its published scale and announced research policy. Revisions apply only to releases that adopt them. Merely meeting the stated criteria does not automatically amend an existing schedule. See the [structured schedule](Schedule-A.json) and [listing and appeals process](GOVERNANCE.md).

[Schedule C](Schedule-C.json) applies only in the Entity + System mode. The draft lists Anthropic's entire officially released Claude model family through December 20, 2026, plus separate entries for Claude Code, Claude Agent SDK and the first-party Messages API. A listed system remains covered when it participates via a different provider, model, harness, or local deployment. Unlisted derivatives and independent protocol implementations are outside that listing. Installation without processing, routing without knowledge, lawful statutory exceptions and separately authorized acts are addressed in Sections 3.5 and 3.6.

A maintainer can publish a repository or package without screening every downloader. The public listing gives an excluded operator no rights under NCAP. A maintainer or other recipient must not knowingly send licensed code to an excluded operator for processing.

## Using the drafts

Choose one complete text after reviewing it for your project. Identify the copyright holders, place the text in `LICENSE`, and ship the attached Schedule A and, for Entity + System, Schedule C with each release. Use Schedule B to identify components as appropriate. The [publishing guide](TDM.md) covers GitHub, release metadata, and optional text and data mining signals. Consult the [compatibility guide](COMPATIBILITY.md) before integrating third-party code and the [contribution guide](CONTRIBUTING.md) before changing terms for contributed code.

These are source-available license drafts. Their party-based exclusions do not meet [Section 5 of the Open Source Definition](https://opensource.org/osd#5-no-discrimination-against-persons-or-groups). An earlier valid license and any applicable statutory exceptions continue to operate under their own terms. These drafts have not received jurisdiction-specific legal review.

The [license texts themselves are available under CC0](TEMPLATE-LICENSE.md).

The ten texts are generated from the [shared template](templates/LICENSE.md), [tier clauses](templates/reciprocity/), and schema-validated schedules. The [contribution guide](CONTRIBUTING.md) describes generation and release checks. The [review scenarios](tests/license-scenarios/) record intended outcomes for specific assumptions.

The planned v0.7 work is to expand the review cases, revisit compatibility and align terminology. A release candidate would freeze the core terms for public comment. A formal v1.0 release would follow professional legal review.
