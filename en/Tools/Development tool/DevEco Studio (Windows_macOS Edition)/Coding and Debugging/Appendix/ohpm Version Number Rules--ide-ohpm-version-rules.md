---
title: "ohpm Version Number Rules"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-version-rules
fileName: ide-ohpm-version-rules
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Appendix"
updated: "2026-12-03 06:51:10"
---
# ohpm Version Number Rules

The version numbers of third-party packages managed by ohpm follow [Semantic Versioning 2.0.0](https://semver.org/) (SemVer 2.0.0) rules.

#### Version Number Format

```
Format: Major version number.Minor version number.Patch version number[-Pre-release version number][+Build information], for example, 1.0.0-PRERELEASE+BUILD.
```

- Major version number (MAJOR): Non-negative integer within the range [0, 2147483647]. It must be incremented when incompatible code changes are introduced, with MINOR and PATCH reset to zero.
- Minor version number (MINOR): Non-negative integer within the range [0, 2147483647]. It must be incremented upon introduction of new features, with PATCH reset to zero.
- Patch version number (PATCH): Non-negative integer within the range [0, 2147483647]. It must be incremented when developers fix bugs or vulnerabilities.
- Pre-release version number (PRERELEASE, optional): ASCII letters, digits, and hyphens (-) separated by hyphens (-) and dots (.). Spaces are not allowed. It is used to identify an unstable pre-release version (such as alpha or beta). Examples: 1.0.0-alpha and 1.0.0-beta.
- Build information (BUILD, optional): ASCII letters, digits, and hyphens (-) separated by plus signs (+) and dots (.). Spaces are not allowed. It is used to record additional information (such as timestamps) during compilation or build. It does not affect the version priority (during version comparison). Example: 1.0.0+20250415.

#### Format Constraints

- Standard version number: x.y.z. The standard version number can contain exactly three numeric components, and leading zeros are not allowed in any component. For example, 1.0.0, 2147483647.0.0, and 5.2.2147483647 are correct, but 01.0.1, 1.0.0.0, -1.0.01, 2147483648.0.0, and 5.2.2147483648 are incorrect.
- Pre-release version: x.y.z-PRERELEASE. If the identifier after the dot (.) in PRERELEASE is a digit, leading zeros are forbidden. For example, 1.0.0-beta.10 is correct, but 1.0.0-beta.01 is incorrect.
- Empty identifier: At least one identifier is required. For example, 1.0.0-rc is valid, but 1.0.0- is invalid.

#### Special Version Examples

- 0.1.0: initial development version with unstable APIs. (The software whose major version number is 0 (format: 0.y.z) is in the initial development phase and is considered as an unstable version.)
- 1.0.0: first stable version with finalized APIs.
- 1.0.0-beta.1: pre-release version for the main version upgrade.

#### Version Comparison Rules

During version comparison, first compare the standard version number (that is, the major version number, minor version number, and patch version number). The priorities in descending order are as follows: **MAJOR**, **MINOR**, and **PATCH**.

- Compare numeric values level by level.
  - If the major versions are different, compare the major versions, for example, 1.0.0 < 2.0.0.
  - If the major versions are the same, compare the minor versions, for example, 1.1.0 < 1.2.0.
  - If both the major and minor versions are the same, compare the patch versions, for example, 1.1.1 < 1.1.2.
- The missing field is considered as 0. For example, 1.2 is equivalent to 1.2.0, and 1 is equivalent to 1.0.0.

#### Rules for Comparing Standard Versions with Pre-Release Versions

The comparison methods for standard versions and pre-release versions are as follows:

- Fixed version comparison
  - Versions are prioritized in the order: major > minor > patch. When version numbers differ, compare values at the same level. For example, 1.0.2-snapshot > 1.0.0. For details, see example 3.
  - If the standard versions are the same, the priority of the pre-release version is lower than that of the standard version. For example, 1.0.0-snapshot < 1.0.0.

- Range version comparison
  - If both pre-release and standard versions exist in the repository, and the dependency is configured with a standard version range (for example, >=1.0.0), the version to be installed will be selected from the available standard versions. Specifically, the latest standard version satisfying the range will be installed. If no qualifying standard version exists, the latest pre-release version satisfying the range will be installed instead. For details, see example 1.
  - If both pre-release and standard versions exist in the repository, and the dependency is configured with a pre-release version range (for example, >=1.0.0-snapshot), the version to be installed will be selected from the available standard versions. Specifically, the latest standard version satisfying >=1.0.0 will be installed. If no qualifying standard version exists, the latest pre-release version satisfying >=1.0.0-snapshot will be installed instead. For details, see examples 4 and 5.
  - If only pre-release versions exist in the repository, and the dependency is configured with a standard version range (for example, >=1.0.0), the version to be installed will be selected from the available pre-release versions. Specifically, the latest pre-release version satisfying the range will be installed. For details, see example 2.
  - If only pre-release versions exist in the repository, and the dependency is configured with a pre-release version range (for example, >=1.0.0-snapshot), the version to be installed will be selected from the available pre-release versions. Specifically, the latest pre-release version satisfying the range will be installed. For details, see example 6.

```
// Example 1
> Available versions of dependency liba in the repository: ['1.0.0-snapshot.1', '1.0.0-snapshot.2', '1.0.0', '2.0.0-snapshot.1', '2.0.0-snapshot.2', '2.0.0', '3.0.0-snapshot.1', '3.0.0-snapshot.2']
> If the entry module depends on liba, the configuration in the oh-package.json5 file of the entry module is as follows: {
  "name": "entry",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "Index.ets",
  "license": "Apache-2.0",
  "dependencies": {
    "liba": ">=1.0.0"
  }
}
> The liba version installed via ohpm install is 2.0.0.

// Example 2
> Available versions of dependency liba in the repository: ['1.0.0-snapshot.1', '1.0.0-snapshot.2', '2.0.0-snapshot.1', '2.0.0-snapshot.2']
> If the entry module depends on liba, the configuration in the oh-package.json5 file of the entry module is as follows: {
  "name": "entry",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "Index.ets",
  "license": "Apache-2.0",
  "dependencies": {
    "liba": ">=1.0.0"
  }
}
> The liba version installed via ohpm install is 2.0.0-snapshot.2.

// Example 3
> Available versions of dependency liba in the repository: ['1.0.0', '1.0.2-snapshot', '2.0.0-snapshot.1', '2.0.0-snapshot.2']
> If the entry module depends on liba, the configuration in the oh-package.json5 file of the entry module is as follows: {
  "name": "entry",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "Index.ets",
  "license": "Apache-2.0",
  "dependencies": {
    "liba": "^1.0.0"
  }
}
> If the project depends on liba,
the configuration in the oh-package.json5 file of the project is as follows: {
  "modelVersion": "x.0.0",
  "description": "Please describe the basic information.",
  "dependencies": {
    "liba": "1.0.2-snapshot"
  }
}
> The liba version installed via ohpm install is 1.0.2-snapshot.

// Example 4
> Available versions of dependency liba in the repository: ['1.0.0-snapshot', '1.0.0']
> If the entry module depends on liba, the configuration in the oh-package.json5 file of the entry module is as follows: {
  "name": "entry",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "Index.ets",
  "license": "Apache-2.0",
  "dependencies": {
    "liba": ">=1.0.0-snapshot"
  }
}
> The liba version installed via ohpm install is 1.0.0.

// Example 5
> Available versions of dependency liba in the repository: ['0.0.1','1.0.0-snapshot', '1.0.1-snapshot']
> If the entry module depends on liba, the configuration in the oh-package.json5 file of the entry module is as follows: {
  "name": "entry",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "Index.ets",
  "license": "Apache-2.0",
  "dependencies": {
    "liba": ">=1.0.0-snapshot"
  }
}
> The liba version installed via ohpm install is 1.0.1-snapshot.

// Example 6
> Available versions of dependency liba in the repository: ['1.0.0-snapshot.1', '1.0.0-snapshot.2', '2.0.0-snapshot.1', '2.0.0-snapshot.2']
> If the entry module depends on liba, the configuration in the oh-package.json5 file of the entry module is as follows: {
  "name": "entry",
  "version": "1.0.0",
  "description": "Please describe the basic information.",
  "main": "Index.ets",
  "license": "Apache-2.0",
  "dependencies": {
    "liba": ">=1.0.0-snapshot"
  }
}
> The liba version installed via ohpm install is 2.0.0-snapshot.2.
```

#### Pre-Release Version Comparison Rules

When the major, minor, and patch version numbers are identical, the precedence between versions is determined by their pre-release identifiers. Identifiers separated by dots (.) are compared sequentially from left to right, according to the following rules:

- Numeric identifiers: Compare numerically.
  Example: comparing 2.0.0-beta.2 with 2.0.0-beta.11. Since the standard versions (2.0.0) are identical, compare the pre-release identifiers sequentially: the first identifiers (beta) are the same; the second identifiers are numeric (2 and 11). Since 2 < 11, the result is 2.0.0-beta.2 < 2.0.0-beta.11.
- Non-numeric identifiers: Compare lexicographically in ASCII order.
  Example: comparing 4.0.0-beta.2 with 4.0.0-rc.1. Since the standard versions (4.0.0) are identical, compare the pre-release identifiers: the first character 'b' comes before 'r' in lexicographical order, so 4.0.0-beta.2 < 4.0.0-rc.1.
- Numeric identifiers have lower precedence than non-numeric identifiers.
  Example: 1.0.0-1 < 1.0.0-a.
- Identifier count: A version with more identifiers has higher precedence.
  Example: 3.0.0-alpha < 3.0.0-alpha.1.
- Identifiers separated by multiple hyphens (-) are treated as a single unit during version comparison.
  Example: comparing 2.1.0-100-1002 with 2.1.0-1001-001. Since the standard versions (2.1.0) are identical, compare the pre-release identifier segments (100-1002 and 1001-001) character by character from left to right following the ASCII lexicographical order: the fourth character '-' has a smaller ASCII value than '1'. Therefore, the result is 2.1.0-100-1002 < 2.1.0-1001-001.

#### Version Range Operators

#### Caret (^)

The caret operator (^) fixes the major version number while allowing upgrades to the latest version within the same major version. When the major version is 0, it fixes the first non-zero version number from the left. It can be used for automatically receiving upgrades for the current major version.

```
// Examples
^1.2.301 is equivalent to: 1.2.301 <= Version < 2.0.0. // Fixes the major version: 1 remains unchanged.
^0.2.301 is equivalent to: 0.2.301 <= Version < 0.3.0. // Fixes the first non-zero version from left: minor version 2 remains unchanged.
^0.0.301 is equivalent to: 0.0.301 <= Version < 0.0.302. // Fixes the first non-zero version from left: patch version 301 remains unchanged.
```

Since OHPM v5.0.11 (DevEco Studio 5.0.7.210), the caret operator (^) consistently locks the major version only. It no longer pins the leftmost non-zero version segment.

```
// Examples after caret (^) semantic unification
^1.2.301 is equivalent to: 1.2.301 <= Version < 2.0.0. // Fixes the major version: 1 remains unchanged.
^0.2.301 is equivalent to: 0.2.301 <= Version < 1.0.0. // Fixes the major version: 0 remains unchanged.
^0.0.301 is equivalent to: 0.0.301 <= Version < 1.0.0. // Fixes the major version: 0 remains unchanged.
```

#### Tilde (~)

The tilde operator (~) fixes both the major and minor version numbers while allowing upgrades to the latest patch version within the specified *major*.*minor* range. It can be used for receiving only patch updates (bug fixes) while avoiding minor or major version upgrades.

```
// Examples
~1.2.301 is equivalent to: 1.2.301 <= Version < 1.3.0. // Fixes the major and minor version numbers: 1.2 remains unchanged.
~1.2 is equivalent to ~1.2.0, which means: 1.2.0 <= Version < 1.3.0. // Fixes the major and minor version numbers: 1.2 remains unchanged.
~1 is equivalent to ~1.x, which means: 1.0.0 <= Version < 2.0.0-0. // Fixes the major version number: 1 remains unchanged (special case).
~0.10.100 is equivalent to: 0.10.100 <= Version < 0.11.0. // Fixes the major and minor version numbers: 0.10 remains unchanged.
~0.0 is equivalent to: 0.0.0 <= Version < 0.1.0. // Fixes the major and minor version numbers: 0.0 remains unchanged.
~0 is equivalent to 0.x, which means: 0.0.0 <= Version < 1.0.0-0. // Fixes the major version number: 0 remains unchanged (special case).
```

#### Hyphen (-)/Ellipsis (...)

The hyphen (-) and ellipsis (...) are used to specify a continuous version range that includes both the start and end versions (with spaces required before and after these symbols in the expression). Of the two, the hyphen (-) is recommended due to its broader support across toolchains. This notation is suitable for defining a closed range and simplifying version expressions.

```
// Examples
1.0.1 - 2.1.1 is equivalent to: 1.0.1 <= Version <= 2.1.1
1.0.1 ... 2.1.1 is equivalent to: 1.0.1 <= Version <= 2.1.1
// Example with an incomplete start version
1.1 - 2.1.0 is equivalent to: 1.1.0 <= Version <= 2.1.0
// Examples with an incomplete end version
1.1.0 - 2.1 is equivalent to: 1.1.0 <= Version < 2.2.0-0
1.1.0 - 2 is equivalent to: 1.1.0 <= Version < 3.0.0-0
```

#### Comparison Operators (>, <, >=, <=, and =)

Comparison operators (>, <, >=, <=, and =) are used to match version ranges literally. For example, ">1.2.0" means the version must be higher than 1.2.0.

#### Wildcard and Logical Operators

#### Wildcard Operators (x and *)

Wildcard operators (x and *) indicate matching any value, typically used to omit fields and simplify range definitions.

```
// Examples
1.x is equivalent to: 1.0.0 <= Version < 2.0.0, that is, ^1.0.0.
1.1.x is equivalent to: 1.1.0 <= Version < 1.2.0, that is, ~1.1.0.
```

#### Logical AND (Space)

When multiple range conditions are separated by spaces, they are combined with an implicit logical AND, that is, all conditions must be satisfied.

```
// Example
>=1.0.101 <2.0.100 is equivalent to: 1.0.101 <= Version < 2.0.100.
```

#### Logical OR (||)

The logical OR operator (||) combines multiple version ranges (the union of version ranges that satisfy any one of the conditions).

```
// Example
^1.0.101 || ^2.0.100 is equivalent to: 1.0.101 <= Version < 2.0.0 or 2.0.100 <= Version < 3.0.0.
```
