# Text and data mining and release notices

An NCAP release withholds its grant from Excluded Parties. The boundary is whether a particular act requires permission from a rights holder and whether that permission has been independently granted. A release may incorporate protected code, unprotected material, and code already available under a separate license. Check the rights for the part being copied or extracted before applying a reservation.

## How legal exceptions interact with the license

- **European Union.** Article 4 of the DSM Directive provides a text and data mining exception for lawfully accessible material, subject to an appropriate reservation by the rights holder. For material publicly available online, Article 4(3) refers to machine-readable means. Article 3 separately addresses scientific research by qualifying research organizations and cultural heritage institutions with lawful access. Article 4 does not displace Article 3. Check the national implementing law for the relevant act. [Directive (EU) 2019/790, Articles 3 and 4](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A32019L0790)
- **United States.** Fair use depends on the facts and applicable law. Obtaining copies, assembling a dataset, training, and distributing material can present different questions. A reservation is evidence of the rights holder's position. It does not by itself determine whether a particular act is fair use. [U.S. Copyright Office, pre-publication report on generative AI training](https://www.copyright.gov/ai/Copyright-and-Artificial-Intelligence-Part-3-Generative-AI-Training-Report-Pre-Publication-Version.pdf)
- **Other jurisdictions and other grants.** Apply the relevant statutory exception or independent license to the act it covers. Publishing a reservation does not withdraw valid permission already available for the same material. An output or weight file does not become NCAP material simply because a tool used NCAP code or data. A result that reproduces protected material raises a separate question.

## Version the materials and notices together

1. Put the selected license text, its attached Schedule A, and any third-party license notices in the source and binary distributions. Where practical, include the structured [Schedule-A.json](Schedule-A.json) with the same schedule ID as the attached legal text. The attached legal text controls if its machine-readable counterpart differs.
2. Use the release's tag or immutable revision in package and website links. Use the exact custom `LicenseRef-` value for the adopted edition and schedule, and distribute the corresponding text. Adapt the [release metadata example](examples/release-license.json) to point to your own release files. It is project metadata, not an SPDX document or a TDMRep policy.
3. When changing adopted terms or the listed entities, assign a new schedule ID and a distinct custom license identifier. Keep the old texts available for the releases they governed. [SPDX license expressions](https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/)

## Optional signals for a host you control

The examples use `/widget/releases/1.2.3/` as a versioned path containing only material for which the publisher can reserve the relevant rights. Replace the path with your own and limit the reservation to resources for which you have authority.

| Signal | Where to publish it | Purpose |
| --- | --- | --- |
| [TDMRep JSON example](examples/tdmrep.json) | `https://your-host/.well-known/tdmrep.json` | Uses `tdm-reservation: 1` for the matching path. The signal is binary and cannot encode the NCAP operator list. Make the exact grant and scope of reservation available in the accompanying human-readable notice. |
| `tdm-reservation: 1` response header | Successful responses for each versioned resource or archive, where the publisher chooses to express the reservation in a header | Expresses the same reservation as the JSON rule. Configure the CDN and origin consistently and check responses after deployment. |
| [robots.txt example](examples/robots.txt) | `https://your-host/robots.txt` | Requests that the named training crawler skip the matching path. It is a crawl preference for agents that honor it. Use separate directives if you intend to restrict search or user-initiated fetchers as well. |

Example human-readable reservation: “To the extent permitted by applicable law, the rights holder expressly reserves text and data mining rights in the materials at this release path. NCAP grants remain available on their terms, and statutory exceptions and independent authorizations continue to apply. See the license and Schedule A attached to this release.”

Publishing a TDMRep file on a host you control configures signals for that host. A source file in a GitHub repository does not configure GitHub's origin headers or its `robots.txt`. These signals communicate intent and help preserve evidence of what was published. A `robots.txt` rule does not authenticate a crawler or impose an access barrier. [TDMRep specification](https://w3c-cg.github.io/tdm-reservation-protocol/spec/) · [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) · [Anthropic crawler documentation](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)

## GitHub platform grants

- **Other GitHub users.** Making a repository public grants other users rights through the service as permitted by GitHub's functionality, including viewing and forking the repository within GitHub. A listed operator may receive those platform permissions even though it receives no NCAP grant. The platform permission to view or fork does not itself grant broader rights to deploy the software elsewhere, redistribute it outside those features, or train a model. Analyze the wider act under any other applicable grant or legal exception. [GitHub Terms of Service §D.5](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#5-license-grant-to-other-users)
- **GitHub and its affiliates.** GitHub's terms grant GitHub and its affiliates separate rights over uploaded content. The current terms include certain AI training rights for GitHub and its affiliates. The AI Feature input and output opt-out in §J.3 is limited to that section and does not reach §D.4 or public repository content as such. Private repositories have separate access terms. Check the terms that apply to your account or organization and whether you hold the rights necessary to make the applicable platform grants. [GitHub Terms §§D.4–D.8, E and J.3](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#4-license-grant-to-us)
