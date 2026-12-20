# NCAP compatibility and integration guide

Choose the architecture after checking the actual licenses of the material you intend to ship. NCAP-Program and NCAP-Network borrow source-sharing triggers from GPLv3 and AGPLv3. Neither provides permission to relicense GPL or AGPL material under NCAP. This guide describes common configurations. The actual licenses and applicable law govern borderline combinations.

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

## Combining NCAP tiers and editions

Section 2.5 of v0.6 permits a combined Integrated Program to carry a more reciprocal standard tier from the same edition when the schedules have substantively equivalent entity and system restrictions and the distributor holds the necessary rights for all parts. Compare who and what is restricted, the covered acts and express limits. Differences in evidence, links, schedule identifiers, or review history are irrelevant to that comparison. An operative date limiting an exclusion still matters. The grant for an independently available upstream part remains exercisable under its original terms. Ship each upstream license and its original applicable schedules with the combination, preserve attribution, and label both the whole and its parts.

| Combination | Treatment |
| --- | --- |
| Permissive + Network, same edition and schedule | An Integrated Program may be licensed as a whole under Network. The original Permissive grant remains available for the upstream part. |
| File + Program, same edition and schedule | The whole may be licensed under Program. Preserve the File notices and license for upstream files and meet the file-level obligations. The Program grant governs distribution of the integrated whole. |
| Program + Network, same edition and schedule | The combination may carry Network, including the source offer for eligible users of a modified network version. A recipient exercising Program rights independently in the upstream part retains the original Program grant. |
| Network v0.2 + Network v0.3 | A later edition does not relicense either older part. Keep separable parts under their own versions. For an integrated whole, confirm that all applicable grants and obligations can coexist, or obtain compatible grants from the relevant rights holders. |
| Same edition, Schedule A differs only in citations or review history | The schedules satisfy the equivalence requirement if the legal entities and limits on each exclusion have the same effect. Preserve both original schedules. If multiple tiers apply, Section 2.5 permits the more reciprocal tier for the integrated whole. |
| Same edition, Schedule A excludes different entities or has different scope limits | Apply each attached schedule to its own covered part. For an Integrated Program requiring a single grant, obtain authority covering the intended common schedule or keep the parts independent. A recipient can be ineligible for a required part while retaining rights in other parts under their individual grants. |
| Same edition, Entity-only + Entity + System with a nonempty Schedule C | Section 2.5 does not authorize imposing tool restrictions on the Entity-only part. Keep separately usable parts under their existing terms or obtain authority to put the integrated whole under the proposed restrictions. |
| Same edition, two System texts with different identifiers or evidence | Compare which systems and acts the entries actually cover. Verified aliases of the same identified system and changed citations can be equivalent. A new model version, derivative, or additional harness may change the operative scope. Preserve both original schedules. |

Do not add operators to an upstream exclusion list by taking the union of lists and describing it as the upstream license. Do not replace two schedules with their intersection either. A combined artifact may be subject to all applicable component terms in parallel. That fact does not amend any grant. A common schedule or newer edition for existing contributions requires authority from their rights holders. [Contributor and relicensing guidance](CONTRIBUTING.md)

## Applying scoped exclusions and tool restrictions

If Schedule A excludes an entity for model training only, the same limit applies to affiliates, successors, and representatives covered through that entry. Ordinary software development remains outside that entry. A separate applicable listing or a knowing use of an identified system under Schedule C may still affect the act. A workflow with an independent agent and a listed model, or a listed harness and an unlisted model, engages Section 3.6 when the listed part actually processes the material under the stated grant. An installed but unused tool and an independent implementation of MCP are outside that rule. The [review scenarios](tests/license-scenarios/) state these facts explicitly.

## Applying the integrated-program test

The NCAP-Program and NCAP-Network tests first ask whether the combination is based on Licensed Material under the applicable copyright law and delivered or operated as a functional whole. Look at protected code reuse, dependence on private implementation details, and practical substitutability together.

| Example | How to assess it |
| --- | --- |
| A custom backend embeds an NCAP engine, copies and modifies engine routines, and shares private data structures with the engine | These facts favor treatment as an integrated program. Check the grant for any third-party code in the deliverable before releasing its full corresponding source. |
| A desktop app can call any tool implementing a documented file format and CLI contract, and one optional tool uses NCAP | Independent tools and a replaceable public interface favor independent treatment, assuming the app neither incorporates nor adapts protected NCAP code. |
| A closed-source Android app uses HTTPS to call a separately operated NCAP-Component service, and ships no copy of the service component | The client distribution triggers neither component source provision nor relinking. Shipping a copy of the component in a combined app would invoke the component distribution terms. |
| A plug-in is built separately but reaches a host's private state and must track its internal build | This weighs towards integration. Inspect whether the plug-in incorporates or adapts the host's protected software and how the combination is actually delivered. A separate package is insufficient to decide. |
| A gateway forwards requests to a modified NCAP-Network backend | Users interacting with the modified backend through the gateway are covered by its network-source offer. Apply the integration test separately to decide if the gateway's own source is part of that offer. |

If a known Excluded Party uses the ordinary features of an independently operated service, Section 4 does not entitle that party to targeted source delivery. An operator may post a single public source download for eligible users. Public availability alone is not a grant to an Excluded Party. [Network terms](LICENSE-NCAP-Network.md)

### Changes in corporate control

Suppose a company obtains a valid grant in 2027, becomes controlled by a listed operator in 2028, and becomes independent again in 2029. Under Section 2.4, the company can rely on its prior grant for the lawful acts completed in 2027. It must stop new or continuing acts carried out in reliance on that grant while excluded, including operation and distribution. The same company can resume otherwise valid rights for future acts in 2029 if it is eligible again. Acquiring the company does not grant its parent a license. If a grant expired or was terminated for a separate violation, renewed eligibility does not restore it.

Record dependency versions, license notices, code copied into your project, how modules link or communicate, and what artifacts you distribute or operate. Where a necessary component cannot be provided under the required terms, keep the software genuinely independent, obtain additional authorization, or choose a compatible alternative before distributing the combination.
