# Contributions, relicensing, and release checks

## For projects adopting NCAP

Record the exact license identifier, Schedule A ID, and covered repository paths before accepting a contribution. Unless a contributor validly agrees otherwise, accept their contribution on the terms attached to the target code when it is submitted. Keep confirmation of separate agreements and the commits or paths they cover. GitHub's default contribution terms likewise point to the repository license, subject to any separate agreement. [GitHub Terms of Service §D.6](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#6-contributions-under-repository-license)

Changing `LICENSE`, a schedule file, or a package identifier does not itself change the terms for existing contributions. When adopting a new NCAP edition or schedule for existing code:

1. Inventory the affected contributions, including files with mixed authorship, corporate-owned contributions, imported materials, and dependencies. Identify the relevant rights holders and check any license, assignment, or contributor agreement that supplies authority for the proposed change.
2. Confirm that authority covers the particular change, including new exclusions and any new patent grant. Obtain separate consent from the relevant rights holders whose authority you lack. Declaring authorship with a sign-off does not by itself authorize relicensing. Silence on a notice or a pull request does not constitute consent.
3. Carry forward the current terms for code you lack authority to relicense. Mark those files distinctly or exclude or lawfully replace the affected code before issuing the new release. Check whether old and new terms can coexist in a combined work. Record what moved to the new terms and what did not.
4. Publish both the new text and its schedule with the new release. Preserve the record and valid grants for prior releases.

The [optional contributor agreement](CLA-TEMPLATE.md) lets a contributor choose current terms only, future schedule updates under the identified license edition, or future editions of the same tier as well. It also records the applicable patent trigger for accepted contributions deployed in operating network services. It applies only when expressly accepted for identified contributions. There is no CLA requirement for contributions to this license-drafting repository.

## Updating this license-drafting repository

Edit `templates/LICENSE.md` for shared clauses, `templates/reciprocity/` for tier-specific clauses, and `Schedule-A.json` for edition metadata and the list. Run `python tools/render_licenses.py` to regenerate the five texts and `python tools/render_licenses.py --check` to verify the checked-in copies. Edit structured schedule evidence in JSON. The generated Schedule A table uses that evidence directly.

Release tags support a two- or three-part numeric version. Use `v0.5-draft` for a discussion draft, `v1.0-rc.1` for a release candidate, or `v1.0` and `v1.0.1` for formal releases. Set `Schedule-A.json`'s `release_tag` and its corresponding `status` (`discussion-draft`, `release-candidate`, or `release`). Update the Schedule ID, the `LicenseRef-` identifiers, and the example release metadata to match before generating the texts.

Every published release tag is recorded with its exact Git ref object in `release-tags.json`. Existing entries are append-only. Commit the release text, create a new tag on that commit, then use a subsequent commit to record the tag and its object ID in the lock file. Push `main` and the new tag together. Run `python tools/check_release_tags.py` to check the remote lock after publication.

GitHub Actions checks generated text on pull requests, pushes to `main`, and release tag pushes. Tag builds also compare the tag name with `Schedule-A.json`. The release check compares the lock to remote refs and detects changed, deleted, or unrecorded release tags. A scheduled check covers changes that do not trigger a normal workflow run. The repository's active [release tag ruleset](https://github.com/fangbm/ncap/rules/30046016) restricts updates and deletions in the `refs/tags/v[0-9]*.[0-9]*` namespace. Creation remains permitted. Use the supported release forms in that namespace, and publish corrections under new tags.
