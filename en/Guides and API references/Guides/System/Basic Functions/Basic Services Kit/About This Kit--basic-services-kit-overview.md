---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/basic-services-kit-overview
fileName: basic-services-kit-overview
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Basic Services Kit"
updated: "2026-12-02 11:52:40"
---
# About This Kit

Basic Services Kit provides basic capabilities for application developers, from pasteboard read/write, file upload/download, file compression, file printing, inter-process/inter-thread communication, to device and application account management.

#### When to Use

Basic Services Kit provides developers with a variety of basic capabilities to meet development requirements in different scenarios.

Typical usage scenarios:

- Pasteboard read/write
  - Intra-device copy and paste: For example, copy a piece of text in application A and paste it to another application.
  - Cross-device copy and paste: For example, copy a piece of text in a browser on device A and paste it to a notes application on device B.
- File upload and download
  - Upload and download in the foreground: usually involves small data volume and real-time feedback. Examples: send social media posts (such as images and short videos), share files with friends, and save images to the local device.
  - Upload and download in the background: usually involves large data volume and resumable transfers. Examples: cloud-device data synchronization and movie download.
- Inter-process/Inter-thread communication
  - Inter-process communication: For example, an ExtensionAbility sends events to the main process.
  - Inter-thread communication: For example, after processing a network request, the worker thread transfers the event back to the UI main thread.

#### Capability Scope

Depending on different use cases, this kit provides the following capabilities:

- Data file processing
  - Pasteboard: provides the copy and paste support. You can use the provided APIs to operate pasteboard content of the plain text, HTML, URI, pixel map, and other types.
  - Compression: provides APIs for file compression and decompression.
  - Print: provides APIs for basic print operations, for example, transferring files for printing and setting printing parameters.
  - Upload and download: provides basic upload, download, and background transmission agent capabilities.
  - Selection service: Provides selection information listening and selection window management capabilities.
- Inter-process/Inter-thread communication
  - Common event: provides inter-process communication capabilities, including the capabilities to publish, subscribe to, and unsubscribe from common events. For details about the development guide, see Introduction to Common Events.
  - Emitter: provides intra-thread communication capabilities, including the capabilities to publish, subscribe to, and unsubscribe from custom events. For details about the development guide, see Using Emitter for Inter-Thread Communication.
- Device management
  - Device information: provides APIs for querying product information, such as the device type, device brand, product series, and product version.
  - Data item settings: provides APIs for setting data items, such as airplane mode and explore by touch.
  - Battery information: provides APIs for querying the battery information.
  - Power management: provides system power management capabilities, such as querying the screen status.
  - Running lock: provides APIs for creating, querying, holding, and releasing running locks.
  - Thermal management: provides thermal management capabilities, such as thermal level query.
  - USB management: provides USB device management capabilities, including USB device list query, bulk data transfer, control transfer, and permission control. For details about the development guide, see USB Service Development Overview.
- Others:
  - Application account management: provides application account management and data management capabilities. For details, see Managing Application Accounts.
  - Public callback information: defines the public callback types of ArkTS APIs, including the common and error callbacks.
  - Time and time zone: provides APIs for obtaining the system time and time zone.

#### Relationship with Other Kits

- [ArkTS Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-overview): [Multithreaded concurrency (TaskPool and Worker)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-thread-concurrency-overview) in ArkTS Kit needs to use Emitter in this kit for inter-thread communication.
- [Ability Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/abilitykit-overview): Common events in this kit are required for inter-process communication in Ability Kit.
- [Core File Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/core-file-kit-intro): Core File Kit provides file access and management capabilities. You can use Core File Kit for application file access, file sharing, and data backup and restore, and use this kit to implement file compression, file upload and download, and file printing.
