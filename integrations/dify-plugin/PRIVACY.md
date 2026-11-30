# Privacy policy

This plugin connects Dify to [BrewPage](https://brewpage.app), a hosting service
run by the plugin's author. It does not collect, store or log any user data of its own.

## What the plugin sends

- **Publish HTML or Markdown page**: the content, format, optional title,
  visibility and lifetime you pass to the tool.
- **Upload file**: the file bytes, file name and type, visibility and lifetime.
- The optional owner token from the plugin settings, as the `X-Owner-Token`
  header.

Everything is sent over HTTPS only to `https://brewpage.app/api`. The plugin
sends no data to any other third party. Dify itself downloads an uploaded file
from your Dify instance before the plugin sends it on.

## What BrewPage stores

BrewPage stores the published content until it expires (you set the lifetime)
or until you delete it with the manage link. Private publications are unlisted
and not indexed, but anyone who has the link can open them. Public publications
are listed in the BrewPage gallery and can be indexed by search engines: never
publish secrets or personal data as public. BrewPage processes request metadata
such as the IP address for rate limits and abuse protection, as described in the
[BrewPage privacy policy](https://brewpage.app/privacy) and
[terms](https://brewpage.app/terms).

## Credentials

The owner token and the returned manage link give full control of your
publications. The plugin returns them to your Dify app as tool output; keep
them private.

## Contact

[info@brewpage.app](mailto:info@brewpage.app)
