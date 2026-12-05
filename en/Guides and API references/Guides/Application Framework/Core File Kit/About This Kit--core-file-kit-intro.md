---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/core-file-kit-intro
fileName: core-file-kit-intro
lang: en
section: "Guides and API references > Guides > Application Framework > Core File Kit"
updated: "2026-12-02 11:49:42"
---
# About This Kit

Core File Kit provides capabilities for accessing and managing application files and user files. You can use the APIs provided by Core File Kit to manage, search for, and back up different types of files efficiently.

#### Overview

In Core File Kit, the files are classified into the following types based on the file owner:

- [Application files](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-overview): files of an application, including the installation files, resource files, and cache files of the application.
- [User files](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/user-file-overview): files of a user who has logged in to the device. User files include the user's images, videos, audio clips, and documents.
- System files: files irrelevant to applications and users. System files include public libraries, device files, and system resource files. The system files do not need to be managed by developers and are not described in this document.

The file systems can be classified into the following types based on the file storage location (location of the data source):

- Local file system: allows access to the files stored on a device and its external storage devices (such as USB flash drives and removable hard drives). The local file system is the most basic file system and is not described in this document.
- [Distributed file system](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/distributed-fs-overview): allows access to files across devices, which include not only the local device and its external storage devices, but also the devices connected over a computer network.
- [Device-cloud file sync](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloud-sync-file-overview): provides a unified file system that integrates device and cloud capabilities, delivering a consistent file synchronization and cross-device access experience for users and applications.

**Figure 1** File classification model

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/49/v3/_vEXoAXfRJaXt3Sjsd3XSw/en-us_image_0000002800269594.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=777A1DE01683317500B424F5AE5732E70D7A431304CEF8ADBFD54D7BBFD2A115)

Core File Kit provides high-performance [compression and decompression capabilities](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/archive-overview), which are classified into the following types based on usage scenarios:

- File archive compression: Supports file- and directory-level archive compression and decompression.
- Streaming compression: Supports streaming data compression and decompression.
- Buffer compression: Supports buffer data compression and decompression.

Core File Kit also provides [Cloud Disk Foundation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/clouddisk-overview) for cloud-synchronized folders. It maps cloud files to local placeholder files and supports sync root management, file change monitoring and synchronization state management, placeholder file lifecycle management, and on-demand hydration and dehydration.

#### When to Use

You can use Core File Kit in any of the following scenarios:

- Access to and share of application files
- Backup and restore of application data
- Operations for selecting and saving user files
- File compression and decompression
- Cross-device file access and sharing

#### Available Capabilities

- Accessing application files, including viewing, creating, reading, writing, deleting, moving, and copying an application file, and obtaining attributes of an application file.
- Uploading application files to a network server and downloading network resource files from a network server to the local application file directory.
- Obtaining the storage space of an application, and the total and available space of a file system.
- Sharing application files to other applications and using the files shared by other applications.
- Accessing the data backup and restore framework to customize data backup and restore behaviors, such as whether to allow backup and restore and specifying the data to be backed up, by modifying the configuration file.
- Accessing and managing user files with the user file access framework. For example, selecting and saving user files.
- Accessing and copying files across devices.
- File and directory archive compression and decompression, as well as streaming and buffer data compression and decompression.
- Supports comprehensive cloud synchronization with real-time synchronization status callbacks, helping reduce local storage usage, as well as full-lifecycle version management.
- Enabling cloud disk applications to create cloud-synchronized folders that map cloud files to local placeholder files, with sync root management, file change monitoring and synchronization state management, placeholder file lifecycle management, and on-demand hydration and dehydration.

#### Features

- Sandbox isolation:
  Each application has a dedicated [sandbox directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory) in the internal storage. The sandbox directory is a collection of the [application file directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory#application-file-directory-and-application-file-path) and the system files required for application running. The sandbox feature stands out with the following advantages:
  - Isolation: The application sandbox provides a completely isolated environment to ensure secure access to application files.
  - Security: The application sandbox defines the minimum data visible to each application, which protects application file security.
- Application share:
  Files can be shared between applications by uniform resource identifier (URI) or file descriptor (FD). The application share feature has the following advantages:
  - Portability: Files can be easily shared between applications, without the need for the user to switch between different applications.
  - High efficiency: Files can be quickly transferred between applications, which eliminates redirections and the waiting time.
  - Data consistency: File share between applications ensures data integrity and consistency, preventing data corruption or loss during transmission.
  - Security: File share between applications prevents files from being illegally obtained or tampered with. In addition, authorized file access further enhances file security.
- Device-cloud sync:
  Supports comprehensive cloud synchronization and flexible file caching, with the following benefits:
  - Seamless experience: provides the same file operation experience as local file operations.
  - Incremental upload: uploads only changed data (new or modified file chunks), without transferring the entire file.
  - Differential caching: caches only changed file chunks on the local device, rather than the entire file.

#### Working Principles

#### Application File Access Framework

The application file access framework is implemented through [ohos.file.fs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs). You do not need to care about the internal implementation. For details about the basic file operation APIs, see [Available APIs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-access#available-apis).

#### User File Access Framework

You can use the user file access framework to access and manage user files. This framework leverages the ExtensionAbility of HarmonyOS to provide a set of methods and interfaces for accessing user files.

**Figure 2** User file access framework

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c9/v3/-KaGf4jHShu1GwxEtQ4kPg/en-us_image_0000002800109658.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=8256459136D08C4708B984181DFE032A8204198135F4A5E8C2FA81C4AC54DDF6)

- The file access client (a system application or third-party application) can access user files, for example, select a photo or save multiple documents, by starting the **FilePicker** application.
- **FilePicker**: a system prebuilt application that allows a client to select and save user files without any permission. For details, see [Selecting User Files](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/select-user-file).
- **FileManager**: You can also develop your own file picker or file manager application as required. This feature is not available to third-party applications.
- The user file access framework provides the following functional modules:
  - File Access Helper: provides APIs for the FileManager and FilePicker to access user files.
  - File Access ExtensionAbility: implements file access via the following services:
    - UserFileManager: implements management of the files on the built-in storage based on the File Access ExtensionAbility framework.
    - ExternalFileManager: implements management of the files on the external storage based on the File Access ExtensionAbility framework.

#### Related Kits

Ability Kit: The user file access framework of Core File Kit depends on the Extension capability provided by Ability Kit and is scheduled and managed by Ability Kit.

#### Emulator Support

Some capabilities of this Kit are not supported on the Emulator, as described below.

- App data backup and restore
- Distributed file system
- Device-cloud file sync

For details, please refer to [Differences Between the Emulator and the Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-specification#section1227613205203).
