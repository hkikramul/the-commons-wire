# Keeping The Commons Wire free and online permanently

The owner, who publishes anonymously through the editorial desk, wants The
Commons Wire to stay free for everyone to read, including after their death. This file says where copies are
kept, what happens if the paid domain lapses, and what a successor should do.

## Addresses

- Main address: https://thecommonswire.com/ (a paid domain)
- Free fallback: https://hkikramul.github.io/the-commons-wire/ (GitHub Pages,
  no fee). While the domain is active this address forwards to it.
- Source and full history: https://github.com/hkikramul/the-commons-wire

All internal links are relative (`scripts/portable_links.py --check` verifies
this), so the same files work at either address and from a downloaded folder.
Keep them that way when adding pages: run `python3 scripts/portable_links.py`
before committing.

## If the domain lapses

GitHub keeps forwarding the free address to the custom domain until someone
removes it, and a lapsed domain can be bought by anyone. So, as soon as the
domain will not be renewed:

1. Run `python3 scripts/switch_address.py https://hkikramul.github.io/the-commons-wire`
   and commit the result. It points canonical URLs, the sitemap and the feed
   to the free address and deletes the `CNAME` file.
2. In GitHub → Settings → Pages, clear "Custom domain".
3. In the hkikramul.github.io repository, change links to thecommonswire.com
   (for example the forwarding pages in `/lokbani/` and `/yellow-journalism/`)
   to the free address.

The domain can be prepaid for up to ten years at the registrar, which delays
this step.

## Who may give permission after the owner's death

The license already lets anyone copy and share the work free of charge, word
for word, for non-commercial purposes, with credit. Some uses need written
permission: commercial use, and translations or other altered versions.

While the owner is alive, they give that permission through the editorial
desk. After their death, or if they can no longer act, permission may be
given by their literary executor:

- **Literary executor:** _(name to be added by the owner)_
- **How to reach them:** _(contact to be added by the owner)_

If no executor is named here, or none can be reached, the license terms still
apply as written: the work stays free to read, copy and share for
non-commercial purposes.

## Archive copies (all free, none depend on a paid domain)

| Where | What it keeps | How it is kept up to date |
|---|---|---|
| GitHub Pages | The live site | Served from this repository |
| Internet Archive, Wayback Machine (https://web.archive.org/) | Snapshots of each page | `.github/workflows/archive.yml`: changed pages after each update, every page each quarter |
| Software Heritage (https://archive.softwareheritage.org/) | The whole repository with its history | Same workflow asks it to archive the repository |
| Zenodo, run by CERN (https://zenodo.org/) | A complete, downloadable copy with a citable DOI | `.github/workflows/snapshot.yml` makes a release each quarter if the site changed; Zenodo copies every release once the repository is switched on there |

Every archived copy opens from a plain folder: download it, unzip it and open
`index.html` in a browser. No server or software is needed.

## What the owner needs to do once

1. **Name a GitHub successor.** GitHub → Settings → Account → Successor
   settings. The successor can take over this repository after the owner's
   death (GitHub asks for a death certificate).
2. **Switch the repository on in Zenodo.** Sign in at https://zenodo.org with
   GitHub, open the GitHub page in Zenodo, and turn on this repository. Then
   run the "Quarterly snapshot release" workflow once from the Actions tab to
   create the first DOI. Add the DOI badge to README.md.
3. **Fill in the literary executor above.**
4. Optional: tell the executor and the GitHub successor where this file is.

## What a successor should do

- Leave the repository **public** and do not delete it. Archiving it in GitHub
  (Settings → Archive this repository) keeps it online and read-only.
- Keep the Actions workflows switched on if you can; they keep the archive
  copies current. GitHub pauses scheduled workflows after 60 days without
  activity: re-enable them from the Actions tab, or rely on the copies already
  made.
- Do not change the license to a more restrictive one.
