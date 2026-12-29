# Bauson Documentation

Unified API reference for Bauson on Bale, Rubika, and Soroush.

The reference files are shared: there are no separate documentation folders for each platform. Items with the same name are documented once, and each entry identifies the platforms that implement it.

## Reference

| File | Description |
|---|---|
| [methods.md](methods.md) | All public `BotClient` methods, deduplicated, with parameter tables (including types and defaults), examples, and support matrices |
| [models.md](models.md) | Model classes declared by each platform |
| [filters.md](filters.md) | Filter factories, platform support, and signatures |
| [keyboards.md](keyboards.md) | Keyboard components and platform-specific constructors |
| [errors.md](errors.md) | Error reference retained from the supplied Bale documentation |

## Supported

`Supported` lists only platforms where the relevant method or component is implemented in the supplied source. Compatibility methods that raise `NotImplementedError` are marked as `Not implemented`, not as supported.
