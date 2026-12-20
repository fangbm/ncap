# NO CAPTURE Network License

Version 0.1 (discussion draft)

`SPDX-License-Identifier: LicenseRef-NCAP-Network-0.1-draft`

Copyright (c) [year] [rights holder]

## 1. Definitions

**Licensed Material** means the code and accompanying files to which a rights holder expressly applies this License, including documentation, tests, configuration, build scripts, and assets. Third-party material is governed by its own applicable license notices. Merely sharing a repository, distribution package, or device with Licensed Material does not make a file Licensed Material.

**Distribute** means to deliver a copy or enable another person or legal entity to obtain a copy, including by download, by delivery of an installer, or by delivery to an affiliate. Interacting with a running program over a network does not constitute distribution when the user receives no copy of the program.

**AI Platform Operator** means an operator that makes a general-purpose AI model, API, or agent service available to external users, operates or materially controls that offering, and meets both of the following conditions:

1. It has significant control over access to general-purpose AI services or AI-assisted research and development. An example is the ability to unilaterally determine which key research and development capabilities are available to third parties that widely rely on its service. The determination must be supported by publicly verifiable evidence of service reach, market position, or customer dependence.
2. Through public policy, service terms, or systematic technical restrictions, it materially impedes external users from conducting a category of independent AI research and development or independently evaluating its systems, while retaining the corresponding capability for its own corporate group and providing no practically accessible route of comparable capability to external users. Generally applicable safety measures and restrictions required by law do not, by themselves, satisfy this condition.

**Excluded Party** means an AI Platform Operator listed in Schedule A, a legal successor to its relevant business, an entity that controls, is controlled by, or is under common control with that operator at the time of the relevant act, or a person or entity acting on behalf of, under the direction of, or specifically processing Licensed Material for any of those parties in connection with the act. **Control** means directly or indirectly holding a majority of voting rights or having the power to direct management. An investment, employment, customer, or supplier relationship alone does not establish exclusion. A person's exclusion as a representative is limited to acts performed in that capacity.

Schedule A is published with the release to which this License applies. Additions and removals apply only to new releases that adopt the revised schedule. A listed operator is identified by its legal entity name. Product names, URLs, and crawler names may assist identification.

## 2. License Grant

For the duration of the licensed rights, the rights holder grants recipients other than Excluded Parties a worldwide, royalty-free, nonexclusive license to use, run, reproduce, modify, combine, publish, distribute, and sell the Licensed Material, subject to this License.

Each eligible downstream recipient receives an offer of this License directly from the relevant rights holder. A distributor may set separate terms for its independent material and services. The Licensed Material remains subject to this License.

This License applies to copyright and similar rights that the rights holder is authorized to grant. It grants no express patent or trademark license. Rights that may lawfully be exercised without this License, or that are independently granted under another valid authorization, may be exercised under the applicable law or authorization.

## 3. Exclusion and Prohibition on Pass-Through

1. **Scope of exclusion.** This License grants no permission to an Excluded Party. The exclusion applies to any commercial or noncommercial act requiring permission under this License, including copying, modifying, running, building, incorporating into a product, providing hosted operation, redistributing, crawling, indexing, training, fine-tuning, distilling, generating training data, and evaluating. A product, API, crawler, or automated workflow is identified by its operator or the party that actually commissions its work. The rights holder expressly reserves any text and data mining rights it may reserve with respect to Excluded Parties.
2. **No knowing pass-through.** A recipient must not knowingly distribute Licensed Material or grant rights in it to an Excluded Party, directly or through an intermediary. A recipient must not process Licensed Material on behalf of an Excluded Party for an act described in paragraph 1, or operate a service specifically for such a party to run, train on, or evaluate the Licensed Material. The same conditions apply to delivery through a contractor, gateway, or procurement intermediary. Independent developers may choose their own tools. Knowingly submitting Licensed Material to an Excluded Party for processing is subject to this paragraph, including when the service promises zero retention or no training.
3. **Public availability.** Making a copy available to the general public through a repository, mirror, package registry, or website does not by itself constitute pass-through. This License does not require verifying downloaders' identities or actively tracking all downstream recipients. Public availability confers no license on an Excluded Party. Ordinary use of an independently operated service, without obtaining the Licensed Material or rights to dispose of it, does not by itself constitute pass-through. This paragraph does not excuse targeted delivery or operation on behalf of an Excluded Party.
4. **Preservation of notices.** A distributor must accompany copies, including versions containing substantial protected portions of the Licensed Material, with the copyright notices, the complete text of this License, and the applicable Schedule A. For binary distributions, these may be provided in a license file or legal notice delivered with the distribution. A distributor must not impose terms on the Licensed Material that prevent a recipient from exercising the rights granted under this License.

## 4. Source Obligations

**Corresponding Source** means the preferred form for modifying the covered software, including build scripts, interface definitions, and configuration needed to build, install, run, and modify the covered portion. It may exclude the source of independent programs, as well as general-purpose tools and system libraries that are ordinarily available separately and used without modification. Production secrets and user data need not be delivered. Provide replaceable defaults, configuration templates, and instructions where needed. If a distributor lacks permission to supply required material, it may distribute the covered version under this License only after obtaining that permission or substituting material it can lawfully supply.

**Provide Source** means to accompany delivery with the Corresponding Source or offer a clearly visible download at the same delivery location without an additional charge. The source must correspond to the version delivered. Keep the Corresponding Source obtainable for each version whose binary remains available for download. Include the source when distributing copies offline. Model weights do not replace the covered code and build materials.

**File reciprocity.** If you distribute a source file containing Licensed Material, or a binary built from that file, you must provide the Corresponding Source of the file and your modifications under this License, identifying what you modified. If protected material is moved, renamed, or extracted, the destination file containing that material is subject to the same condition. Rights holders of independent files containing none of that material may choose their own license terms.

**Component reciprocity.** If you distribute a modified version of a licensed component, you must also provide the Corresponding Source for the modified component under this License. This includes files added specifically to implement the component internally and delivered as part of it. A component is a library, plug-in, program, or separately identifiable module designated in Schedule B by the original publisher. If Schedule B makes no designation, each independently buildable module of the original distribution that contains Licensed Material is a component. If modules cannot be distinguished, the licensed program itself is the component.

You may distribute an independent application that calls the component on terms of your choice, including when statically linked. You must provide the component's Corresponding Source and either use a replaceable linking mechanism or provide the object files and instructions necessary to relink and run the application with a modified component. The application's terms must allow modifications and debugging necessary for that purpose.

**Program reciprocity.** If you distribute a program based on the Licensed Material, you must also provide the Corresponding Source of the entire integrated program under this License, including changes and extensions that are part of that whole. Mere co-distribution, or interaction through a general-purpose public interface with a program that can be used independently, does not bring a separate program within this requirement unless the parts form an integrated program. Linking, running in a separate process, and repository boundaries do not independently decide whether a program is integrated. Separately licensed applications under the component provision remain subject to this integration test. If you deliver an executable installation package, provide the materials and instructions you may lawfully supply that are necessary for the recipient to install and run a modified version.

**Network reciprocity.** If you modify the licensed program or make a modified integrated program based on it and let users interact with that version over a network, you must offer those users the Corresponding Source of the entire running version under this License from the start of that interaction, without an additional charge. This includes interaction through a web interface, API, or proxy, as well as remote interaction within an organization. Place a conspicuous source link in the web interface, or provide an accessible download location through the API documentation or response metadata. Keep the download available for as long as the version continues to accept network interaction.

Running an unmodified copy does not trigger this network source requirement. Proxying the modified version does not remove it. Independent services that communicate with the modified version, and general-purpose hosting infrastructure, are subject to the integration test in the program provision.


## 5. Termination, Reinstatement, and Interpretation

If you violate this License, your rights under it terminate automatically. This does not affect the rights of compliant downstream recipients.

If you are not an Excluded Party, and this is your first unintentional violation, your rights are reinstated on the date you stop and cure the violation, provided you do so within 30 days of receiving written notice from the rights holder. Reinstatement does not remove any liability that may lawfully be asserted for a violation before cure. An Excluded Party may obtain permission only through a separate, express grant from the relevant rights holder.

If a provision is unenforceable, it is to be adjusted to the minimum extent necessary or, if no adjustment is available, severed. The remainder continues in effect. The unenforceability of an exclusion as applied to a particular act does not itself imply a broader license grant. Mandatory law and applicable statutory exceptions prevail.

## 6. Warranty and Liability

To the fullest extent permitted by applicable law, the Licensed Material is provided as is, without express or implied warranties, including warranties of merchantability, fitness for a particular purpose, and noninfringement. To the same extent, the rights holder is not liable for damages arising from the Licensed Material or its use. This section does not limit or exclude liability that cannot lawfully be limited or excluded.

## Schedule A. Listed Operators

| Legal entity | Public basis for listing |
| --- | --- |
| Anthropic, PBC | Operates general-purpose model services and APIs. Its [company disclosure](https://ipo.anthropic.com/documents/us/prospectus.pdf#page=23) reports more than 11,900 customers with at least USD 100,000 in trailing twelve-month revenue as of September 30, 2026. Its [December 18, 2026 policy announcement](https://www.anthropic.com/news/expanding-safeguards-ai-research) announced restrictions on pretraining research for the next Opus model and explained that its internal research models do not have the same restrictions. The announcement describes an earlier-model fallback for some requests. |

## Schedule B. Licensed Components

A release may identify licensed components here by path and build target. If no components are listed, the default component boundaries in Section 4 apply where relevant. This schedule is unnecessary for a tier without a component provision.
