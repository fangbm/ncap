# NO CAPTURE Software Licenses

**Five levels. Two modes. One principle.**

Choose how much source sharing you require, and whether restricted AI systems may process your code.

Version 0.8 is a discussion draft for general-purpose repositories.

| If you want to… | Choose | With AI system restrictions | Structural reference |
| --- | --- | --- | --- |
| Allow closed-source commercial distribution | [NCAP-0](LICENSE-NCAP-0.md) · Permissive | [NCAP-0S](LICENSE-NCAP-0S.md) | [MIT](https://opensource.org/license/mit) |
| Require source for distributed covered files | [NCAP-1](LICENSE-NCAP-1.md) · File | [NCAP-1S](LICENSE-NCAP-1S.md) | [MPL](https://www.mozilla.org/en-US/MPL/2.0/) |
| Require component source and allow recipients to replace the component | [NCAP-2](LICENSE-NCAP-2.md) · Component | [NCAP-2S](LICENSE-NCAP-2S.md) | [LGPL](https://opensource.org/license/lgpl-3-0) |
| Require source for distributed integrated programs | [NCAP-3](LICENSE-NCAP-3.md) · Program | [NCAP-3S](LICENSE-NCAP-3S.md) | [GPL](https://opensource.org/license/gpl-3-0) |
| Also offer source to eligible network users of modified versions | [NCAP-4](LICENSE-NCAP-4.md) · Network | [NCAP-4S](LICENSE-NCAP-4S.md) | [AGPL](https://opensource.org/license/agpl-3.0) |

## What the S changes

Every license excludes the entities identified by the attached [Schedule A](Schedule-A.json) within the scope of their entries and prohibits knowing pass-through. Add **S** to also prohibit knowingly processing the licensed material with current or future AI systems developed or officially released by those entities or their covered controlled affiliates. A rename, provider change or routine weight conversion does not itself remove coverage. Independent implementations, unknowing routes, and separately lawful acts are addressed in the license.

The number is a source-sharing level. The version identifies the edition. For example, `LicenseRef-NCAP-4S-0.8-draft` selects level 4, S mode, and the v0.8 draft.

## Adoption

Choose one complete license, identify the rights holders, and ship it with its attached Schedule A. Use Schedule B where component boundaries need to be recorded. Keep third-party notices and confirm authority before changing terms for contributed code. [Publishing guide](TDM.md) · [Compatibility](COMPATIBILITY.md) · [Contributions](CONTRIBUTING.md) · [Schedule A governance](GOVERNANCE.md)

NCAP is source-available. Its entity restrictions fall outside the [OSI Open Source Definition](https://opensource.org/osd). The licenses in the table are structural references. Compatibility depends on the actual grants and combination. The [template text is available under CC0](TEMPLATE-LICENSE.md). Formal adoption should follow review under the applicable law.

The ten texts are generated from shared templates and schema-validated Schedule A data. The [review scenarios](tests/license-scenarios/) record intended outcomes for their stated assumptions. Version 0.9 is planned for wording and consistency review, followed by a release candidate and professional legal review before v1.0.
