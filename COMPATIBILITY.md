# NCAP compatibility and integration guide

Choose the architecture after checking the actual licenses of the material you intend to ship. NCAP-3 and NCAP-4 borrow source-sharing triggers from GPLv3 and AGPLv3. Neither provides permission to relicense GPL or AGPL material under NCAP. This guide describes common configurations. The actual licenses and applicable law govern borderline combinations.

## GPL and AGPL dependencies

| Configuration | Practical treatment |
| --- | --- |
| Copy or adapt GPL/AGPL code into an NCAP file | If the result must be licensed as a covered derivative under GPL or AGPL, the entity exclusion conflicts with that grant. Seek separate authorization from the relevant rights holders or use a different implementation. Keeping a copyright notice alone does not resolve the conflict. |
| Link a GPL or AGPL library into an NCAP program | Review the library's license and applicable exceptions. Treat direct in-process linking as a compatibility risk even if the loader links dynamically. If the result must be conveyed as a single GPL/AGPL-covered work, the NCAP exclusion cannot be added to that grant. A specific upstream linking exception or separate permission may change the result. |
| Link to a separately licensed LGPL library | Check that the application meets the applicable LGPL version's combined-work conditions. Preserve the library's terms and notices, supply its required source and allow replacement or relinking. Ensure the application's NCAP conditions do not restrict use of the LGPL library itself or prevent its recipients from exercising upstream rights. |
| Use a separately installed GPL CLI or service through a documented public interface | A replaceable tool called through ordinary command-line arguments, files or a standard protocol can remain separately licensed. Examine whether the programs are independently usable and whether the integration copies upstream code or depends on private internals. A process or network boundary alone is insufficient. |
| Ship independent GPL/AGPL and NCAP programs in one archive, installer or container image | If this is mere aggregation, state which terms apply to each program and meet each program's distribution obligations. An NCAP notice on the whole bundle must not restrict the separate upstream program. |
| Offer a modified AGPL backend and an NCAP frontend | Apply AGPLv3's network source obligations to the modified AGPL program even if users receive no copy. Analyze whether the frontend and backend form a combined work. Separate grants may be workable for independent programs communicating through a documented public API. |
| Run a GPL/AGPL build tool to produce NCAP output | Check whether the output contains copyrightable material from the tool, such as copied templates or a runtime. Check any upstream output or runtime exception. The act of running a tool alone does not apply its license to all output. |

GPLv3 §§5, 7, 10 and 12 explain whole-work distribution, additional terms, downstream licensing and conflicting obligations. AGPLv3 applies corresponding terms and adds network reciprocity in §13. Section 13's specific permission to combine GPLv3 and AGPLv3 does not extend to NCAP. Preserve any valid upstream license already granted to recipients. If you dual-license your own code under standard GPL or AGPL, eligible recipients can choose that standard license without the NCAP exclusion. [GPLv3 text](https://opensource.org/license/gpl-3.0) · [AGPLv3 text](https://opensource.org/license/agpl-3.0)

## Other common licenses

- **MIT and BSD.** Keep the applicable copyright, notice and disclaimer requirements. Identify which portions retain the upstream grant, and apply NCAP only within the scope the upstream terms and your own rights permit. The upstream grant remains available for material covered by it.
- **Apache-2.0.** Preserve the upstream license, applicable notices and `NOTICE`, and mark modified files as required. Check §4 when licensing your modifications or a resulting work. Carry the patent grant and its termination terms for the Apache-covered material independently of NCAP. [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)
- **MPL-2.0.** A larger work can contain independent files under other terms. MPL-covered files continue to carry MPL terms and source obligations when distributed. Avoid adding NCAP exclusions to the upstream grant. [MPL 2.0 §§3.1–3.3](https://www.mozilla.org/en-US/MPL/2.0/)

## Combining NCAP levels and modes

Section 2.5 permits upward combinations in the same version and mode when Schedule A is substantively equivalent and you hold the necessary rights for all parts. Compare the listed entities and operative scope. Different evidence links and review history can document equivalent entries. Preserve each original upstream license, copyright notice, and Schedule A. The higher level applies to the integrated whole while upstream rights remain available on their original terms.

| Combination | Treatment |
| --- | --- |
| NCAP-0 plus NCAP-4, same version and equivalent Schedule A | The whole can use NCAP-4 if the other required permissions are present. The NCAP-0 part keeps its original grant. |
| NCAP-1E plus NCAP-3E, same version and equivalent Schedule A | The whole can use NCAP-3E. Preserve notices and satisfy inherited file obligations. |
| NCAP-3 plus NCAP-4, same version and equivalent Schedule A | The whole can use NCAP-4, with its network-source condition for modified versions. |
| NCAP-3 plus NCAP-4E | The automatic grant does not change modes, even where the current schedules are empty or equivalent. Obtain express authority for the combination or keep the works independent. |
| Different versions or different operative Schedule A | Preserve the existing grants. Confirm that all applicable terms can coexist or obtain separate permission for the proposed combination. |

The model restriction applies to both modes and follows the underlying model across providers, aliases and deployments. Extended also applies to a covered tool that processes the material, even while running an independent model locally. Standard still applies the entity and knowing-pass-through conditions. In particular, adopting v0.9 Standard terms for v0.8 Standard material is a substantive change. Section 2.5 supplies no cross-version authorization; an independent prior grant remains available on its own terms. [Review cases](tests/license-scenarios/)

## Applying the integrated-program test

The NCAP-3 and NCAP-4 tests first ask whether the combination is based on Licensed Material under the applicable copyright law and delivered or operated as a functional whole. Look at protected code reuse, dependence on private implementation details, and practical substitutability together.

| Example | How to assess it |
| --- | --- |
| A custom backend embeds an NCAP engine, copies and modifies engine routines, and shares private data structures with the engine | These facts favor treatment as an integrated program. Check the grant for any third-party code in the deliverable before releasing its full corresponding source. |
| A desktop app can call any tool implementing a documented file format and CLI contract, and one optional tool uses NCAP | Independent tools and a replaceable public interface favor independent treatment, assuming the app neither incorporates nor adapts protected NCAP code. |
| A closed-source Android app uses HTTPS to call a separately operated NCAP-2 service, and ships no copy of the service component | The client distribution triggers neither component source provision nor relinking. Shipping a copy of the component in a combined app would invoke the component distribution terms. |
| A plug-in is built separately but reaches a host's private state and must track its internal build | This weighs towards integration. Inspect whether the plug-in incorporates or adapts the host's protected software and how the combination is actually delivered. A separate package is insufficient to decide. |
| A gateway forwards requests to a modified NCAP-4 backend | Users interacting with the modified backend through the gateway are covered by its network-source offer. Apply the integration test separately to decide if the gateway's own source is part of that offer. |

If a known Excluded Party uses the ordinary features of an independently operated service, Section 4 does not entitle that party to targeted source delivery. An operator may post a single public source download for eligible users. Public availability alone is not a grant to an Excluded Party. [Network terms](LICENSE-NCAP-4.md)

### Changes in corporate control

Suppose a company obtains a valid grant in 2027, becomes controlled by a listed operator in 2028, and becomes independent again in 2029. Under Section 2.4, the company can rely on its prior grant for the lawful acts completed in 2027. It must stop new or continuing acts carried out in reliance on that grant while excluded, including operation and distribution. The same company can resume otherwise valid rights for future acts in 2029 if it is eligible again. Acquiring the company does not grant its parent a license. If a grant expired or was terminated for a separate violation, renewed eligibility does not restore it.

Record dependency versions, license notices, code copied into your project, how modules link or communicate, and what artifacts you distribute or operate. Where a necessary component cannot be provided under the required terms, keep the software genuinely independent, obtain additional authorization, or choose a compatible alternative before distributing the combination.
