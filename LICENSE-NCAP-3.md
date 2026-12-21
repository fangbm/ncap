# NCAP-3

**Program License**

Version 1.0 (release candidate 1)

Exclusion mode: Standard.

`SPDX-License-Identifier: LicenseRef-NCAP-3-1.0-rc.1`

Template text: CC0-1.0. This notice applies to the license text only. Materials to which this License is applied are governed by the terms below.

Copyright (c) [year] [rights holder]

## 1. Definitions

**Licensed Material** means the code and accompanying files to which a rights holder expressly applies this License, including documentation, tests, configuration, build scripts, and assets. Third-party material is governed by its own applicable license notices. Merely sharing a repository, distribution package, or device with Licensed Material does not make a file Licensed Material.

**Distribute** means to deliver a copy or enable another person or legal entity to obtain a copy, including by download, by delivery of an installer, or by delivery to an affiliate. Interacting with a running program over a network does not constitute distribution when the user receives no copy of the program.

An **Integrated Program** is a combined version that, under applicable copyright law, is based on the Licensed Material and is distributed or operated as a functional whole. Consider the facts together. Relevant facts include incorporation or adaptation of protected code, dependence on private implementation interfaces or shared internal state for essential functions, and whether the parts are built or versioned together and designed principally to operate together. Mere aggregation, a shared installer, static or dynamic linking alone, separate processes, and repository layout do not decide the question. A separately usable and replaceable program that communicates only through a documented public interface and neither incorporates nor adapts protected portions of the Licensed Material is outside this definition.

For the purpose of deciding whether to list, retain, or remove an operator in Schedule A, an **AI Platform Operator** is an operator that makes a general-purpose AI model, API, or agent service available to external users, operates or materially controls that offering, and meets both of the following conditions:

1. It has significant control over access to general-purpose AI services or AI-assisted research and development. An example is the ability to unilaterally determine which key research and development capabilities are available to third parties that widely rely on its service. The determination must be supported by publicly verifiable evidence of service reach, market position, or customer dependence.
2. Through public policy, service terms, or systematic technical restrictions, it materially impedes external users from conducting a category of independent AI research and development or independently evaluating its systems, while retaining the corresponding capability for its own corporate group and providing no practically accessible route of comparable capability to external users. Generally applicable safety measures and restrictions required by law do not, by themselves, satisfy this condition.

**Excluded Party**, with respect to a particular act and subject to any express scope limitations applicable to the listed entity in Schedule A, means a legal entity listed in the Schedule A attached to the release at issue, a legal successor to its relevant business, an entity that controls, is controlled by, or is under common control with the listed entity at the time of the act, an entity controlled by that successor at the time of the act in connection with the relevant business, or a person or entity acting on behalf of, under the direction of, or specifically processing Licensed Material for any of those parties in connection with the act. Every successor, affiliated entity and representative covered by a listing is subject to the same scope limits as that listing. A party covered by another listing is assessed independently under that other listing. **Control** means directly or indirectly holding a majority of voting rights or having the power to direct management. An investment, employment, customer, or supplier relationship alone does not establish exclusion. A person's exclusion as a representative is limited to acts performed in that capacity.

The AI Platform Operator criteria govern listing decisions only. A legal entity listed in the attached Schedule A remains excluded within that listing's scope for that release even if it later ceases to meet the criteria. Meeting the criteria does not by itself exclude an unlisted operator. Additions and removals apply only to releases that adopt the revised schedule under a valid grant from the relevant rights holders. The schedule identifies listed entities by legal name. Product names, URLs, and crawler names may assist identification. In case of a discrepancy between an attached schedule and its machine-readable copy, the attached schedule controls.

**Restricted AI Model** means any existing or future AI model or model family developed or officially released as its own model by an entity listed in Schedule A, a legal successor to its relevant AI business acting in that capacity, or an affiliate controlled by either at the time of the relevant act. A successor's controlled affiliate is covered only in connection with that business. Coverage is subject to the applicable scope limitations of that listing. A parent, commonly controlled entity, investor, representative, host, or distributor does not qualify as a covered developer or publisher solely by virtue of that relationship.

Model identity follows the implementation or weights actually used at the time of the act, regardless of name, brand, architecture, version, release date, distribution, provider, or deployment. This includes official derivatives, such as official fine-tunes, distilled editions, quantizations, and pruned editions. A derivative that retains a substantial portion of the restricted model's weights remains covered, including through fine-tuning, merging, continued pretraining, quantization, pruning, or format conversion. Running an adapter or LoRA on a restricted base model is use of that base model. Independently trained models that do not copy the restricted weights, including models trained only on outputs, are not covered on that basis alone. An independent compatible API or protocol, general-purpose library, ordinary infrastructure, or similarity in function or architecture does not establish coverage by itself.

An acquired affiliate's existing models are covered during applicable control. Coverage based only on that relationship ends when control ends and does not change prior acts. A separate basis for coverage remains effective. Sections 3.6 and, in Extended licenses, 3.7 require knowledge of the processing and the facts that make the model or tool restricted. A recipient does not violate those sections merely because a routing or control change occurred without their knowledge and has no obligation to continuously monitor ownership or hidden routing.

**Process** means to read, copy, ingest, index, transform, train on, evaluate, or otherwise operate on Licensed Material as input, context, or data in an AI workflow. Ordinary carriage of traffic and tools that do not actually participate in processing the material are outside this definition.

## 2. License Grant

For the duration of the licensed rights, the rights holder grants recipients a worldwide, royalty-free, nonexclusive license to use, run, reproduce, modify, combine, publish, distribute, and sell the Licensed Material, subject to this License. The grant excludes a recipient only for acts as to which it is an Excluded Party. The applicable AI processing conditions of Section 3 also apply to eligible recipients.

Each eligible downstream recipient receives an offer of this License directly from the relevant rights holder. A distributor may set separate terms for its independent material and services. The Licensed Material remains subject to this License.

### 2.1 Copyright and other rights

The grant above covers copyright and similar rights the rights holder can license. Rights that may lawfully be exercised without this License, or that are independently granted under another valid authorization, may be exercised under the applicable law or authorization. Trademark rights are reserved.

### 2.2 Patent grant

Subject to this License, each person or entity that releases its own material under this License, or submits a contribution for inclusion under this License that is accepted and either distributed or deployed as part of an operating network service, grants each eligible recipient a worldwide, nonexclusive, royalty-free patent license for the life of the relevant patents. Eligible recipients include a project operator that receives the contribution and deploys it in the service. The grant applies even if no copies are distributed to service users. The grant permits making, having made, using, offering for sale, selling, importing, and otherwise transferring the Licensed Material. It covers only claims the grantor can license that are necessarily infringed by its own contribution alone or by that contribution as incorporated into the version to which it was submitted. It does not extend to claims infringed solely because of a later modification or a separate combination. A person distributes no patent rights on behalf of another party merely by redistributing a copy. Source provision for network operation is governed by Section 4.

### 2.3 Patent litigation

If a recipient files or asserts a patent infringement claim in a legal proceeding, including a cross-claim or counterclaim, alleging that the Licensed Material as received or a contribution incorporated into it infringes a patent, the patent grants to that recipient under this License for the Licensed Material at issue terminate when the claim is asserted. This section does not terminate copyright grants. A defense that alleges only invalidity or noninfringement does not trigger termination. A patent grant terminated under this section may be restored only by the relevant patent grantor's express written authorization.

### 2.4 Changes in Control and Eligibility

If a recipient that validly obtained rights under this License becomes an Excluded Party because of a change in control or other change in its status, exercise of those rights is suspended within the scope of the applicable exclusion from the time it becomes excluded and for as long as it remains excluded for those acts. Suspension applies to acts taken from that time onward, including new copying, distribution, and continued operation in reliance on this License. It does not make prior lawful acts unauthorized or interrupt the separate grants of compliant downstream recipients.

When the same recipient ceases to be excluded for the relevant acts, its suspended rights automatically become exercisable again for future acts, to the extent those rights are otherwise in force. This does not authorize acts taken during suspension, restore rights that expired or were terminated, or grant rights to an acquirer or other distinct entity. Sections 2.3 and 5 continue to govern termination and reinstatement. Independent grants and statutory exceptions remain subject to Section 3.5.

### 2.5 Combining NCAP Tiers

You may include Licensed Material in an Integrated Program and license the combined whole under a higher NCAP number only when all of the following are true: both licenses have the same NCAP version, both have the same exclusion mode, their attached Schedule A exclusions have substantively the same legal effect, and you have the necessary rights to use and distribute the other parts on those terms. Compare the listed entities, the covered acts, and any express scope limits. Differences confined to identifiers, evidence, citations, review dates, or explanatory records do not affect this comparison. An operative date or condition that limits a listing still matters. The ascending paths are NCAP-0 → NCAP-1 → NCAP-2 → NCAP-3 → NCAP-4 and NCAP-0E → NCAP-1E → NCAP-2E → NCAP-3E → NCAP-4E. A number identifies the source-sharing level and is independent of the license version.

Preserve each upstream copyright notice, license text, and original attached Schedule A. Identify the license of the integrated whole and preserve each upstream part's original license. The selected higher level governs the integrated whole without changing rights that a recipient exercises under a separate original upstream grant. This section does not authorize conversion between modes, cross-version relicensing, or an expanded Schedule A for any upstream material.

## 3. Exclusion and Prohibition on Pass-Through

1. **Scope of exclusion.** This License grants no permission for an act by an Excluded Party within the scope of an applicable Schedule A listing. The exclusion applies to commercial or noncommercial acts to the extent that permission from the rights holder is required, including copying, modifying, running, building, incorporating into a product, providing hosted operation, redistributing, crawling, indexing, training, fine-tuning, distilling, generating training data, and evaluating. A product, API, crawler, or automated workflow is identified by its operator or the party that actually commissions its work. The rights holder expressly reserves any text and data mining rights it may reserve as against Excluded Parties within the scope of their listing under applicable law.
2. **No knowing pass-through.** A recipient must not knowingly distribute Licensed Material, grant rights in it, or provide processing or operation on behalf of another party for an act as to which that party is excluded, directly or through an intermediary. The same condition applies through a contractor, gateway, or procurement intermediary. Knowingly submitting Licensed Material for processing covered by an entity listing is subject to this paragraph, including when the service promises zero retention. Independent developers may otherwise choose their own tools subject to the applicable conditions of this License.
3. **Public availability.** Making a copy available to the general public through a repository, mirror, package registry, or website does not by itself constitute pass-through. The same is true of publishing or displaying a general-public source download link, including as part of a network service. This License does not require verifying downloaders' identities or actively tracking all downstream recipients. Public availability confers no license on an Excluded Party. Ordinary use of an independently operated service, without obtaining the Licensed Material or rights to dispose of it, does not by itself constitute pass-through. This paragraph does not excuse targeted delivery of the material or operation on behalf of an Excluded Party.
4. **Preservation of notices.** A distributor must accompany copies, including versions containing substantial protected portions of the Licensed Material, with the copyright notices, the complete text of this License, and the applicable Schedule A. For binary distributions, these may be provided in a license file or legal notice delivered with the distribution. A distributor must not impose terms on the Licensed Material that prevent a recipient from exercising the rights granted under this License.
5. **Statutory exceptions and independent grants.** This License governs acts performed in reliance on its grants. It imposes no condition on an act that may lawfully be performed without those grants, including under an applicable fair use, fair dealing, or text and data mining exception, or under independent authorization covering the act. Access, use of a tool, or publication of a notice alone does not create a separate contract. Training or evaluation does not by itself bring model weights, outputs, or evaluation results within this License. Protected portions of the Licensed Material reproduced in those artifacts remain subject to the rights and exceptions that apply to those portions.
6. **Restricted AI Models.** A recipient acting in reliance on this License must not knowingly use, direct, or authorize a Restricted AI Model to Process Licensed Material. The condition applies even if a third party provides the model or it runs locally or offline. Replacing the agent, host, or framework does not remove the condition if the model still processes that material. Installation, possession, and use on unrelated material do not trigger this condition. After learning that a Restricted AI Model is processing the material, the recipient must stop knowingly continuing that processing. Section 3.5 continues to apply.

## 4. Source Obligations

**Corresponding Source** means the preferred form for modifying the covered software, including build scripts, interface definitions, and configuration needed to build, install, run, and modify the covered portion. It may exclude the source of independent programs, as well as general-purpose tools and system libraries that are ordinarily available separately and used without modification. Production secrets and user data need not be delivered. Provide replaceable defaults, configuration templates, and instructions where needed. If a distributor lacks permission to supply required material, it may distribute the covered version under this License only after obtaining that permission or substituting material it can lawfully supply.

**Provide Source** means to accompany delivery with the Corresponding Source or offer a clearly visible download at the same delivery location without an additional charge. The source must correspond to the version delivered. Keep the Corresponding Source obtainable for each version whose binary remains available for download. Include the source when distributing copies offline. Model weights do not replace the covered code and build materials.

**File reciprocity.** If you distribute a source file containing Licensed Material, or a binary built from that file, you must provide the Corresponding Source of the file and your modifications under this License, identifying what you modified. If protected material is moved, renamed, or extracted, the destination file containing that material is subject to the same condition. Rights holders of independent files containing none of that material may choose their own license terms.

**Component reciprocity.** If you distribute a modified version of a licensed component, you must also provide the Corresponding Source for the modified component under this License. This includes files added specifically to implement the component internally and delivered as part of it. A component is a library, plug-in, program, or separately identifiable module designated in Schedule B by the original publisher. If Schedule B makes no designation, each independently buildable module of the original distribution that contains Licensed Material is a component. If modules cannot be distinguished, the licensed program itself is the component.

When you distribute a copy of the component as part of a combined application, you may license the independent application on terms of your choice, including when statically linked. You must provide the component's Corresponding Source and either use a replaceable linking mechanism or provide the object files and instructions necessary to relink and run the application with a modified component. The application's terms must allow modifications and debugging necessary for that purpose. Merely communicating with a separately operated component through a public network interface does not trigger the source provision or relinking obligations of this paragraph.

**Program reciprocity.** If you distribute an Integrated Program, you must also provide its Corresponding Source under this License, including changes and extensions that are part of that whole. Separately licensed applications under the component provision remain subject to this integration test. If you deliver an executable installation package, provide the materials and instructions you may lawfully supply that are necessary for the recipient to install and run a modified version.

Distribution triggers the obligation in this provision. The Network tier's separate provision governs whether network operation triggers a source offer. See the accompanying compatibility guide for examples of Integrated Programs.

## 5. Termination, Reinstatement, and Interpretation

If you violate a condition of this License, your rights under it from the affected rights holder terminate automatically. Your violation does not terminate the rights of compliant downstream recipients.

If you are eligible for the grant and stop the violation and take reasonable corrective steps, your rights from that holder resume provisionally on cure. While reinstatement is provisional, the holder may end it by express written notice identifying the violation. Reinstatement becomes permanent if the holder gives no written notice identifying the violation before the end of 60 days after cure. If the holder sends you its first notice under this License, reinstatement becomes permanent when you cure within 30 days of receiving that notice. In other cases the holder may expressly reinstate rights in writing.

Corrective steps may include restoring notices or offering the required source for affected releases, or stopping prohibited supply and directing any party acting under your instructions to cease the unauthorized activity and return or remove improperly supplied copies where practicable. A notice should identify the material and release, the relevant provision, and the conduct to be corrected. Cure does not remove liability for past acts. Reinstatement cannot grant rights for acts for which the recipient is excluded or restore patent rights terminated under Section 2.3.

For prohibited Processing under Section 3.6 or, in Extended licenses, Section 3.7, stop the affected job or route and correct its configuration, including fallbacks where relevant. Remove improperly supplied copies under your control and request their removal by processors acting on your instructions where practicable.

If a provision is unenforceable, it is to be adjusted to the minimum extent necessary or, if no adjustment is available, severed. The remainder continues in effect. The unenforceability of an exclusion as applied to a particular act does not itself imply a broader license grant. Mandatory law and applicable statutory exceptions prevail.

## 6. Warranty and Liability

To the fullest extent permitted by applicable law, the Licensed Material is provided as is, without express or implied warranties, including warranties of merchantability, fitness for a particular purpose, and noninfringement. To the same extent, the rights holder is not liable for damages arising from the Licensed Material or its use. This section does not limit or exclude liability that cannot lawfully be limited or excluded.

## Schedule A. Listed Operators

Schedule ID: `ncap-standard-1.0-rc.1`.

The legal entities and any express scope limits determine the listings' effect under Section 1. The evidence and review information document the listing decisions.

| Legal entity | Express scope limits | Public basis for listing |
| --- | --- | --- |
| Anthropic, PBC | No express limits | The SEC-filed prospectus states that more than 11,900 customers generated at least USD 100,000 each in trailing twelve-month revenue. This supports the assessment of service reach. [Source dated 2026-09-30](<https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm>) Anthropic announced pretraining research restrictions on the next Opus and stated that internal research models do not have those restrictions. An older-model fallback and selected evaluator access are documented. Neither establishes that ordinary external researchers have practical access to comparable capabilities for the affected tasks; equivalence after launch remains unverified. [Source dated 2026-12-18](<https://www.anthropic.com/news/expanding-safeguards-ai-research>) |

## Schedule B. Licensed Components

A release may identify licensed components here by path and build target. If no components are listed, the default component boundaries in Section 4 apply where relevant. This schedule is unnecessary for a tier without a component provision.
