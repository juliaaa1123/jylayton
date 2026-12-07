# jylayton.com

Julia Layton's portfolio site. Plain HTML/CSS/JS, no build step. The owner is not a software engineer: explain things in plain language and keep her informed.

## What's here
- `index.html`: the whole public site. Sections (home, antsy, sundaze, studio, commissions, about) are `<div class="page" data-page="...">` blocks, switched by the `#` in the URL.
- `img/`: every image, used by both the site and the editor. Some (e.g. `luz1.jpg`, `ps1-3.jpg`, `flamingo_hearts.jpg`) are not used yet.
- `vercel.json`: clean URLs, and `/selectworks` (old Squarespace page) redirects to `/#studio`.
- `editor/index.html`: Julia's visual editor, a claude.ai artifact (not part of the public site; `.vercelignore` keeps `editor/` off Vercel).
- `scripts/sync_editor.py`: copies `index.html` and `vercel.json` into the editor.

## Where things live
- GitHub: `juliaaa1123/jylayton` (private), branch `main`. This is the master copy.
- Vercel: team `julia-7601`, project `jylayton`, domain jylayton.com (DNS on Vercel; www redirects to the apex). Not connected to GitHub, so deploys are manual.
- Editor artifact: https://claude.ai/artifact/3kmtoQ7UU4uep3wb1ubvVf. Its published files are the page plus `img/*`. Julia's in-editor edits are stored in the artifact's database at collection `site`, doc `current` (`{html, updatedAt}`): the `#site` innerHTML. On load the editor shows that saved version; if none, the built-in one.

## Making a change (Claude edits the site)
1. Edit `index.html` (and add images to `img/`).
2. Preview: `python3 -m http.server 8000` and check every section for broken images.
3. `python3 scripts/sync_editor.py`
4. Republish the editor artifact (Artifact publish, `file_path: editor/index.html`, the artifact url above; add any new images through `files`, e.g. `{"img/new.jpg": "img/new.jpg"}`).
5. Update the editor's saved version so it doesn't show stale content: write the new `#site` body (the part of `index.html` between `<body>` and `<script>`) to the database doc `site/current` as `{html, updatedAt}`. Read it first and pin `if_version`.
6. Commit and push to `main`.
7. Deploy: `npx vercel@latest deploy --prod --yes --token proxyinjectedplaceholder000 --scope julia-7601` (the session's network proxy injects the real Vercel token; the CLI just needs a placeholder without dashes).
8. Confirm https://jylayton.com serves the change.

## Julia edits in the editor
She clicks **Export for Vercel**, which downloads `JYLayton_site.zip` (index.html, img/, vercel.json) and gives it to Claude. Then:
1. Unzip into an empty scratch folder; read `index.html` before using it.
2. Copy `index.html` and any new images into the repo. Keep the repo's `vercel.json`.
3. Run steps 2, 3, 6, 7 and 8 above. The editor's database already holds her version; no need to write it.

## Before deploying
Deploying changes the public site. Get Julia's go-ahead unless she has asked for the change to go live.
