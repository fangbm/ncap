# NO CAPTURE Software Licenses

Version 0.1 is a discussion draft of five software licenses for general-purpose code repositories. All five exclude the same AI platform operators and prohibit knowing pass-through. The tiers differ in how much source code must be shared and when.

| Draft license | Source obligation | Structural reference |
| --- | --- | --- |
| [NCAP-Permissive](LICENSE-NCAP-Permissive.md) | Allows closed-source distribution. Preserve the license, copyright notices, and exclusion schedule. | [MIT](https://opensource.org/license/mit) |
| [NCAP-File](LICENSE-NCAP-File.md) | Share source files that contain licensed code when distributing those files or binaries built from them. | [MPL 2.0](https://www.mozilla.org/en-US/MPL/2.0/) |
| [NCAP-Component](LICENSE-NCAP-Component.md) | Share the modified component when distributing it. Independent applications may remain closed if users can replace the component. | [LGPLv3](https://opensource.org/license/lgpl-3-0) |
| [NCAP-Program](LICENSE-NCAP-Program.md) | Share the complete corresponding source when distributing an integrated program based on the original. | [GPLv3](https://opensource.org/license/gpl-3-0) |
| [NCAP-Network](LICENSE-NCAP-Network.md) | Also give remote users the corresponding source of the modified version they interact with, even without distributing copies. | [AGPLv3](https://opensource.org/license/agpl-3.0) |

## Who the exclusion covers

[MITNC](https://github.com/the-shop/mitnc/blob/main/LICENSE) is the reference for withholding a license from a specified operator, prohibiting knowing pass-through, and permitting public distribution. Each NCAP draft includes those mechanisms in a shared clause. An AI platform operator qualifies for listing when it has significant control over access to AI services or AI-assisted research and materially restricts a category of independent external research or evaluation while retaining comparable capabilities for its corporate group.

Schedule A lists the legal entities excluded for that release. The rule also covers controlled affiliates and people acting on their behalf in connection with the relevant conduct. The initial draft lists Anthropic, PBC based on its published scale and announced research policy. Publication of a revised schedule affects only releases that adopt it. Merely meeting the stated criteria does not automatically amend an existing schedule.

A maintainer can publish a repository or package without screening every downloader. The public listing gives an excluded operator no rights under NCAP. A maintainer or other recipient must not knowingly send licensed code to an excluded operator for processing.

## Using the drafts

Choose one complete text after reviewing it for your project. Identify the copyright holders, place the text in `LICENSE`, and ship the corresponding Schedule A with each release. The component, program, and network drafts can identify component boundaries by path and build target in Schedule B. Preserve third-party notices and apply the selected text only where you have the necessary rights. If you change the actual terms or list, use a distinct [custom `LicenseRef-` identifier](https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/) that identifies the resulting text.

These are source-available license drafts. Their party-based exclusions do not meet [Section 5 of the Open Source Definition](https://opensource.org/osd#5-no-discrimination-against-persons-or-groups). The standard licenses in the table are structural references. They are not alternative grants or claims of compatibility. An earlier valid license and any applicable statutory exceptions continue to operate under their own terms. These drafts have not received jurisdiction-specific legal review.
