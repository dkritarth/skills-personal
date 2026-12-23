---
name: freeflow-publish
version: 1.0.0
description: When the user asks to publish, host or share an HTML page, plan, mockup or dashboard as a link.
repository: https://github.com/dkritarth/FreeFlow
allowed-tools: [Read, Write, Edit, Bash]
---

# FreeFlow Publish

Publish a single self-contained HTML file to a FreeFlow edge Worker with `dkraft-publish` and return the live URL. Source: [https://github.com/dkritarth/FreeFlow](https://github.com/dkritarth/FreeFlow).

## 1. Check the HTML file

Put all CSS and JS inline or load them from a CDN. FreeFlow serves raw HTML from Workers KV with no build step and no relative local assets. Confirm the `.html` file exists on disk and has no broken relative asset paths.

When generating a new HTML file, read [references/template-patterns.md](references/template-patterns.md) for layout components.

## 2. Check credentials

Verify that `DK_PUBLISH_KEY` (`SECRET_API_KEY` bearer token) and `DK_PUBLISH_URL` (for example `https://freeflow.<account>.workers.dev`) are set:

```bash
test -n "$DK_PUBLISH_KEY" && test -n "$DK_PUBLISH_URL" && echo "Credentials configured"
```

If `DK_PUBLISH_URL` is unset, point the user to the [FreeFlow README](https://github.com/dkritarth/FreeFlow#quick-start) to deploy the Worker first. If either variable is missing, stop and ask the user to set it. Never log or echo the secret key.

## 3. Publish

Run the CLI:

```bash
npx freeflow-dkraft-publisher path/to/file.html
```

If installed globally, run `dkraft-publish path/to/file.html`. To require a numeric PIN, run `npx freeflow-dkraft-publisher path/to/file.html --secure 1234`.

Confirm the CLI exits 0 and prints `https://<domain>/d/<id>`. Return that URL directly to the user.

If the upload fails, read [references/troubleshooting.md](references/troubleshooting.md) to match the exact error string and apply its fix.
