# Change Log

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog] and this project adheres to [Semantic Versioning].

<!--
GitHub MD Syntax:
https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax

Highlighting:
https://docs.github.com/assets/cb-41128/mw-1440/images/help/writing/alerts-rendered.webp

> [!NOTE]
> Highlights information that users should take into account, even when skimming.

> [!TIP]
> Optional information to help a user be more successful.

> [!IMPORTANT]
> Crucial information necessary for users to succeed.

> [!WARNING]
> Urgent info that needs immediate user attention to avoid problems.

> [!CAUTION]
> Advised about risks or negative outcomes of certain actions.
-->

## [In Development] - Unreleased

<!--
Section Order:

### Added
### Fixed
### Changed
### Deprecated
### Removed
### Security
### Miscellaneous
-->

<!-- Your changes go here -->

### Changed

- Use AA template tag for Django SRI compatibility

## [1.3.0] - 2026-12-07

### Changed

- Translations updated

### Removed

- Support for Python 3.11

## [1.2.1] - 2026-10-06

### Changed

- Translations updated

## [1.2.0] - 2026-08-04

### Changed

- Use `pk` instead of `id` when referring to the primary key of a model instance, since `id` is not guaranteed to be the primary key in Django.
- CSS modernized (If you have an older browser that can't handle the new CSS, update your browser…)
- Translations updated

## [1.1.0] - 2026-07-07

### Added

- Support for Python 3.14

### Changed

- Use AA's new proxy models
- Translations updated

## [1.0.0] - 2026-06-07

> [!IMPORTANT]
>
> **This version needs Alliance Auth v5!**
>
> Please make sure to update your Alliance Auth instance **before** you install this
> version, otherwise an update to Alliance Auth will be pulled in unsupervised.

### Removed

- Support for Alliance Auth v4

## [0.0.5] - 2026-06-02

### Fixed

- Grammar - No space before ellipsis

### Changed

- Modular providers
- Translations updated

## [0.0.4] - 2026-05-05

### Changed

- Translations updated

### Miscellaneous

- Ready for Alliance Auth v5

## [0.0.3] - 2026-04-07

### Changed

- Translations updated

## [0.0.2] - 2026-03-11

### Changed

- Move away from `django.utils.datetime_safe` in preparation for Alliance Auth v5

## [0.0.1] - 2026-03-03

Initial Release

<!-- Links to be updated upon release -->

[0.0.1]: https://github.com/ppfeufer/aa-permission-management/commits/v0.0.1 "v0.0.1"
[0.0.2]: https://github.com/ppfeufer/aa-permission-management/compare/v0.0.1...v0.0.2 "v0.0.2"
[0.0.3]: https://github.com/ppfeufer/aa-permission-management/compare/v0.0.2...v0.0.3 "v0.0.3"
[0.0.4]: https://github.com/ppfeufer/aa-permission-management/compare/v0.0.3...v0.0.4 "v0.0.4"
[0.0.5]: https://github.com/ppfeufer/aa-permission-management/compare/v0.0.4...v0.0.5 "v0.0.5"
[1.0.0]: https://github.com/ppfeufer/aa-permission-management/compare/v0.0.5...v1.0.0 "v1.0.0"
[1.1.0]: https://github.com/ppfeufer/aa-permission-management/compare/v1.0.0...v1.1.0 "v1.1.0"
[1.2.0]: https://github.com/ppfeufer/aa-permission-management/compare/v1.1.0...v1.2.0 "v1.2.0"
[1.2.1]: https://github.com/ppfeufer/aa-permission-management/compare/v1.2.0...v1.2.1 "v1.2.1"
[1.3.0]: https://github.com/ppfeufer/aa-permission-management/compare/v1.2.1...v1.3.0 "v1.3.0"
[in development]: https://github.com/ppfeufer/aa-permission-management/compare/v1.3.0...HEAD "In Development"
[keep a changelog]: http://keepachangelog.com/ "Keep a Changelog"
[semantic versioning]: http://semver.org/ "Semantic Versioning"
