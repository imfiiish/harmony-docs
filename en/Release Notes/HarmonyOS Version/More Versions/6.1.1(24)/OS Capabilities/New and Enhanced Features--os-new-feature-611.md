---
title: "New and Enhanced Features"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/os-new-feature-611
fileName: os-new-feature-611
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.1.1(24) > OS Capabilities"
updated: "2026-09-14 03:12:07"
---
# New and Enhanced Features

#### 6.1.1(24) Release

#### Ability Kit

Adds a callback that is invoked when the **AbilityStage** component manager is about to create its first ability ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#onabouttocreateability24)), and a callback that is invoked when a process starts from an application snapshot ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-abilitystage#onlaunchfromhypersnap24)).

#### ArkTS

- Adds the enableLocalHandleDetection API to ensure that tasks in the EventHandler and libuv mechanisms run within the scope, preventing memory leaks. (API Reference)
- Adds support for XmlSAXHandler in XML parsing, which defines callback methods for SAX parsing of XML text. You need to implement these callback methods to process different parts of the XML text. The callback methods are invoked at the corresponding stages of XML parsing. (API Reference)

#### ArkWeb

Adds support for obtaining the original URL of a downloaded item in the download task completion callback ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webdownloaditem#getoriginalurl24)), and support for obtaining the URL of the referrer page ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-webview-webdownloaditem#getreferrerurl24)).

#### Camera Kit

Adds a set of professional camera capabilities for photo and video modes, including the following:

- Adds support for subscribing to (ArkTS API Reference and C API Reference) and unsubscribing from (ArkTS API Reference and C API Reference) flash state change events.
- Adds support for querying and setting optical image stabilization (OIS) parameters, including querying and setting the OIS mode, and obtaining and setting offset for each axis.
  - For ArkTS APIs, see Interface (OIS) and Interface (OISQuery).
  - For C APIs, search for OIS on the capture_session.h page.
- Adds more details to the camera device definition, including the lens focal length, equivalent focal length, minimum focus distance, lens distortion parameters, intrinsic calibration parameters, physical sensor size, sensor pixel array size, and sensor color filter array pattern. Logical camera management is also supported:
  - For ArkTS APIs, search for the corresponding keywords in the CameraDevice parameter definition.
  - For C APIs, search for the corresponding keywords on the capture_session.h page.
- Adds support for managing logical cameras in the camera device definition.
  - For ArkTS APIs, see the CameraDevice parameter definition, where the isLogicalCamera parameter indicates whether a camera is a logical camera and the constituentCameraDevices parameter defines the list of physical cameras that make up the logical camera.
  - For C APIs, adds support for querying whether a camera is a logical camera, querying all physical cameras included in a logical camera, and removing all physical cameras that make up a logical camera.
- Adds enhanced camera exposure settings:
  - For ArkTS APIs, adds an auto exposure class to support auto exposure operations (API Reference), manual exposure settings (API Reference), and query capabilities for manual exposure objects (API Reference).
  - For C APIs, adds atomic capabilities for exposure operations, including querying whether a specified exposure metering mode is supported (API Reference), obtaining the current exposure metering mode (API Reference), setting the exposure metering mode (API Reference), obtaining the supported exposure time range (API Reference), setting the exposure time (API Reference), obtaining the current exposure time (API Reference), capturing exposure time change callbacks for capture sessions (API Reference), registering exposure information change event callbacks (API Reference), and unregistering exposure information change event callbacks (API Reference).
- Adds manual focus capabilities:
  - For ArkTS APIs, adds a manual focus object definition (API Reference) and query capabilities for manual focus objects (API Reference).
  - For C APIs, adds support for querying whether focus distance settings are supported (API Reference), obtaining the current focus distance (API Reference), and setting the focus distance (API Reference).
- Adds capabilities for manually setting ISO sensitivity:
  - For ArkTS APIs, adds a manual ISO object definition (API Reference) and query capabilities for manual ISO objects (API Reference).
  - For C APIs, adds support for querying the ISO sensitivity range (API Reference), obtaining the current ISO sensitivity value (API Reference), and setting the ISO sensitivity value (API Reference).
- Adds capabilities for manually setting the physical aperture:
  - For ArkTS APIs, adds a physical aperture object definition (API Reference) and query capabilities for physical aperture objects (API Reference).
  - For C APIs, adds support for obtaining the current physical aperture value (API Reference), setting the physical aperture value (API Reference), obtaining the list of supported physical apertures (API Reference), and deleting the list of supported physical apertures (API Reference).

#### MDM Kit

Adds support for adding, deleting, and querying the list of hidden settings for the current user in device settings management. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-devicesettings#devicesettingsaddhiddensettingsmenu24))

#### 6.1.1(24) Beta1

#### Ability Kit

- Adds support for obtaining the exit reason from the information fields about the last ability exit. (API Reference)
- Adds the launchElement field to the AbilityStage context. This field informs the application of the ability being loaded when AbilityStage calls onCreate, enabling dynamic resource loading. (API Reference)

#### ArkData

- Adds a synchronous method for creating a relational database or opening an existing relational database. This method blocks the thread until an RdbStore is obtained. (API Reference)

#### ArkGraphics 2D

- Adds support for applying a high dynamic range (HDR) highlight effect to component content. (API Reference)
- Adds support for the AIHDR format for videos. (API Reference)

#### ArkTS

- Adds enhanced VM maintenance and debugging capabilities:
  - Adds support for obtaining heap memory information about all VM threads, including the thread ID, thread name, heap type, and heap object size. (API Reference)
  - Adds a callback function that is triggered if heap memory usage still exceeds the warning threshold after the VM main thread completes garbage collection. (API Reference)
- Enhances the execute method of taskpool to support specifying a timeout duration for executing a task or task group. If the execution time of the task or task group exceeds the specified timeout duration, the corresponding error is thrown. (API Reference)

#### ArkUI

- Adds APIs for applications that actively integrate with App Multiplier to obtain the current split-screen state at runtime, making it easier to adjust service logic and UX animations. (API Reference)
- Supports migration of custom components across abilities. (Development Guidelines)
- Adds C APIs for multiple components: OH_ArkUI_DecorationStyleOptions, OH_ArkUI_TextDataDetectorConfig, OH_ArkUI_TextEditorSelectionMenuOptions, OH_ArkUI_TextEditorPlaceholderOptions, OH_ArkUI_TextEditorStyledStringController, OH_ArkUI_TextEditorParagraphStyle, OH_ArkUI_ShadowOptions, and OH_ArkUI_TextEditorTextStyle.
- Adds C APIs for styled strings. (API Reference)
- Adds support for dispatching events with competing policies to target UI component nodes. (API Reference)
- Adds support for obtaining the root node of the page corresponding to a UIContext. (ArkTS API Reference and C API Reference)
- Adds support for the Text component to obtain the position of the nearest character based on coordinates. (ArkTS API Reference and C API Reference)
- Adds asynchronous drag notification APIs for specifying whether to cut or copy dragged content on drop (API Reference), and whether to play the drop animation (API Reference).
- Adds the onNeedSoftkeyboard callback, allowing you to keep the soft keyboard open after focus is transferred. (ArkTS API Reference and C API Reference - NODE_ON_NEED_SOFTKEYBOARD)
- Adds the antialias attribute to CanvasRenderingContext2D and OffscreenCanvasRenderingContext2D to disable text anti-aliasing. (API Reference)
- Adds the enableStateAnimation option to the segment button to specify whether to play the system animation when the bound state variable of selectedIndexes changes. (API Reference)
- Adds nested scrolling support for the Tabs component. (API Reference)
- Adds support for watch crown rotation event listeners for JS components.
- Adds support for ellipsis at the beginning (MULTILINE_START) or in the middle (MULTILINE_CENTER) of multi-line text. (ArkTS API Reference and API Reference)
- Adds a dynamic layout container component that supports switching between layout algorithms at runtime without changing the states of child components. (Development Guidelines)
- Adds support for window management to destroy the page content (UIContent) of a window (WindowStage) on demand. (API Reference)

#### ArkWeb

- Adds support for User-Agent Client Hints in ArkWeb web requests. (API Reference)
- Adds a switch for enabling or disabling the default right-click context menu in ArkWeb. (API Reference)
- Adds support for setting a URL trustlist for webpages. Only URLs in the trustlist can be loaded or redirected to; other URLs are blocked and a warning page is displayed. (API Reference)

#### Audio Kit

- Adds support for setting independent audio session policies and behavior parameters for audio capture and audio rendering. (API Reference - Audio Capture and API Reference - Audio Rendering)
- Adds OH_MIDI C APIs, allowing applications to connect to external MIDI devices over USB or BLE, such as MIDI keyboards, electronic keyboards, and MIDI controllers. These APIs support MIDI message sending and receiving, device enumeration, and hot-plug event listening, and can be used for music creation, instrument recording and teaching, and MIDI device control. (Development Guidelines)

#### AVCodec Kit

- Adds support for encoding and decoding the Cinepak media format. (Development Guidelines)
- Adds support for filtering secure decoders by MIME type. When processing DRM-protected media resources, applications can use secure decoders that support a secure link. (Development Guidelines)

#### AVSession Kit

Adds support for setting the background playback mode, allowing applications to inform the system of whether they support background playback. The system then determines whether to display the live view capsule based on this capability. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#setbackgroundplaymode24))

#### Camera Kit

Adds support for creating a deferred preview output object, which can replace a standard preview output object in the stream during stream configuration ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-cameramanager#createdeferredpreviewoutput24)). In addition, the **Surface** for deferred preview can be configured ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-previewoutput#adddeferredsurface24)).

#### Connectivity Kit

- Adds support for obtaining Wi-Fi connection information through C APIs. (API Reference)
- Adds A2DP playback state broadcasts and SCO broadcast events. (API Reference)

#### Content Embed Kit

[New Kit] Provides framework capabilities for embedding documents across applications and enabling collaborative editing. It also encapsulates client- and server-side APIs, helping you quickly implement cross-application document embedding and collaboration. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/content-embed-kit-overview), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-contentembed))

#### Desktop Extension Kit

- Adds support for updating the content of a single top-level menu item. (API Reference)
- Adds support for updating the content of a single second-level menu item. (API Reference)
- Adds support for configuring the default icon and selected-state icon for menu items. (API Reference)

#### Device Security Kit

- Adds support for querying code signing information about signed files on the device. (Development Guidelines - ArkTS, API Reference - ArkTS, Development Guidelines - C/C++, and API Reference - C/C++)
- Adds support for tablet and PC/2-in-1 devices in digital shield. (Development Guidelines, API Reference)
- Adds system security events, including process privilege escalation, abnormal process debugging, abnormal system directory mounting, abnormal process crashes, unsigned application code, application code signature verification exceptions, driver code signature verification exceptions, illegal driver mapping of kernel memory, and abnormal kernel memory usage. (Development Guidelines - ArkTS, API Reference - ArkTS, Development Guidelines - C/C++, and API Reference - C/C++)

#### Enterprise Data Guard

- Adds application trustlist management, allowing you to specify applications that are not controlled by KIA policies. (Development Guidelines and API Reference)
- Adds support for setting the HDC authentication key between the upper and lower devices. (Development Guidelines and API Reference)
- Adds support for subscribing to or unsubscribing from print service startup events. (Development Guidelines and API Reference)
- Adds support for verifying the lock screen password in a dialog box to obtain the recovery key for resetting the lock screen password. (Development Guidelines and API Reference)

#### Form Kit

Adds the widget update reason field to the **onUpdateForm** callback. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-forminfo#formupdatereason24))

#### Image Kit

Adds a **WebP** image metadata class for storing image metadata. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-image-webpmetadata))

#### Input Kit

Enhances C API input events to provide information such as input pressure and X/Y coordinates relative to the upper-left corner of the window. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_settoucheventpressure))

#### Live View Kit

- Adds a parameter for configuring the maximum lifetime of a live view window. The system automatically ends the live view window when the preset time is reached. (API Reference)

#### Map Kit

- Adds support for displaying relevance scores in keyword search results. (API Reference)
- Adds support for selecting an administrative division level range in administrative division search. (Development Guidelines, API Reference)
- Adds support for setting the background color of Marker annotations. (API Reference)
- Adds support for reusing lower-level tiles at higher zoom levels in tile layers. (Development Guidelines and API Reference)
- Adds support for launching the offline map management page and place details in the map application. (Development Guidelines - Offline Map Management, API Reference - Offline Map Management, Development Guidelines - Place Details, and API Reference - Place Details)
- Adds support for Marker long-press event listeners. (Development Guidelines, API Reference)

#### MDM Kit

- Adds support in kiosk mode for opening the recent tasks bar with a swipe-up-and-hold gesture (ALLOW_GESTURE_CONTROL) and the side Dock with an edge-swipe-and-hold gesture (ALLOW_SIDE_DOCK). (API Reference)
- Adds support for installing and uninstalling enterprise re-signing certificates. (API Reference)
- Adds support for adding applications to the bottom shortcut bar on PC/2-in-1 devices by position index. (API Reference)

#### Media Kit

- Adds C API callbacks for privacy protection settings to respond to privacy protection events captured during screen capture or screen recording. (API Reference)
- Adds C APIs for obtaining multi-screen recording capability information (API Reference) and selecting screens for multi-screen recording by DisplayID (API Reference).

#### Network Kit

Adds TLS support for certificate chain verification, with up to 1,000 certificates passed in an array. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-socket#tlssecureoptions9))

#### Notification Kit

- Adds support for querying information about the wantAgent field in notifications of the current application. (API Reference)
- Adds support for using files in the application sandbox as custom notification ringtones. (Development Guidelines)

#### Payment Kit

Adds PC device support for face-based identity verification. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-introduction), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-realnameservice))

#### Performance Analysis Kit

- Adds support for printing call stacks for SIGPIPE signals in debug versions to help locate issues when an application exits due to a SIGPIPE exception. (Development Guidelines)
- Adds the file cache mode (use_file_cache_mode) to HiProfiler, improving memory allocation data collection performance by writing cached data to disk. (Development Guidelines)
- Adds support for resource collection capabilities in HiDebug to collect resource allocation stacks of application processes to the sandbox on demand. The collected resources include file descriptors, threads, Native/GPU memory, and global handles, helping locate resource leaks. (Development Guidelines)
- Adds support for obtaining physical memory usage information of application processes in HiDebug. (API Reference)
- Adds support for changing dumped heap snapshots from thread-level to process-level in HiDebug. (API Reference)
- Adds HiDebug APIs for requesting Trace collection with kernel information. (ArkTS API Reference and C API Reference)
- Adds HiAppEvent parameters for customizing log specifications of the CPP_CRASH type in APP_CRASH events, including printing memory content in the extended byte range of the PC and LR registers (OH_APP_CRASH_PARAM_EXTEND_PC_LR_PRINTING), truncating logs by the specified size (OH_APP_CRASH_PARAM_LOG_FILE_CUTOFF_SZ_BYTES), printing only VMA mapping information for addresses in crash logs (OH_APP_CRASH_PARAM_SIMPLIFY_VMA_PRINTING), and appending logs from specified files in the application sandbox in CPP_CRASH scenarios (OH_APP_CRASH_PARAM_MERGE_CPPCRASH_APP_LOG).

#### Remote Communication Kit

- Adds support for initiating requests that only establish connections. (Development Guidelines, API Reference - ArkTS, API Reference - C/C++)
- Adds C APIs for obtaining the default session. (API Reference)
- Adds support for configuring whether an error is thrown when cellular network access fails. (API Reference)

#### Screen Time Guard Kit

Adds support for configuring whether a screen time guard application can be uninstalled while its guard strategies are in effect when requesting user authorization. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-request-user-auth) and [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screentimeguard-guardservice#requestuserauth-1))

#### Speech Kit

- Adds support for setting the source language, target language, and font color and size for each language during AI caption initialization. (API Reference)

#### Vision Kit

Adds support for recognizing the Mainland Travel Permit for Hong Kong and Macao Residents and the Mainland Travel Permit for Taiwan Residents in card recognition scenarios. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/vision-card-recognition#cardtype))

#### Standard Library

Adds a list of system calls allowed by Seccomp. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/seccomp-symbol))
