# NO CAPTURE Software Licenses

**Five levels. Two modes. One principle.**

All NCAP licenses exclude designated entities and their existing and future AI models. Add E to extend these restrictions to their AI agents, harnesses, SDKs, and execution frameworks.

Version 1.0 RC 1 is a release candidate for general-purpose repositories.

| If you want to… | Choose | Extended tool restrictions | Structural reference |
| --- | --- | --- | --- |
| Allow closed-source commercial distribution | [NCAP-0](LICENSE-NCAP-0.md) · Permissive | [NCAP-0E](LICENSE-NCAP-0E.md) | [MIT](https://opensource.org/license/mit) |
| Require source for distributed covered files | [NCAP-1](LICENSE-NCAP-1.md) · File | [NCAP-1E](LICENSE-NCAP-1E.md) | [MPL](https://www.mozilla.org/en-US/MPL/2.0/) |
| Require component source and allow recipients to replace the component | [NCAP-2](LICENSE-NCAP-2.md) · Component | [NCAP-2E](LICENSE-NCAP-2E.md) | [LGPL](https://opensource.org/license/lgpl-3-0) |
| Require source for distributed integrated programs | [NCAP-3](LICENSE-NCAP-3.md) · Program | [NCAP-3E](LICENSE-NCAP-3E.md) | [GPL](https://opensource.org/license/gpl-3-0) |
| Also offer source to eligible network users of modified versions | [NCAP-4](LICENSE-NCAP-4.md) · Network | [NCAP-4E](LICENSE-NCAP-4E.md) | [AGPL](https://opensource.org/license/agpl-3.0) |

## Standard and Extended

Standard uses [Schedule A](Schedule-A.json) for entity exclusions, knowing pass-through, and provenance-based restrictions on knowing AI model processing. Extended applies the same terms and adds restrictions on AI tools that actually process the work. The number is a source-sharing level. The version identifies the edition. For example, `LicenseRef-NCAP-4E-1.0-rc.1` selects level 4, Extended, and the first 1.0 release candidate.

## FAQ

**Are local deployments and third-party hosts covered?** Both modes cover a restricted model wherever it runs. A Bedrock endpoint, an offline copy, or an alias is assessed by the model in use. A first-party API can also implicate the knowing pass-through rule.

**Do embedding and other non-generative models count?** Yes. The model definition includes embedding, reranking, OCR, speech-recognition, image-classification and other machine-learning models that meet the provenance and scope rules. For example, a covered embedding model can process a repository during indexing even if a different model generates the final response.

**What if an official harness uses an independent model?** With no excluded party receiving the material or restricted model processing it, Standard leaves that tool use available. Extended restricts knowing processing with a covered harness even if it runs locally and sends the developer no data. Installation alone leaves both modes unaffected.

**What if someone forks a covered harness?** Extended still covers a fork that retains substantial parts of the original AI workflow implementation, including a local fork with telemetry removed or a different model interface. An independent implementation may use the same interface or protocol.

**What changes after an acquisition?** Existing models and tools of a covered controlled affiliate fall within the relevant rule while control exists. Future acts after divestiture are assessed on the facts then. The definition also covers the successor to the relevant AI business and its relevant controlled affiliates. The knowledge condition applies, and earlier lawful acts stay authorized.

**What about compatibility and model derivatives?** An independent implementation of an API or MCP does not gain restrictions solely from compatibility. Output-only distillation without copying the weights is outside the model restriction on that basis. Official derivatives and derivatives retaining a substantial portion of restricted weights are covered, as is running a LoRA on a restricted base model.

## Adoption

Choose one complete license, identify the rights holders, and ship it with its attached Schedule A. Use Schedule B where component boundaries need to be recorded. Keep third-party notices and confirm authority before changing terms for contributed code. [Publishing guide](TDM.md) · [Compatibility](COMPATIBILITY.md) · [Contributions](CONTRIBUTING.md) · [Schedule A governance](GOVERNANCE.md)

NCAP is source-available. Its entity restrictions fall outside the [OSI Open Source Definition](https://opensource.org/osd). The licenses in the table are structural references. Compatibility depends on the actual grants and combination. The [template text is available under CC0](TEMPLATE-LICENSE.md). Formal adoption should follow review under the applicable law.

The ten texts are generated from shared templates and schema-validated Schedule A data. The [review scenarios](tests/license-scenarios/) record intended outcomes for their stated assumptions. The release candidate freezes the five-level, two-mode structure for public comment and professional legal review before v1.0.
