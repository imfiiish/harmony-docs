---
title: "New and Enhanced Features"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/os-new-feature-2600
fileName: os-new-feature-2600
lang: en
section: "Release Notes > HarmonyOS Version > Latest Version (26.0.0) > 26.0.0 > OS Capabilities"
updated: "2026-09-14 03:12:04"
---
# New and Enhanced Features

#### 26.0.0 Release

#### Ability Kit

Adds APIs of the **appMemoryOptimizer** module to provide the application memory optimization capability, including releasing the file page cache of a specified file and releasing the file page cache of a specified module. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-appmemoryoptimizer))

#### ArkGraphics 2D

Adds C APIs for setting 3D metadata attributes for **OHNativeWindow** ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-external-window-h#oh_nativewindow_set3dmetadatavalue)) and obtaining attribute values ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-external-window-h#oh_nativewindow_get3dmetadatavalue)).

#### ArkTS

Adds support for transferring container objects across threads through copying (serialization). ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/container-object))

#### ArkUI

- Adds C APIs to the animation API definition to support the creation of animations without transition effects. (API Reference)
- Adds enumerations of material levels to the system material effect, which indicate the computing power levels of devices (API Reference). In addition, APIs are provided to obtain the global material level (API Reference) and determine whether the current device supports the immersive system material specified by ImmersiveMaterial (API Reference).
- Adds C APIs for window management, which are used to obtain the filter function for multimodal key events (API Reference), mouse events (API Reference), or touch events (API Reference) registered by a specified window.
- Added C APIs to window management, supporting configuration of whether PiP should be automatically started when the main window of an application that launches PiP moves to the background. (API Reference)
- Adds support for querying whether the current window is in the specified window posture mode. Currently, the system can identify whether the window is in the desktop mode (API Reference). In addition, an event listener for posture mode changes is provided (API Reference).

#### ArkWeb

- Adds an API with the same name as setErrorPageEnabled to enable the subframe error page function at the same time (API Reference). In addition, the capability of querying the enabling status of the subframe error page is provided (API Reference).
- Adds both the fetchCookieSync (API Reference) and fetchCookie (API Reference) APIs for retrieving cookies for a specified URL have added a new overload with the same name, which supports retrieving cookies in private mode as well as first‑party partitioned cookies.
- Adds C APIs to obtain cookies of a specified URL in synchronous (API Reference) and asynchronous (API Reference) mode.

#### Audio Kit

Adds APIs for setting ([ArkTS API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer#setnoisereductionmode) and [C API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiocapturer-h#oh_audiocapturer_setnoisereductionmode)) and obtaining ([ArkTS API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer#getnoisereductionmode) and [C API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-audiocapturer-h#oh_audiocapturer_getnoisereductionmode)) the noise reduction mode of the current recording stream.

#### Device Security Kit

- Adds an API for detecting whether a content authenticity signature exists in an image. (API Reference)
- Adds an API for verifying the content authenticity signature in an image. (API Reference)
- Adds an API for extracting signature information from signature verification data. (API Reference)

#### Performance Analysis Kit

Adds support for **NativeModuleErrorInfo** in JavaScript crash detection, which can record the earliest 20 SO loading failure records. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/jscrash-guidelines#nativemoduleerrorinfo))

#### Tools

Adds the function of scanning for duplicate .so files to the packaging tool, helping developers identify duplicate .so files and reduce the package size as required. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/packing-tool#scanning-for-duplicate-so-files))

#### 26.0.0 Beta2

#### Ability Kit

- Adds modular objects based on ModularObjectExtensionAbility, allowing an application to expose its functions as modular objects for other applications to call. (Development Guidelines)
  - Provides guidance on using ModularObjectExtensionAbility to implement modular objects based on C APIs. (Development Guidelines)
  - Supports IPC communication of ModularObjectExtensionAbility using Taihe. (Development Guidelines)
  - Provides C APIs for declaring the ModularObject dispatcher and enables cross-process late binding calls based on type library metadata. (API Reference)
  - Provides C APIs for declaring ModularObjectExtensionAbility instances, including capabilities such as registering lifecycle callbacks and obtaining the context. (API Reference)
  - Provides C APIs for declaring the ModularObjectExtensionAbility context, including starting UIAbility, destroying ModularObjectExtensionAbility, and creating and destroying IPC objects. (API Reference)
  - Provides C APIs for declaring ModularObjectExtensionAbility managers, including capabilities such as querying ModularObjectExtensionAbility information, connecting to and disconnecting from ModularObjectExtensionAbility instances. (API Reference)
- Adds C APIs related to NativeAbility data information for obtaining information including the ability instance ID, ability name, and napi_env. (API Reference)
- Adds C APIs for declaring the connection options of an ExtensionAbility, including the callback APIs for connection success, disconnection, and connection failure. (API Reference)
- Adds the capability of defining autofill request information, allowing applications to define the types of autofill information. (API Reference)
- Adds the pluginBundleManager module to package management, allowing applications to manage their own distribution plugins, including installing and uninstalling local plugins. (API Reference)

#### Account Kit

Adds support for the My circle service, allowing users to add and select friends and family members. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-intimate#module-overview))

#### Agent Framework Kit

Adds support for A2A protocol communication between agents through AgentAbilityExtension. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hmaf-a2a-dev-guide), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hmaf-a2a-protocol))

#### AOD Navigation Kit

Adds this kit to provide applications with the always-on-display (AOD) navigation capability, which ensures real-time navigation while effectively conserving device power. Key navigation information such as the route guidance and distance is readily visible on the AOD screen without unlocking the device. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/aodnavigation-introduction), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/aodnavigation-aodnavimanager))

#### AppGallery Kit

- Adds support for pausing the download task. (Development Guidelines - ArkTS, ArkTS API Reference, Development Guidelines - C, C API Reference)
- Adds support for car devices, involving the following capabilities: app attribution service, privacy agreement management service, icon management service, Recommendation on AppGallery, on-demand feature distribution, ecosystem query, and update on AppGallery. (Development Guidelines)

#### ArkData

Adds support for publishing configurations of multiple value types for sharing among multiple applications. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-datashare#publish20))

#### ArkGraphics 2D

Adds support for obtaining text outline paths and font fallback in the font rendering capability of the drawing module. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-font#gettextpathwithfallback))

#### ArkUI

- Adds multiple components implemented based on state management (V2), including ChipV2, ChipGroupV2, CounterV2, PopupV2, SwipeRefresherV2, and TreeViewV2.
- Adds the smart gesture capability (Development Guidelines):
  - Adds the smart gesture APIs, providing capabilities to enable, listen to, and control the selected state of smart gestures, as well as dynamically determine smart gesture behavior. (API Reference)
  - Adds support for responding to smart gestures in interaction attributes. (API Reference)
- Adds the lazy loading waterfall layout component LazyVWaterFlowLayout, lazy loading vertical linear layout component LazyColumnLayout, and lazy loading dynamic layout container component LazyDynamicLayout to the scrollable and sliding components.
- Adds the environment variable container WithEnv and custom environment variable @CustomEnv to the responsive environment variable components.
- Adds the DatePickerComponent component for selecting dates (year, month, and day) and time (hour, minute, and second). (API Reference)
- Adds the SelectionContainer component to provide cross-node text selection, text copy, and menu extension capabilities for multiple text nodes. (API Reference)
- Adds support for setting the inspector label, which helps developers distinguish nodes of the same type to improve development, analysis, and debugging efficiency. (API Reference)
- Adds support for configuring the system material backgrounds in normal and activated states using the backgroundSystemMaterial and activatedBackgroundSystemMaterial attributes in the ChipGroup component. (API Reference)
- Adds support for configuring the system material for the menu background using backgroundSystemMaterial in the SelectionMenu component. (API Reference)
- Adds the systemMaterial attribute to the Navigation component to support the system material effect. (API Reference)
- Adds the systemMaterial attribute to the DatePickerDialog component to support the system material effect. (API Reference)
- Adds immersive material types and API declarations to the C APIs. (C API Reference)
- Adds the style of a component in the hover state. (ArkTS API Reference, C API Reference)
- Adds the capability of configuring overlays by level to OverlayManager of UIContext. (API Reference)
- Adds the tailIndents attribute to text components, including the Text component (ArkTS API Reference and C API Reference) and styled string (ArkTS API Reference and C API Reference).
- Adds the @ComponentActive decorator for changing the component state from inactive to active and the @ComponentInactive decorator for changing the component state from active to inactive to the lifecycle of custom components. (Development Guidelines)
- Adds support for setting the window modes supported by the main window or subwindow in window management. (API Reference)
- Adds the callback to listen for floating ball destruction events in window management. When a floating ball is destroyed, the callback receives the string indicating the destruction reason. (API Reference)

#### ArkTS

Adds configurable parameters for multithreading detection to the **setMultithreadingDetectionEnabled** API to allow developers to configure the fault type, sampling frequency, and fault reporting interval. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-util#multithreadingdetectionoptions))

#### Audio Kit

- Adds the audio device enhancement manager. (ArkTS API Reference, C API Reference)
- Adds support for audio format conversion using C/C++. (Development Guidelines)

#### AVSession Kit

- Adds support for customizing the display layout of control buttons in the Media Controller. (Development Guidelines)
- Adds support for setting the playback speed list (API Reference), loop mode list (API Reference), and control type list (API Reference) supported by an application in AVSession. In addition, AVSessionController allows developers to obtain the playback speed list (API Reference), loop mode list (API Reference), and control type list (API Reference) supported by an application, register listeners for changes in the playback speed list (API Reference), register listeners for changes in the loop mode list (API Reference), and register listeners for changes in the control type list (API Reference).

#### Basic Services Kit

Adds support for serial port communication management, including obtaining the serial port device list, opening and closing serial ports, reading and writing data, and managing hardware flow control signals. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/serial-guidelines), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-busmanager-serial))

#### Camera Kit

Adds the declaration of metadata object extension concepts to the C API. ([C API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-metadata-object-ext-h))

#### Confidential Space Kit

Adds this kit to provide the capability of running data applications and processing sensitive personal data in the confidential space. This kit also supports secure data sharing between applications and the system, as well as between applications, to prevent privacy breaches. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/confidentialspace-introduction), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/confidentialspace-confidentialspace))

#### Core File Kit

Adds the compression and decompression module to provide data compression and decompression capabilities for applications. This module can be used in scenarios such as file packaging and distribution, storage space reduction, and network transmission acceleration. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/archive-overview))

#### Desktop Extension Kit

- Adds the support for querying whether the current device supports integration with the shortcut bar. (Development Guidelines, API Reference)
- Adds the support for setting application icons and progress bars in the shortcut bar, allowing developers to customize icons and progress bars. (Development Guidelines, API Reference)
- Adds the support for checking whether the device supports status bar icon integration and hover state callbacks for status bar icons. (Development Guidelines, API Reference)

#### Device Security Kit

- Adds notification audit events for device power-on and power-off, audio port insertion and removal, video port insertion and removal, and account management. (API Reference)
- Adds audit authentication events for application process execution and file read completion. (Development Guidelines - ArkTS, Development Guidelines - C, ArkTS API Reference, C API Reference)
- Adds ArkTS and C APIs to set the default timeout authentication policy for audit authentication events. (ArkTS API Reference, C API Reference)
- Adds ArkTS and C APIs to query information about all authentication clients. (ArkTS API Reference, C API Reference)
- Adds ArkTS and C APIs to query information about all notification clients. (ArkTS API Reference, C API Reference)

#### Enterprise Data Guard Kit

Adds the function of managing the process control duration, allowing developers to query and set process control policies, and query, add, and delete process control information. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fileguard-managed-process-management), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-fileguard#getmanagedprocesspolicy))

#### Enterprise Space Kit

- Adds the capability of switching workspaces. (Development Guidelines, API Reference)
- Adds the capability of configuring cross-workspace message notifications. (Development Guidelines, API Reference)

#### Enterprise Threat Protection Kit

Adds the threat process termination API to provide enterprise security applications with the capability of handling malicious and suspicious processes. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisethreatprotection-virusremediation-terminate), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisethreatprotection-virusremediation-interface#terminateprocess))

#### FAST Kit

- Adds the high-performance sorting capability to support sorting operations on common data types. (API Reference)
- Adds a polynomial roots calculator to calculate the real roots of a univariate polynomial. (Development Guidelines, API Reference)
- Adds basic operations on complex vectors, signal processing and linear algebra, and vector reduction and statistics capabilities. (Development Guidelines, API Reference)
- Adds the high-performance hash table data structure, which supports hash table creation and destruction. (Development Guidelines, API Reference)
- Adds the system optimization capability, which allows applications to provide performance scenario information to the system. The system then optimizes application performance within the effective scope, thereby enhancing user experience. (Development Guidelines - ArkTS, ArkTS API Reference, Development Guidelines - C, C API Reference)

#### Graphics Accelerate Kit

Adds the game buddy service, which provides basic capabilities such as game status awareness and game image capture for game buddy applications. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-gamebuddy-service), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-gamebuddyservice))

#### Linx Kit

Adds this kit to implement software-hardware synergy optimization based on the underlying chip architecture and provide CPU performance acceleration capabilities. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/linx-kit-introduction), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hotspot-accelerate))

#### Map Kit

- Adds the function of adding text to a polyline. (Development Guidelines, API Reference)
- Adds support for replacing the 3D globe view background. (Development Guidelines, API Reference)
- Adds the signal line function, which can predict weak-signal or no-signal road sections on a route and remind users to download an offline map in advance, improving outdoor safety. (Development Guidelines, API Reference)
- Adds the function of setting the height relative to the ground in the scenario of converting between screen coordinates and longitude-latitude coordinates. (API Reference - Converting Pixel Coordinates to Longitude-Latitude Coordinates, API Reference - Converting Longitude-Latitude Coordinates to Pixel Coordinates)
- Adds the function of querying offline map areas that are not downloaded based on longitude and latitude coordinates. (API Reference)

#### MDM Kit

- Adds APIs for creating a common system account (API Reference), removing a system account (API Reference), and switching a system account (API Reference) for enterprise device account management.
- Adds the function of querying the window state information list of an MDM application. It can retrieve information such as whether the application is in the bottom dock and whether the application window is currently displayed in the foreground. (API Reference)

#### Media Kit

- Adds C APIs to support the capability of processing audio PCM data before playback (C API Reference) and setting the maximum amount of data that can be returned by the callback for audio processing before playback (C API Reference).
- Adds ArkTS APIs to support ad insertion, enabling the playback of ad resources and the listening of ad events. (ArkTS API Reference)
- Adds ArkTS APIs to enable applications to download and cache online resources for offline use. (ArkTS API Reference)
- Adds ArkTS and C APIs to support pausing and resuming screen recording. (ArkTS API Reference and C API Reference)
- Adds C APIs to support screen recording for all windows of a specified application. (C API Reference)

#### NearLink Kit

- Adds the subscription to the cause details of pairing status changes. (API Reference)
- Adds the cause details of the subscribed connection status change event. (API Reference)
- Adds a scan filter to filter out broadcast packets whose signal strength is greater than or equal to the threshold. (API Reference)

#### Network Kit

Adds **supportOriginPort** as an optional parameter for establishing a WebSocket connection. This parameter can be used to control whether the **Origin** field carries a custom port number. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-websocket#websocketrequestoptions))

#### Online Authentication Kit

- Adds authentication method indicators for switching to other authentication methods when user authentication fails. (ArkTS API Reference, C API Reference)
- Adds the list of available authentication modes. (ArkTS API Reference, C API Reference)
- Adds the credentialDisclosurePropertyList parameter to support viewing the list of credential disclosure properties. (API Reference)

#### PDF Kit

- Adds support for custom rendering styles. (API Reference)
- Adds support for reading PDF files from binary data. (API Reference)
- Adds support for obtaining the PDF page index based on the view coordinates. (API Reference)
- Adds support for bidirectional point conversion between view coordinates and PDF page coordinates. (API Reference)
- Adds support for bidirectional rectangle conversion between view coordinates and PDF page coordinates. (API Reference)

#### Pen Kit

Adds the stylus frame boost API to reduce the stylus writing latency for note application. ([Development Guidelines - ArkTS](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pen-stylus-frame-boost), [Development Guidelines - C](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pen-stylus-frame-boost-c), [ArkTS API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-stylusframeboost), [C API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-c#hms_handwrite_setrefreshdelayoff))

#### Performance Analysis Kit

Adds support for registering a memory export listener in HiDebug to export application memory snapshots when the memory usage is high or the export is manually triggered by running the **hidumper** command. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hidebug-guidelines#exporting-memory-snapshots), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-hidebug-h#oh_hidebug_registermemdumplistener))

#### Ringtone Kit

Adds the function of querying the maximum file size supported by different ringtone types and file types. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ringtone-preparations), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ringtone-ringtone#ringtonegetsupportedmaxsize))

#### Remote Communication Kit

- Adds the function of setting whether to display plaintext content in the exception description when an exception is reported. (API Reference)
- Adds the support for certificate compression and decompression. (API Reference)
- Adds the support for the TLCP protocol. (API Reference)
- Adds the support for the Multipath Transmission Control Protocol (MPTCP). (API Reference)

#### Service Collaboration Kit

Adds the OneHop APIs, which enable users to tap the top ends of two devices together to establish a connection, transfer information, and disconnect them. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/serviceinteraction-dev-guides), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-collaboration-serviceinteraction))

#### Service Support Kit

Adds this kit to provide the device hardware testing capability for enterprise developers' applications. By checking the hardware status of devices, this kit enables quick evaluation of hardware information and improves the testing efficiency. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/service-support-introduction), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicesupport-api-devicedetection))

#### Spatial Recon Kit

- Adds the tiled 3D Gaussian Splatting (3DGS) rendering object, which allows you to set the camera for driving tiled selection, set the callback for tile requests, and notify the renderer that the specified tile can now be loaded. (API Reference)
- Adds the advanced callback (HMS_SpatialReconNGCallbackFunc) type, which allows additional data to be passed when notifying developers of the reconstruction or saving results. This helps developers distinguish between different reconstruction jobs. (API Reference)

#### UI Design Kit

- Adds the color selection and favorites management function, which supports three color selection modes: mesh, spectrum, and sliders. Users can add frequently used colors to the favorites list. (Development Guidelines, API Reference)

- Adds the HdsSnackBar component to support the style modification of the icon on the left (API Reference), title and content of the text in the middle (API Reference), and icon of the close button in the operation area on the right (API Reference).
- Adds the function of setting the polymorphic style for the HdsListItem component. (API Reference)
- Adds the function of selecting the style for the radio button in the HdsListItemCard component. (API Reference)

#### XEngine Kit

Removed the dependency on **OH_NativeBuffer** from OpenGL ES for the AI spatial upscaling feature, improving integration flexibility. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/xengine-kit-ai-spatial-upscaling#integrating-the-ai-spatial-upscaling-capability-of-xengine-kit-opengl-es), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/xengine-kit-xengine#xeg_neural_upscale2_extension_name))

#### 26.0.0 Beta1

#### Ability Kit

- Adds support for AgentCard, including its configuration, parsing, and persistence. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/agent-extension-configuration))
- Adds the capability of developing application skills based on ArkTS scripts. (Development Guidelines)
- Adds the function of obtaining the name of an application with the specified package name and clone index. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-bundlemanager#bundlemanagergetapplicationlabel))
- Adds the ArkTS API module for script management, which provides the capability of managing and organizing script information. (API Reference)

#### Accessibility Kit

Adds support for applications integrating with the Senior mode of the system, improving care features and user experience for elderly users. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/eldercare-appconfig))

#### Accessory Kit

Adds this kit to provide capabilities such as association and wakeup, system service linkage, on-demand scheduling, and security authorization management for partner accessory devices and ecosystem enterprise applications, effectively improving the efficiency of accessory device integration.

For details, see [Accessory Kit Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/accessorykit-introduction).

#### Account Kit

Adds support for customizing the multi-language display and animation loading of the **LoginWithHuaweiIDButton** component. ([API Reference – Multi-language Text Display](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#setlocale) and [API Reference – Custom Animation Loading](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/account-api-component-manager#extrastyle))

#### AR Engine

- Adds C APIs that support the feature of controlling the camera flashlight. (API Reference)
- Adds ArkTS APIs that support obtaining image data from preview streams. (API Reference)
- Adds ArkTS APIs that support the feature of loading 3D Gaussian models. (API Reference)
- Adds ArkTS and C APIs that support obtaining data from external cameras and sensors for computation. (ArkTS API Reference, C API Reference)

#### ArkGraphics 2D

Adds a class for processing coordinate points in the drawing module, supporting coordinate negation and offset setting. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-graphics-drawing-pointutils))

#### ArkUI

- Adds the universal attribute systemMaterial, which can be used to set the system material for all components that support universal attributes. (API Reference)
- Adds support for configuring the system material backgrounds in normal and activated states using the **backgroundSystemMaterial** and **activatedBackgroundSystemMaterial** attributes in the **Chip** component. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ohos-arkui-advanced-chip#example-10-setting-the-system-material-style))
- Adds the **systemMaterial** configuration item to dialog components or methods to support system material effects, including [tips](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-tips), [toast](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#showtoastoptions), [dialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#showdialogoptions), [operation menu](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-promptaction#actionmenuoptions), [custom dialog](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-methods-custom-dialog-box#customdialogcontrolleroptions), [semi-modal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#example-10-setting-the-system-material-of-a-sheet), and [popup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-popup#popupoptions).
- Adds the ArkUI component-level immersive light sense, which provides a high-quality visual and animation system. By combining the immersive system material effect with spatial animation, it brings a transparent and exquisite visual experience to application components. (Development Guidelines)
- Adds the ContainerReader component, which allows developers to implement adaptive layout based on container dimensions instead of window dimensions. (Development Guidelines, API Reference)
- Adds the LazyVWaterFlowLayout component, which is a lazy loading vertical waterflow layout container nested within a scrollable parent component (Scroll, List, or WaterFlow) and is responsible for loading child components on demand. (Development Guidelines, API Reference)
- Adds the global reuse capability for custom components. You can configure a reuse pool for a specified @Reusable or @ReusableV2 component to provide the global reuse capability. (Development Guidelines)
- Adds the float views to window management. A float view is a small window that floats on the home screen or application UI. It provides flexible window management capabilities, including determining whether a device supports a float view and creating a float view controller to start, update, or stop a float view. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-floatview))

#### ArkWeb

- Upgrads the upstream Chromium-based engine from version 132 to version 144. in ArkWeb. (Changelogs)
- Adds a class for configuring security feature options to set the security configuration attributes of web pages. (API Reference)

#### AVCodec Kit

- Adds support for high-quality constant bit rate (CBRHQ) by the H.265 hardware encoder. (Development Guidelines)
- Adds support for Audio Vivid encoding. (Development Guidelines)
- Adds Audio Vivid-related functions and enums to C APIs. (API Reference)

#### AVSession Kit

Adds enum definitions for additional keys used in different scenarios in AVSession. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-e#extrakey))

#### Background Tasks Kit

Adds the **repeatInterval** and **repeatCount** parameters to the countdown instance object of a reminder. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-reminderagentmanager#reminderrequesttimer))

#### Core Vision Kit

- Adds the image super-resolution capability to perform super-resolution reconstruction on low-resolution images to make the images clearer. (Development Guidelines, API Reference)
- Adds the capability of searching for images by text semantics, allowing users to enter text descriptions to search for matching image results in the image library. (Development Guidelines and API Reference)

#### Core File Kit

- Adds the **UNCACHE** parameter when opening a file or directory to support reading and writing files without page caching. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioopen))
- Adds the **listFileExt** method to support recursive listing of files and file filtering by custom file name. You can configure the **recursion** parameter in **options** to recursively list the relative paths of all files. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfileext))
- Adds support for developers to use the file mmap capability set (creating a file mapping object based on a file descriptor or file object) to implement efficient read and write access to files. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiommap))
- Adds support for an application to donate its sandbox directory to the system for sharing. Other applications can directly obtain files in the directory through the file manager. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-app-file-configuration))

#### Data Augmentation Kit

Adds the intelligent email analysis module (Handler) for knowledge processing, supporting email classification, summarization, and to-do extraction. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/data-augmentation-knowledge-processing#development-procedure), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-knowledgeprocessor-api#knowledgeprocessorconfig))

#### Device Security Kit

- Adds the RiskControlEngine capability, supporting risk factors as well we joint prevention and control. (Development Guidelines, API Reference)
- Adds the unified risk control credential capability. (Development Guidelines, API Reference)

- Adds the policy-based super privacy management capability, which enables separate management of the camera, microphone, and location. (Development Guidelines - Querying Control Policies, Development Guidelines - Subscribing to Control Policy Change Events, and API Reference)
- Adds the capability of subscribing to file events by file operation type, including file opening, closing, deletion, renaming, and copying. (API Reference – ArkTS, API Reference – C/C++)
- Adds the capability of filtering file events by file path regular expression. (API Reference – ArkTS, API Reference – C/C++)

#### Driver Development Kit

Adds support for querying external USB hubs and developing user-mode drivers. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-usb-ddk-api-h#oh_usb_getnonroothubs))

#### Enterprise Data Guard Kit

- Adds the getPolicy API to the hierarchical file management service, allowing users to get the content of the management policy that takes effect on the current device. (API Reference)
- Adds the isKia API to the hierarchical file management service, allowing users to determine whether a file or folder is KIA. (API Reference)

#### Enterprise Space Kit

Adds support for querying the device's dual-space status and determining whether the current workspace is an enterprise workspace. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-lifecycle-management), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager))

#### FAST Kit

- Adds the real-number fast Fourier transform (FFT) and its inverse transform functions, supporting fast conversion between real-number time-domain signals and their corresponding frequency-domain signals. (Development Guidelines, API Reference)
- Adds the intelligent sequence prediction function, which can predict the sequence value at the next time step based on historical sampling data. (Development Guidelines, API Reference)

#### Game Service Kit

Adds support for nearby transfer of game installation packages without integrating Game Service Kit. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gameservice-nearbytransfer-installation-package#transferring-the-installation-package-without-integrating-game-service-kit))

#### Graphics Accelerate Kit

- Adds the isAssetDownloadSupported API to the game resource acceleration service, which can be used to check whether the user's current device supports resource package download. (API Reference)
- Adds the resourceVersion parameter to the AppDownloadProgress API of the game resource acceleration service, allowing developers to report the download progress based on the version identifier of the resource being downloaded. (API Reference)
- Adds the pre-launch feature to the game launch acceleration service. This feature allows games to be pre-loaded and partially initialized when system resources are sufficient, based on users' usage habits. (Development Guidelines)
- Adds the enumeration FG_FeatureType to the game rendering acceleration service to define the feature type of frame generation. (API Reference)
- Adds the HMS_FG_IsFrameGenerationSupported API to check whether the current device type supports the frame generation feature. (API Reference)

#### Image Kit

- Adds the GIF image metadata class, JFIF image metadata class, TIFF image metadata class, PNG image metadata class, and AVIS image metadata class to store metadata of images in the corresponding formats.
- Adds Extensible Metadata Platform (XMP) metadata.

#### Input Kit

Adds the input event injection module to provide the capability to simulate keyboard and mouse input events. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputeventclient))

#### Live View Kit

Adds the auxiliary area template for live cards to display the percentage progress ring. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#extensiondata))

#### NDK

Adds support for creating **ArrayBuffer** objects from external memory in JSVM. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-jsvm-h#oh_jsvm_createarraybufferfromexternalmemory))

#### Nearlink Kit

Adds the **startScan** API to scan all discoverable nearby NearLink devices. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/nearlink-scan#startscan-1))

#### Network Boost Kit

Adds the **netBoost.setDataFlowDesc** API to allow applications to set flow descriptions based on 5-tuple information. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/networkboost-netboost#netboostsetdataflowdesc))

#### Notification Kit

- Adds fields such as whether to enable lock screen notification. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager#notificationsetting20))
- Adds support for launching the notification settings screen of an application in semi-modal mode. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager#notificationmanageropennotificationsettingswithresult))

#### Online Authentication Kit

Adds the Decentralized Identifier (DID) capability, which supports DID key generation, digital credential import/query/deletion, and data signing. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-did), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-did-api))

#### PDF Kit

Adds the function of merging specified areas on multiple pages into one. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfservice#getpixelmapwithpages))

#### Push Kit

Adds support for pushing live view messages to wearables. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-update-liveview))

#### Performance Analysis Kit

- Adds the function of managing grayscale data collection of applications. Application fault logs can be collected through device-cloud synergy, improving application O&M capabilities. (Development Guidelines)
- Adds the application freeze warning event to HiAppEvent and provides the event subscription capability. (Development Guidelines)

#### Preview Kit

- Adds C APIs to support scanning whether a file meets the acceleration conditions before the file open acceleration function is enabled. In file acceleration scenarios, you can customize the preloading policy for acceleration, including dynamically configuring the file name extension and file size range. (Development Guidelines, API Reference)
- Adds C APIs to support querying the availability of the file open acceleration function and reporting file operation events. (API Reference - Availability Query and API Reference - File Operation Event Reporting)

#### Remote Communication Kit

- Adds the HttpVersionSelectCallback API for selecting the HTTP version. (API Reference)
- Adds the HMS_Rcp_SetRequestGetDataCallback() API to support streaming upload. (API Reference)
- Adds the HMS_Rcp_SetFormOrder() API to support sending ordered forms. (API Reference)
- Adds C APIs to support data transmission using the QUIC client. (Development Guidelines, API Reference)

#### Scan Kit

- Adds the function of querying the current device supports scanning on a default UI. (API Reference)
- Adds support for querying whether the current device supports scanning on a custom UI. (API Reference)

#### Scenario Fusion Kit

Adds parameters to the scenario-based sharing button to support sharing images, videos, and text. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#shareparam))

#### Share Kit

Adds support for obtaining the tap position on the PC/2-in-1 device or tablet when Tap to Transfer is triggered between a phone and a PC/2-in-1 device or between a phone and a tablet. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-pc-phones-mutually#obtaining-the-tap-coordinates))

#### Spatial Recon Kit

Adds support for editing the Gaussian sphere in a 3DGS model, including selecting, transforming, coloring, and deleting the sphere. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/spatial-recon-spatialedit))

#### UI Design Kit

- Adds support for configuring update nodes in the custom area at the top of the title. (API Reference)
- Adds support for configuring whether update nodes are enabled in the custom area at the bottom of the title. (API Reference)

#### XEngine Kit

- Adds the control-display separation feature, which allows the upper screen of a foldable device to display the game image and the lower screen to display game buttons and some other information when the device is unfolded, thereby improving the gaming experience. (Development Guidelines, API Reference)
- Adds support for the Vulkan protocol in the AI spatial upscaling feature. (API Reference)
