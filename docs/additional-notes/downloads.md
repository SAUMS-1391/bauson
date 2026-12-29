# Downloads and File Handling

Bauson exposes platform-specific file lookup and download helpers. A file ID, a file metadata object, a remote URL, and a local path are different things.

## File Workflow

A typical platform file workflow is:

1. Receive a media update.
2. Read the media object's file identifier.
3. Ask the platform API for file metadata.
4. Obtain the platform download URL or path.
5. Download the bytes to an application-controlled destination.
6. Validate the downloaded content before using it.

The exact fields and method names depend on the platform model.

## `get_file()`

The clients expose `get_file()` with platform-specific response models.

- Bale returns a Bot API-style file object.
- Rubika returns its `FileInfo` model.
- Soroush Plus returns its `File` wrapper.

Inspect the selected platform's model reference for the returned fields.

## `download_file()`

Bale and Soroush Plus expose a helper with the general form:

```python
await bot.download_file(
    file=file_id,
    destination="downloads/file.bin",
    count_synchronic=3,
)
```

The helper can accept one file or a list/tuple of files. When multiple files are supplied, destinations can be a matching list of paths or a directory.

`count_synchronic` must be a positive integer and controls concurrent downloads.

Rubika has a different file transfer workflow and should be checked against its platform reference rather than assumed to accept the exact same file object.

## `download()`

The clients that expose `download()` accept one URL or a non-empty list/tuple of URLs and can download them concurrently.

The destination argument differs in name between clients (`file_name` or equivalent). For multiple URLs, provide one destination filename per URL where required.

## URL Validation and SSRF Considerations

The current download implementations include URL validation, but the exact protections differ by platform.

### Bale

The Bale `_download_one()` implementation:

- Requires an absolute HTTPS URL.
- Rejects embedded username/password credentials.
- Resolves the hostname before connecting.
- Rejects the URL if any resolved address is not globally routable.
- Disables HTTP redirects for the download request.

This is an important SSRF defense, but it is not a substitute for application-level validation or a security review of every URL-producing path.

### Rubika

The Rubika download helper requires HTTPS and rejects credentials in the URL. It also validates destination names so that callers provide filenames rather than arbitrary paths.

Do not assume the Bale DNS/IP checks or redirect behavior are identical in Rubika.

### Soroush Plus

The Soroush Plus client validates URL scheme and file path/destination constraints in its download workflow. Review the current implementation before treating it as equivalent to Bale's public-IP validation.

## Safe Destination Handling

Even when a URL is validated, an unsafe destination path can overwrite files or write outside the intended directory.

Recommended application rules:

1. Choose a fixed download directory controlled by the application.
2. Treat user-supplied filenames as untrusted.
3. Generate your own destination names where possible.
4. Reject path separators and traversal segments when a filename-only value is expected.
5. Enforce a maximum file size in application logic if your workflow requires one.
6. Validate the actual file content, not just its extension or declared MIME type.
7. Avoid opening downloaded files with privileged tools or executing them.

## Validate Media Before Processing

A file extension is not proof of content type. For sensitive workflows, inspect the bytes using a suitable parser or content-signature library and enforce limits appropriate to your application.

Do not trust a user-provided URL, filename, MIME type, or file ID as an authorization decision.

## Concurrency

`count_synchronic` controls the number of concurrent file downloads. Higher values can increase throughput but also increase memory, bandwidth, and remote-service pressure.

Start with a small value and tune using measurements.

## Temporary Files and Cleanup

For temporary processing:

- Use a dedicated temporary directory.
- Clean up files after processing.
- Avoid using predictable names shared by concurrent requests.
- Do not expose server filesystem paths in user-facing error messages.

## Important Distinction

Bauson's built-in URL checks reduce certain SSRF risks in the code paths where they are implemented. They do not guarantee that every application-specific URL fetch, proxy, redirect, or file-processing step is safe. Review the exact platform implementation and apply defense in depth.
