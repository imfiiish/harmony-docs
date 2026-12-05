---
title: "Version Format Update Notes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/version-number-26
fileName: version-number-26
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0"
updated: "2026-09-14 03:12:04"
---
# Version Format Update Notes

The version number of the HarmonyOS development suite is described using the API version. You can query the API version in **Settings** of a device running HarmonyOS.

Since API version 26.0.0, the API version number has been unified to the [Semantic Versioning (SemVer)](https://semver.org/) format (**X.Y.Z**), replacing the previous format. This change aims to:

- Unify the version numbering system of the HarmonyOS development suite (API version) and its base OpenHarmony.
- Provide clearer version positioning, reflecting the concepts of major and minor versions and upgrade suggestions.
- Comply with the industry-standard semantic versioning (SemVer) specifications.

After the API version number format is changed, the code related to API compatibility determination in the application also needs to be optimized. For details, see [Application Compatibility](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/app-compatibility).

#### Semantic Versioning Format for 26.0.0 and Later

The API version number complies with the [Semantic Versioning (SemVer)](https://semver.org/) specifications and is in the format of X.Y.Z.

**Format definition**:

```
X.Y.Z
```

**Field description**:

| Field | Description |
| --- | --- |
| X: major version number | Contains a large number of new features and important changes. The changes may include API modifications, and you need to modify your developed apps for adaptation. |
| Y: minor version number | Contains new features. In principle, backward compatibility is maintained. However, incompatible changes may be introduced due to major security risks or key experience issues. Detailed change descriptions will be provided in the version description. |
| Z: release version number | Fixes bugs and makes minor improvements to ensure backward compatibility. |

Format example:

The following version numbers are only examples and do not represent the subsequent version plan.

- 26.0.0: The first version that fully uses the semantic versioning system.
- 26.0.1: A revision of 26.0.0, including bug fixes.
- 26.1.0: A minor version upgrade of 26.0.0, including new features.
- 27.0.0: A major version upgrade, including significant changes.

#### Format Description for Versions Earlier Than 26.0.0

In versions earlier than 26.0.0, the API version number is in the

X.Y.Z(N)

format, where:

- X: Major version number, which ranges from 1 to 99 and indicates a major API version update.
- Y: Minor version number, which ranges from 0 to 99 and indicates a minor API version update.
- Z: Release version number, which ranges from 0 to 99 and indicates a minor API update.
- N: OpenHarmony base API level, which ranges from 1 to 99.
