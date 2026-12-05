---
title: "System Platform Requirements"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-system-platform
fileName: ide-ohpm-system-platform
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools > Using ohpm"
updated: "2026-12-03 06:50:45"
---
# System Platform Requirements

ohpm can be used on Windows, macOS, and Linux.

ohpm builds dependencies through soft links or symbolic links. Different operating systems must meet the following requirements:

**Windows**

- The type of the file system where the project code file is located must be NTFS (which is the default file system on Windows).
- When source code dependencies are used, the dependent module and its dependency module must reside on the same drive. Cross-drive dependency configuration is prohibited.

**macOS**

- The type of the file system where the project code file is located must be APFS (which is the default file system on macOS).
- If a file system (such as FAT32 or exFAT) that does not support symbolic links is mounted to macOS, symbolic links cannot be created on the file system.

**Linux**

- Common Linux file system types, such as EXT4, Btrfs, XFS, and ZFS, meet the requirements.
- Some older or simpler file systems do not support symbolic links and may fail to create or correctly resolve such links.
