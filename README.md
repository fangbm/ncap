# NO CAPTURE Software Licenses

Version 0.5 is a discussion draft of five software licenses for general-purpose code repositories. All five use the same exclusion rules and prohibit knowing pass-through. The tiers differ in how much source code must be shared and when.

| Draft license | Source obligation | Structural reference |
| --- | --- | --- |
| [NCAP-Permissive](LICENSE-NCAP-Permissive.md) | Allows closed-source distribution. Preserve the license, copyright notices, and exclusion schedule. | [MIT](https://opensource.org/license/mit) |
| [NCAP-File](LICENSE-NCAP-File.md) | Share source files that contain licensed code when distributing those files or binaries built from them. | [MPL 2.0](https://www.mozilla.org/en-US/MPL/2.0/) |
| [NCAP-Component](LICENSE-NCAP-Component.md) | Share the modified component when distributing it. A distributed combined application can remain closed if users can replace the component. Remote clients that ship no component do not trigger relinking. | [LGPLv3](https://opensource.org/license/lgpl-3-0) |
| [NCAP-Program](LICENSE-NCAP-Program.md) | Share the complete corresponding source when distributing an integrated program based on the original. | [GPLv3](https://opensource.org/license/gpl-3-0) |
| [NCAP-Network](LICENSE-NCAP-Network.md) | Also offer eligible remote users the corresponding source of the modified version they interact with, even without distributing copies. | [AGPLv3](https://opensource.org/license/agpl-3.0) |

## Who the exclusion covers

[MITNC](https://github.com/the-shop/mitnc/blob/main/LICENSE) is the reference for withholding a license from a specified operator, prohibiting knowing pass-through, and permitting public distribution. Each NCAP draft includes those mechanisms in a shared clause. An AI platform operator qualifies for listing when it has significant control over access to AI services or AI-assisted research and materially restricts a category of independent external research or evaluation while retaining comparable capabilities for its corporate group.

Schedule A lists the legal entities excluded for that release. The rule also covers controlled affiliates and people acting on their behalf in connection with the relevant conduct. The standard schedule lists Anthropic, PBC based on its published scale and announced research policy. Revisions apply only to releases that adopt them. Merely meeting the stated criteria does not automatically amend an existing schedule. See the [structured schedule](Schedule-A.json) and [listing and appeals process](GOVERNANCE.md).

A maintainer can publish a repository or package without screening every downloader. The public listing gives an excluded operator no rights under NCAP. A maintainer or other recipient must not knowingly send licensed code to an excluded operator for processing.

## Using the drafts

Choose one complete text after reviewing it for your project. Identify the copyright holders, place the text in `LICENSE`, and ship the corresponding Schedule A with each release. The component, program, and network drafts can identify component boundaries by path and build target in Schedule B. The [publishing guide](TDM.md) covers GitHub, release metadata, and optional text and data mining signals. Consult the [compatibility guide](COMPATIBILITY.md) before integrating third-party code and the [contribution guide](CONTRIBUTING.md) before changing the terms for contributed code.

These are source-available license drafts. Their party-based exclusions do not meet [Section 5 of the Open Source Definition](https://opensource.org/osd#5-no-discrimination-against-persons-or-groups). An earlier valid license and any applicable statutory exceptions continue to operate under their own terms. These drafts have not received jurisdiction-specific legal review.

The [license texts themselves are available under CC0](TEMPLATE-LICENSE.md).

The five Markdown texts are generated from the [shared template](templates/LICENSE.md), [tier clauses](templates/reciprocity/) and [versioned schedule](Schedule-A.json). The [contribution guide](CONTRIBUTING.md) describes the generation and release checks.
