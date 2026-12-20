# Launch your own edition

## Preview locally

Install uv and clone the repository. Run these commands from the project root.

```sh
uv sync --locked
uv run llm-daily --dry-run --lang both
```

Open `data/dry-run/site/index.html` and check both languages.
The [sample issue](sample.md) uses fictional stories. The offline run makes
no paid model calls. A live run with `--no-publish` still incurs model costs.

## Choose a deployment

A public fork makes its archive and workflow logs public. For separate
editorial control, deploy from a dedicated repository. To start fresh,
export a reviewed commit with `git archive`, inspect the resulting files
and scan them with `gitleaks dir --redact` before creating the first commit.
Keep the license and attribution. Update repository URLs in the README,
package metadata and site builder. Never copy local environment files,
subscriber exports or production credentials.

## Start with the archive

1. Enable Actions. Set the repository variable `LLMDAILY_PUBLISHERS=archive`
   and leave delivery credentials unset. Ensure the workflow can push to
   the default branch. Check branch rules before scheduling.
2. Follow the [provider instructions](../README.md#bring-your-own-key).
   Use a dedicated key with a spending limit. Set provider and model variables
   before adding the key as an Actions secret. Adding the key enables generation
   on the next scheduled run at 02:17 UTC.
3. Run **Daily newsletter** manually on the default branch. Confirm that
   **Generate and publish** ran and a dated archive commit appeared.
   A green run can mean generation was skipped because no key was available.
4. Inspect source links, unavailable sources and token counts. Calculate daily
   cost from input and output tokens at the provider's current rates. Include
   translation and retries when estimating a monthly budget.
5. To publish the site, select GitHub Actions in Pages settings, set
   `LLMDAILY_PAGES=true` and verify the next deployment. Check the latest
   article and subscribe to `feed.xml` under the site URL in a feed reader.
   For a custom domain set `LLMDAILY_SITE_URL` to its full public base URL.

## Transition an existing newsletter

Keep the existing sender running during seven consecutive daily archive runs.
Record each day's archive commit, feed date, coverage gaps and cost. Resolve
missed issues, duplicate entries or broken links before switching.

Announce the verified site and feed through the existing service. Readers
must subscribe to the feed themselves. Keep any permitted subscriber backup
private and preserve the old archive before disabling the sender. Check for
queued mail before switching delivery systems.

If the trial fails, disable the new daily workflow and keep the old sender
active. After a successful transition, disable the old schedule, confirm
delivery has stopped and revoke retired credentials.
