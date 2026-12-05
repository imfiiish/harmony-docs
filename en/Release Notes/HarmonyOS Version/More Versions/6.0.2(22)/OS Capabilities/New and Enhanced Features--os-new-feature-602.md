---
title: "New and Enhanced Features"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/os-new-feature-602
fileName: os-new-feature-602
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.2(22) > OS Capabilities"
updated: "2026-09-14 03:12:07"
---
# New and Enhanced Features

#### 6.0.2(22) Release

No additional features are introduced in 6.0.2(22) Release based on the Beta1 version.

#### 6.0.2(22) Beta1

#### Ability Kit

- Adds C APIs to obtain the application-level log file directory of the current application. (API Reference)
- Adds support for starting the application's own UIAbility within the current process for UIAbilityContext. (API Reference)
- Adds the application restart API for UIAbilityContext. This API can be called by a focused UIAbility to restart its own process and launch a specified UIAbility within the same application. (API Reference)
- Adds support for obtaining the preloading type of the current application process. (API Reference)
- Adds support for terminating native or ArkTS child processes created by the current process based on the passed PID. (Development Guidelines)

#### AppGallery Kit

- Adds support for TVs to the Recommendation on AppGallery function. (Development Guidelines)
- Adds the timestamp and serviceTag properties to the API for registering conversion events, to set the conversion event time and service information that developers are concerned about. (API Reference)

#### ArkData

Adds the standard data type definition of the iWork file format to UDMF. For details, see [Generic UTDs](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uniform-data-type-list#generic-utds).

#### AR Engine

Adds the API for obtaining photo stream images (HD images included). ([API Reference](https://developer.huawei.com/consumer/en/doc/harmonyos-references/arengine-capi-arengine#arengine_arimagestreammode))

#### ArkTS

- Adds support for adding custom decorators to Sendable classes decorated with @Sendable. (Development Guidelines)
- Adds the AutoFinalizer API class for Util. This class provides a callback when an ArkTS object is released. By implementing it, you can customize the resource cleanup logic that triggers automatically when an object is reclaimed. (API Reference)
- Adds support for obtaining the corresponding task instance by task ID, or by task ID and name. (API Reference)

#### ArkUI

- Adds the Picker container component, which is customizable. (API Reference)
- Enhances the capabilities related to the scrollable component:
  - Adds a C API to the TextArea component to configure whether to display the scroll bar. (API Reference)
  - Adds support for obtaining the total content size for the scrollable component. (API Reference)
  - Adds support for setting the offset of the scrollable content area to the common APIs of the scrollable component, providing edge padding only when the content is fully scrolled to its limits. (API Reference)
  - Adds support for setting layout options on the Grid component via C APIs (for example, the number of rows and columns occupied by a grid item in a grid) (API Reference) and common scrolling attributes and events (for example, scroll bar width. For details, search the attribute table for "supported since API version 22" in the API Reference).
  - Adds support for the Resource type of the input parameter for the scrollBarColor attribute, involving the common scrolling APIs (API Reference), Scroll component (API Reference), and Grid component (API Reference).
  - Adds the callback for visible area changes of a component. (API Reference – ArkTS APIs, API Reference – C APIs)
- Adds support for stopping the ongoing page flip animation of the specified Swiper node via a C API. (API Reference)
- Adds a callback to listen for the event of displaying the first tab during the initialization of the Tabs component. (API Reference)
- Adds a callback for the Navigation component to listen for interception events before page redirection. (API Reference)
- Adds support for customizing indicator of the Tabs component, and adds support for the indicator in image format. (API Reference)
- Adds support for obtaining the unique ID of a backend instance in UIContext. (API Reference)
- Adds static methods to UIContext to obtain the UIContext statically. (Development Guidelines, API Reference)
- Adds ReactiveBuilderNode, which can create a component tree through the stateless @Builder decorator and hold the root node of the component tree. (API Reference)
- Adds a custom component lifecycle mechanism that restricts lifecycle callbacks through a state machine, ensuring that the execution timing of these callbacks aligns with expectations. (Development Guidelines)
- Adds support for obtaining the avoid area of the current application window, even if the avoid area is invisible. (API Reference)
- Adds support for obtaining the dimension limits (in vp) of this application window. (API Reference)
- Extends the maximize API capabilities and adds the acrossDisplay parameter to control the main window's behavior in waterfall mode when it is maximized on a foldable phone in semi-folded state. (API Reference)

#### ArkWeb

- Decouples segmented-text highlighting from the function of displaying AI menus after text selection, allowing you to configure them separately. (Development Guidelines, API Reference)
- Adds support for listening for white screen events on webpages and provides event callbacks. (API Reference)
- Adds the emulateTouchFromMouseEvent attribute to convert mouse events to touch events for the Web component. (API Reference)
- Adds support for setting the behavior modes of the soft keyboard to determine whether to automatically hide or show the soft keyboard when the Web component loses or gains focus or switches between the inactive and active states. (API Reference)
- Adds support for using the ContextMenuDataMediaType attribute to obtain web element types that trigger onContextMenuShow. The types include NONE, IMAGE, VIDEO, AUDIO, and CANVAS. (API Reference)
- Adds support for quickly returning to the top of a webpage. By calling the backToTop method, you can tap the status bar to interrupt any active downward fling and scroll back to the top of the webpage. (API Reference)
- Adds an attribute to specify whether to use a combination of keys (Ctrl+"-/+" or Ctrl+Mouse wheel/Touchpad) to zoom in or out. (API Reference)
- Adds the optional parameter isMainFrame to OnRefreshAccessedHistoryEvent to indicate whether the event is triggered by the main document. (API Reference)
- Adds support for delaying ArkWeb kernel initialization when CookieManager is used. (Development Guidelines, ArkTS API Reference, and C API Reference)

#### AVSession Kit

Adds support for returning the session object that has been created in the current process. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-f#avsessiongetavsession22))

#### Basic Services Kit

Adds the function of annotating the minimum available version supported by an API. After the annotation is added to the source code, the compilation tool checks for potential compatibility issues. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-annotation#available))

#### Call Service Kit

- Adds support for initiating a VoIP call during a carrier call. (API Reference)
- Adds support for muting the VoIP incoming call ringtone by pressing a key. (API Reference)

#### Connectivity Kit

- Adds support for querying the maximum receive data size (API Reference) and maximum transmit data size (API Reference) for a specified Bluetooth socket link.
- Adds support for querying the connection status of a specified Bluetooth socket link. (API Reference)
- Adds support for obtaining the service capabilities of a specified Bluetooth server. (API Reference)
- Adds support for converting 16-bit and 32-bit UUIDs to 128-bit UUIDs for Bluetooth. (API Reference)
- Adds support for applications to declare the off_host_apdu capability to add the applications to the default payment application list for NFC. (Development Guidelines)

#### Crypto Architecture Kit

- Adds support for encryption and decryption using the ChaCha20 algorithm. (Development Guidelines – ArkTS, Development Guidelines – C/C++)
- Adds support for encryption and decryption using the ChaCha20-Poly1305 algorithm. (Development Guidelines – ArkTS, Development Guidelines – C/C++)

#### DeskTop Extension Kit

- Adds support for updating information displayed when the cursor hovers over an icon in the status bar. (API Reference)
- Adds the shortcut bar for application access, which allows you to customize right-click menus for shortcut bar icons. (Development Guidelines, API Reference)

#### Device Security Kit

- Adds support for enhanced simulated click detection. (Development Guidelines, API Reference)

#### Enterprise Space Kit

Adds support for setting and querying workspace policies, and setting and querying the deep freeze exemption list in the space management scenarios. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-spacemanager-guide), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacemanager))

#### FAST Kit

This new kit provides acceleration services such as high-performance algorithms and data structures to improve development efficiency and user experience. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/fast-introduction), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/fast-kit-fast))

#### Game Service Kit

- Adds the function of pinning the official game account to the top of the sign-in page. (Development Guidelines, API Reference)
- Adds a C API for game scene awareness, which returns information such as the CPU performance and recommended operating current. (Development Guidelines, API Reference)

#### IME Kit

Adds the input method extension information module to manage the extension information of input methods. The ArkUI text box can transfer extension information to the input method application when starting the input method. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inputmethod-extraconfig))

#### Input Kit

Adds support for querying the modifier key status after the modifier key is injected. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_injectkeyevent))

#### Live View Kit

Adds support for displaying the local weather effect in the live view, which is typically used in scenarios such as instant delivery and ride hailing. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#weatherlocationtype))

#### Localization Kit

Adds C APIs for internationalization. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-i18n))

#### Map Kit

- Adds support for setting offsets on the X and Y axes for the icon of a marker. (API Reference)
- Adds support for the blur effect for custom vector tile layers. (API Reference)
- Adds support for configuring the transition animation duration for the map picker. (API Reference)

#### MDM Kit

- Adds support for setting non-stoppable application policy. (API Reference)
- Adds support for the application background anti-freezing policy. (API Reference)
- Adds support for IPv6 for network firewall APIs. (API Reference)

#### NDK

- Adds support for creating a strong reference to an ArkTS object using Node-API extension APIs. (Development Guidelines)
- Adds support for creating and destroying a critical scope and accessing string content using Node-API extension APIs. (Development Guidelines)

#### Network Kit

- Adds support for protecting application processes from being affected by VPN connections. (API Reference)
- Adds support for obtaining information about entries in the IP neighbor table of the local device, including IPv4 and IPv6 entries. Each entry contains an IP address, a MAC address, and a network adapter name. (API Reference)
- Adds support for setting the timeout field for TLS. The TLS socket will be disconnected after the timeout. (API Reference)
- Adds support for passing the parameters field in want when the VPN is started for the first time. (API Reference)
- Adds the network policy API for setting whether to connect the current application to the Wi-Fi or cellular network. You can call this API to open the network connection settings page of the current application and set its network connection permission. (API Reference)

#### Notification Kit

- Adds support for third-party applications to obtain on-device notifications for scenarios such as collaboration with third-party wearables. (Development Guidelines, API Reference)
- Adds support for querying the number of notification badges of an application. (API Reference)

#### PDF Kit

Adds support for nested scrolling for the **PDFView** component. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfviewmanage#pdfnestedscrollmode))

#### Performance Analysis Kit

- Adds support for tracing the libuv asynchronous stack for the AppFreeze sampling stack. (Development Guidelines)
- Adds support for setting the main thread jank event configuration policy for HiAppEvent, enabling the main thread to automatically stop the sampling stack upon timeout. (Development Guidelines, API Reference)
- Adds HiDebug APIs for performing Perf sampling on the specified threads and returning the sampling stack content after the call is complete. (API Reference)
- Adds the HybridStack field to JavaScript crash, enabling the printing of the cross-language call stack between C++ and JavaScript. (Development Guidelines)

#### Scan Kit

- Adds support for obtaining whether the barcode image carries the Global Standards 1 (GS1) data for capabilities including barcode scanning by default UI, barcode scanning by custom UI, and image-based barcode scanning. (API Reference)
- Adds support for barcode scanning by default UI to obtain the barcode scanning result source. (API Reference)

#### Scenario Fusion Kit

Adds support for the mobile number and risk level retrieval button. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scenario-fusion-button-get-risklevel), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scenario-fusion-functionalbuttoncomponentmanager#ongetphonenumberandrisklevel))

#### Screen Time Guard Kit

- Adds support for starting the permitted application redirect page, enabling quick redirection to a specified application. (Development Guidelines, API Reference)
- Adds support for the time guard strategy type, allowing all applications associated with the strategy to share the same available time. (API Reference)

#### Share Kit

Adds support for guiding users to a shareable page when the content on the current page cannot be shared using Tap to Transfer. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/knock-share-between-phones-content#no-shareable-content-on-the-current-page), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/share-harmony-share#clarifynonshare))

#### Test Kit

- Adds support for the beforeEachIt and afterEachIt APIs to the unit test framework to support the execution of lifecycle functions in nested scenarios. (Development Guidelines)
- Adds support for listening to window changes and component operation events in UITest. (API Reference)
- Adds support for simulating knuckle operations in UITest. (API Reference)
- Adds support for checking whether the target component exists during simulated operations in UITest. (API Reference)
- Adds support for simulating two-finger scroll operations on a touchpad in UITest. (API Reference)

#### UI Design Kit

Adds support for the widget capability to the **HdsVisualComponent** component. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ui-design-hds-visual-component))

#### Standard Library

Adds support for the ICU version, name localization, code point processing, and CLDR version in ICU4C. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/icu4c))

#### Debugging Commands

- Adds support for controlling the status of an injected modifier key using the uinput command. (Development Guidelines)
- Adds support for setting the -p parameter in the bm tool installation command to specify the application installation path. (Development Guidelines)
