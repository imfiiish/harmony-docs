---
title: "New and Enhanced Features"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/os-new-feature-600
fileName: os-new-feature-600
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities"
updated: "2026-09-14 03:12:07"
---
# New and Enhanced Features

#### 6.0.0(20) Release

None

#### 6.0.0(20) Beta5

#### AppGallery Kit

Adds support for wearables to the update feature of AppGallery. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-introduction#supported-devices))

#### App Linking Kit

Adds support for redirection to an app through an aggregated link in a specified mode, for example, redirection to the HarmonyOS preview page, the AppGallery details page, a custom URL, or a deep link. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/applinking-cross-platform))

#### ArkUI

Adds support for rendering nodes through C APIs. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ndk-embed-render-components), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-render-h))

#### Camera Kit

Adds support for listening for macro state change events. ([API Reference - PhotoSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-photosession#onmacrostatuschanged20), [API Reference - VideoSession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-camera-videosession#onmacrostatuschanged20))

#### Media Kit

Adds support for setting the fill mode of the captured image in the target region through C APIs. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-native-avscreen-capture-h#oh_avscreencapture_strategyforfillmode))

#### Network Kit

- Adds support for setting the URL of the current PAC script. You can obtain the proxy information by parsing the URL. (API Reference)
- Adds support for TLS authentication using Chinese cryptographic algorithm–based certificate. (API Reference)

#### Telephony Kit

Adds support for viewing the mapping between slot IDs and SIM cards. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-sim#simgetsimlabel20))

#### 6.0.0(20) Beta3

#### Ability Kit

Adds support for the application preloading feature. This feature preloads applications to a specific stage when system resources are sufficient, based on user usage patterns. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/preload-application))

#### Ads Kit

Adds support for TV devices to the OAID service. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/oaid-service#constraints), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-oaid))

#### Agent Framework Kit

This new kit starts a specific agent. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hmaf-introduction), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hmaf-function-component))

#### ArkData

- Adds support for listening for the attachment transfer progress and resuming transfers. (API Reference)
- Adds support for sharing configuration information across applications. (Development Guidelines, API Reference)

#### ArkUI

- Adds the floating ball feature and provides APIs for its control. (API Reference)
- Adds default value settings for variables decorated with @Consume. (Development Guidelines)
- Adds the functionality of converting a styled string into an array of corresponding paragraph objects based on text layout options. (API Reference)
- Adds the following features to SymbolGlyph: quick replacement of animation effects (API Reference), shadow effects (API Reference), disabled animation effects (API Reference), and gradient effects (API Reference).
- Adds the numeric flip animation effect setting to the Text component. (API Reference)
- Adds the gesture zoom ratio setting to the Scroll component. (API Reference)
- Adds the callback of the swiping state change event to the Swiper component, which is triggered when the swiping state changes across the following: scrolling with the touch, animating after release, and stopped. (API Reference)
- Adds support for binding a navigation stack to the Navigation component and specifying a NavDestination component as the navigation bar (home page) for the Navigation component. (API Reference)
- Adds the anchorPosition property to the pop-up menu. Its control the pop-up position of the menu relative to the upper left corner of the bound component by setting the horizontal and vertical offsets. (API Reference)
- Enhances window capabilities of PCs and 2-in-1 devices as well as tablets in freeform mode with support for:
  - Setting whether a first-level child window can maintain a fixed relative position to the main window. (API Reference)
  - Setting whether to display shadows in the main window. (API Reference)
  - Setting the background color of the main window container for both focused and unfocused states. (API Reference)
- Adds support for converting relative coordinates (based on the top-left corner of the screen) into global coordinates (based on the top-left corner of the primary screen). (API Reference)

#### ArkWeb

- Adds support for obtaining the scrolling offset of a web page. (API Reference)
- Adds the quick scheduling policy for nested scrolling. This policy allows the rendering process to skip vertical synchronization scheduling and directly trigger drawing. (API Reference)
- Adds support for setting the focus mode of the Web component through gestures. The component gains the focus on tap or on touch release after a long press. (API Reference)
- Adds the setting of the private network access check feature. (API Reference)
- Newly allows returning custom error pages for network loading errors. (API Reference)
- Adds support for setting the destruction mode of the Web component. These modes determine when web kernel resources are released. (API Reference)
- Enhances the web-based PDF browsing capability with support for:
  - Adding PDF document preview callback. (Development Guidelines)
  - Specifying the background color of a PDF document. (Development Guidelines)
  - Notifying users of the PDF page loading status, including success or failure (API Reference) and that the PDF page has been scrolled to the bottom (API Reference).

#### AVCodec Kit

- Adds the video encoding and decoding capabilities in synchronous mode. (Development Guidelines for Video Encoding, Development Guidelines for Video Decoding)
- Adds support for passing user-defined data in the OH_AVDataSource callback. (API Reference)
- Newly allows the video decoder to output blank frames (usually black) when it is stopped or released. This helps the display device smoothly transition to the no-signal state (API Reference)

#### AVSession Kit

Adds support for sending private data to remote devices in audio and video sessions of media applications ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#sendcustomdata20)), cast controllers ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsessioncontroller#sendcustomdata20)), and media controllers ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastcontroller#sendcustomdata20)).

#### Call Service Kit

Adds support for wearables to the VoIP API. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/call-introduction#constraints), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/call-voipcall))

#### Camera Kit

- Opens APIs related to white balance to third-party applications. (API Reference)
- Adds listening for system performance pressure changes. (API Reference)

#### CANN Kit

Adds support for obtaining dump data of AI models. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/cannkit#hiai_omtype))

#### Core File Kit

Adds the device-cloud file version management class. It manages historical versions of device-cloud files and allows you to obtain the list of historical file versions. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-cloudsync#fileversion20))

#### Data Augmentation Kit

- Adds the C API for intelligent data retrieval, which supports vectorization, knowledge retrieval, and knowledge Q&A. (API Reference)
- Adds the on-device Q&A model to support on-device intelligent Q&A. (Development Guidelines, API Reference)

#### Desktop Extension Kit (Previously Named Status Bar Extension Kit)

- Renames Status Bar Extension Kit to Desktop Extension Kit and updates the kit API reference accordingly. (Development Guidelines, API Reference)
- Adds animation loading when the user taps the status bar icon to expand the level-2 menu. (API Reference)

#### Device Security Kit

- Adds simulated click detection. (Development Guidelines, API Reference)
- Adds support for blocking specific security audit events, enabling applications to obtain such data from devices and block events as needed to facilitate audit-related services. (Development Guidelines, API Reference)
- Adds support for querying information about application processes for security audit, enabling applications to query information about started application processes on devices. (Development Guidelines, API Reference)
- Adds support for managing the antivirus service, allowing applications to submit software information to the device, query the list of antivirus software information on the device, and enable or disable the device's built-in security protection service. (Development Guidelines, API Reference)

#### Enterprise Data Guard Kit

Adds support for obtaining the enterprise recovery key for resetting the lock screen password. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/recoverykey-getkeyforresetpin), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataguard-recoverykey#recoverykeygetenterpriserecoverykeyforresettingpin))

#### Enterprise Space Kit

- Adds support for configuring the unidirectional or bidirectional inter-workspace data transfer policy. (API Reference)
- Adds support for managing workspaces, including creating a workspace, removing a workspace, and subscribing to a workspace event. (Development Guidelines, API Reference)

#### Graphics Accelerate Kit

- Adds vertex marking for the Vulkan platform. (Development Guidelines)
- Adds the AI-based frame generation capability. (Development Guidelines)

#### IAP Kit

Adds support for querying product information by passing only the product ID. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/iap-iap#iapqueryproducts-2))

#### Live View Kit

- Newly supports the sunset and moon-viewing backgrounds on the live view widget. (API Reference)
- Adds support for displaying the tail icon in the live view capsule. (API Reference)
- Adds support for displaying the subtext in the live view capsule. (API Reference)

#### Map kit

- Adds the local loading mode to tile overlays and newly supports the tile data cache capability. (Development Guidelines, API Reference)
- Adds an MvtOverlay to overlay vector data onto the base map. Vector layers allow you to add additional features to the base map. (Development Guidelines, API Reference)
- Adds the flow field layer to overlay data onto the base map for displaying real-time wind field and ocean current information. (Development Guidelines, API Reference)
- Adds a MassPointOverlay for bulk display of point data. (Development Guidelines, API Reference)
- Adds support for generating a Marker icon through a custom component. (Development Guidelines)
- Adds a heatmap layer to display data distribution. (Development Guidelines, API Reference)

#### MDM Kit

- Adds support for enabling or disabling the SMS (sms), mobile data (mobileData), airplane mode (airplaneMode), notification (notification), and NFC (nfc) features. (API Reference)
- Adds the user_grant permission management policy for a specified application. (API Reference)
- Adds support for setting the home screen wallpaper through device management. (API Reference)
- Adds support for automatically unlocking a PC or 2-in-1 device without entering the lock screen password after it restarts. (API Reference)
- Adds multiple user behavior restriction policies for PCs and 2-in-1 devices, such as prohibiting users from changing the NIC IP address, device name, and lock screen password. (API Reference)

#### Mechanic Kit

This new kit introduces a mechanical device management service for smart mechanical accessories like pan-tilt units and robotic arms, providing interaction and control capabilities. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/mechanic-kit-intro), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/mechanic-kit-api))

#### Media Kit

- Adds support for automatic screen rotation during screen recording. (Development Guidelines)
- Adds support for video transcoding using AVTranscoder in C++. (Development Guidelines).
- Adds support for obtaining track information of media resources. (API Reference)

#### Media Library Kit

Adds listening for media asset changes ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#onphotochange20)) and album changes ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#onphotoalbumchange20)).

#### NDK

Adds the Gewu service, which provides QoS awareness, inference acceleration, and resource management optimization. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gewu-ndk-api-guidelines))

#### Network Kit

Adds C APIs for network detection ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-h#oh_netconn_queryproberesult)) and network route tracing ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-net-connection-h#oh_netconn_querytraceroute)).

#### Network Boost Kit

Adds the network handover (multi-network concurrency) feature. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-netmultipathguide), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/networkboost-nethandover#nethandoverrequestmultipath))

#### Pen Kit

Adds C APIs for the point prediction capability. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pen-point-prediction-c), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pen-handwrite-c))

#### Performance Analysis Kit

- Adds the resource leak detection capability to detect memory leak, handle leak, and thread leak. (Development Guidelines)
- Adds support for returning information of the top 5 high-load threads via the threads property for HiAppEvent high-CPU-load events. For details, see Subscribing to High CPU Load Events (ArkTS). After the subscription, you can view the processing logs of system event data in the log window. The logs contain the new property threads.

#### Share Kit

- Adds support for configuring the sendOnly property for applications that allow team formation in Tap to Transfer. (Development Guidelines)
- Adds support for delayed updates for cloud preview images in Tap to Transfer. (Development Guidelines)
- Adds support for rejecting messages received in the sandbox. (Development Guidelines)
- Adds support for registering events for specified windows in grab and drop. (API Reference)

#### Test Kit

- Adds support for obtaining the text information of a component object in UITest. (API Reference)
- Adds support for text-based component matching in UITest. (API Reference)

#### UI Design Kit

- Adds options of the Text-Arrow-Icon combined element in area C (on the right side of the list) of HdsListItemCard. (API Reference)
- Adds the toggle to determine whether the default selected icon is displayed in the drop-down button of HdsListItemCard. (API Reference)
- Adds the blurring policy for the title bar of HdsNavigation. (API Reference)
- Adds the PixelMap icon type setting for HdsNavigation. (API Reference)
- Adds the component-level secure area setting for HdsNavigation. (API Reference)
- Adds the setting of the scrolling distance of the content area and the proportion of the title bar to be hidden for HdsNavigation. (API Reference)
- Adds support for TV devices in the sidebar style, sidebar menu style, immediate operations, and core operation bar. (Development Guidelines)

#### User Authentication Kit

Adds support for subscribing to the intermediate status of user authentication. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-useriam-userauth#onauthtip20))

#### 6.0.0(20) Beta2

#### Ability Kit

- Adds kiosk mode management for enterprise applications, allowing devices to be locked to a single application. (API Reference)
  For details, see features of the [MDM Kit](#section671133914213).
- Opens the capability of obtaining application shortcut information to third-party applications. You can define the shortcut information of an application in the module.json5 configuration file. (API Reference)

#### AppGallery Kit

Adds the application comment service, enabling users to comment on applications in AppGallery without going to their details pages. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-comment), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/appgallery-commentmanager))

#### ArkData

- Adds preset cards based on standardized data structures for quick calling and display. (Development Guidelines, API Reference)
- Adds the processing function for delaying data loading to the standardized data channel, enabling data senders to dynamically generate data based on the information transferred by the receivers, thus implementing more flexible and precise data interaction policies. (API Reference)

#### ArkGraphics 2D

- Adds support for uninstalling custom fonts. (API Reference – ArkTS APIs, API Reference – C APIs)
- Adds the enumeration of vertical alignment modes for text. (API Reference)

#### ArkUI

- Adds the uiAppearance module, which provides basic capabilities of obtaining the system appearance, including the light/dark mode, font size scaling ratio, and font weight scaling ratio. (API Reference)
- Enhances the capabilities of the Text component:
  - Adds support for setting the text color gradient to linear or radial for the Text component. (API Reference)
  - Adds support for setting the automatic spacing between Chinese and Western characters for text and rich-text components. (RichEditor API Reference, Search API Reference, Text API Reference, TextArea API Reference, and TextInput API Reference)
  - Adds support for preset paragraph styles for the RichEditor component. (API Reference)
  - Adds support for referencing local resource files in the content API for the RichText component. (API Reference)

- Enhances the drag event capabilities:
  - Adds support for obtaining the package name of the drag source application. (API Reference – ArkTS APIs, API Reference – C APIs)
  - Adds support for delayed data provisioning to improve the drag response efficiency and user experience. (API Reference – ArkTS APIs, API Reference – C APIs)
  - Adds support for hover detection and provides callback capabilities. (API Reference)
- Enhances the capabilities of scrolling components:
  - Adds support for setting the focus traversal mode by arrow keys for the List component. (API Reference)
  - Adds support for setting the color of the scrollbar slider for the ScrollBar component. (API Reference)
  - Adds support for setting the focus traversal mode by arrow keys for the Grid component. (API Reference)
  - Adds support for triggering common APIs of the scrolling component when the user stops swiping, and ensures that mouse wheel scrolling will no longer trigger these APIs. (API Reference)
- Adds support for querying whether the current object inherits the freezing policy of the custom component in its parent component for BuilderNode and ComponentContent. (API Reference – BuilderNode, API Reference – ComponentContent)
- Adds support for obtaining the status of function key pressing for the C APIs of XComponent. (API Reference)
- Adds the gesture interception function for applications to customize gestures to be blocked. (API Reference – ArkTS APIs, API Reference – C APIs)
- Adds support for setting the 3D transformation matrix of a component. (API Reference)
- Adds multiple lifecycle callbacks for pop-up menus, such as onWillAppear, onDidAppear, and onWillDisappear. (API Reference)
- Adds the enableSafeArea parameter to full-screen modal dialogs to adapt to the safe area. (API Reference)
- Adds the foreground drawing capability for custom drawing. (API Reference)
- Adds C APIs to run custom functions in the UIContext scope, ensuring the context correctness when properties are set for cross-instance components, thus preventing cross-instance API calling failures. (Development Guidelines, API Reference)
- Adds C APIs to obtain the unique ID of a target node (API Reference) and to obtain a node using its unique ID (API Reference).
- Enhances the window management capabilities:
  - Adds listening for the UIExtension security restriction change events within a window. (API Reference)
  - Adds support for transferring touch input events between windows within the same application in window splitting and merging scenarios on PCs, 2-in-1 devices, and tablets enabled with freeform windows. (API Reference)
  - Adds support for dimming the maximize button of a window on PCs, 2-in-1 devices, and tablets enabled with freeform windows. (API Reference)

#### ArkWeb

- Adds support for setting text recognition configurations for the Web component. (API Reference)
- Adds support for triggering callbacks on mouse operations (such as long press of the left or right button) on the same-layer label of the Web component. (API Reference)
- Adds support for obtaining the loading progress of the current web page. (API Reference)

#### Audio Kit

Adds the low-latency audio monitoring capability. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-ear-monitor-loopback))

#### Background Tasks Kit

Adds support for setting whether to follow the system energy efficiency mode on PCs and 2-in-1 devices to ensure proper process running. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-backgroundprocessmanager#powersavemode20))

#### Core File Kit

Adds the callback API for secure exit of the backup and restoration framework. You can customize additional processing actions when the application backup or restoration is complete. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-file-backup-extension#how-to-develop), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-application-backupextensionability#onrelease20))

#### Data Augmentation Kit

Adds support for obtaining the knowledge processing status. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/data-augmentation-knowledge-processing), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-knowledgeprocessor-api))

#### Device Security Kit

Adds support for filtering specific audit notification events, enabling applications to obtain such data from devices and filter events as needed to facilitate audit-related services. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-audit-subscribe-arkts-filterevent), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/devicesecurity-securityaudit-api#addfilter))

#### Game Service Kit

- Adds support for returning the list of discovered devices for Nearby Transfer in games. Users can manually select the target receiver device. (Development Guidelines, API Reference)
- Adds support for transferring resource packages in tap-to-transfer mode for Nearby Transfer in games. (API Reference)

#### Input Kit

Adds C APIs for PCs and 2-in-1 devices to allow applications to apply for injection permissions, including the permissions to inject key events, touch events, and mouse events. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-oh-input-manager-h#oh_input_requestinjection))

#### Live View Kit

- Adds support for automatically updating the countdown to 0 in the flash sale subscription scenario. (API Reference)
- Adds support for displaying the weather effect on live view cards. (API Reference)

#### Localization Kit

Adds support for obtaining the time zone change rules, including the timestamp and offset of each change point. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/i18n-time-zone), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-i18n#getzonerules20))

#### Map kit

- Adds the satellite map and hybrid map types for selection. (Development Guidelines, API Reference)
- Adds support for setting the position of the floor adjustment component in indoor map scenarios. (Development Guidelines, API Reference)

#### PDF Kit

Adds support for browsing content horizontally in PDF preview scenarios. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/pdf-arkts-pdfviewmanage#setdisplaydirection))

#### Pen Kit

- Adds support for customizing the canvas size in the handwriting suite. (API Reference)
- Adds thumbnails to the handwriting suite. (API Reference)

#### Performance Analysis Kit

- Adds support for subscribing to application kill events in HiAppEvent, which report application kill behaviors performed by the system based on the resource control policy. (Development Guidelines)
- Adds support for exporting memory information in prune mode for HiDumper by using the --prune parameter. (Development Guidelines)

#### Remote Communication Kit

- Adds support for HTTP caching through ResponseCache in network request scenarios. (Development Guidelines, API Reference)
- Adds support for returning response data of the ResponseSendable type through fetchForSendable in network request scenarios. (API Reference)

#### Share Kit

Adds grab & drop feature, which allows users to transfer content across devices by simply grabbing and dropping it. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/gestures-share-overview))

#### Test Kit

Adds multiple UI test APIs to UITest, for example, APIs for obtaining the component object within a specified screen ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#belongingdisplay20)) and obtaining the ID of the screen that holds this object ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#getdisplayid20)).

#### MDM Kit

Adds support for clearing all application data on enterprise devices. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterprise-applicationmanager#applicationmanagerclearupapplicationdata20))

Adds support for locking an application in kiosk mode (that is, restricting the device to run only one application or a group of applications at the system level). ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-enterpriseadminextensionability#onkioskmodeentering20))

#### Media Kit

Adds C APIs to allow playback of audio and video in low power consumption mode. ([API Reference – Low-Power Audio Playback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-lowpoweraudiosink), [API Reference – Low-Power Video Playback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-lowpowervideosink))

Adds listening for error events of SoundPool. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-multimedia-soundpool#onerroroccurred20))

#### NDK

Adds support for creating, switching, and destroying a context in a thread using node-API extension APIs. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/use-napi-about-context))

#### UI Design Kit

- Adds the callback function for HdsSnackBar to return to the previous page. (API Reference)
- Adds support for controlling the parent scrolling component when multiple scrolling components are added to HdsTabs. (API Reference)
- Adds the callback function for HdsTabs to return the index after a tab is tapped. (API Reference)

#### Common Capabilities

Adds the **appPreloadPhase** field to the **app.json5** configuration file, which allows you to configure the application preloading phase. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/app-configuration-file#tags-in-the-configuration-file))

#### 6.0.0(20) Beta1

#### Ability Kit

- Adds the optional parameter CompletionHandler to StartOptions for processing request results on the device. (API Reference)
- Adds setEventHubMultithreadingEnabled to enable cross-thread data transfer of EventHub for the context. (API Reference)
- Adds C APIs to obtain the application-level resource directory of the current application. (API Reference)
- Adds C APIs to query the debugging mode of the current application. (API Reference)
- Adds C APIs to obtain the module metadata array of the current application. (API Reference)
- Adds the C API definitions of metadata information (API Reference) and module metadata information (API Reference).
- Adds support for obtaining the ability information of the specified resource identifier and component information flag. (API Reference)
- Adds the AppServiceExtensionAbility module that extends background service capabilities with lifecycle callbacks for creation, destruction, connection, and disconnection. (API Reference)

#### AR Engine

- Adds ArkTS APIs to support volume measurement. This capability identifies cube objects or embedded cube spaces, and calculates their length, width, height, and volume. (Development Guidelines, API Reference)
- Adds C APIs to support volume measurement. This capability identifies cube objects or embedded cube spaces, and calculates their length, width, height, and volume. (Development Guidelines, API Reference)

#### ArkData

Adds the **having** API to filter matched grouped data. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-data-relationalstore-rdbpredicates#having20))

#### ArkGraphics 2D

Encapsulates a batch of existing C APIs as ArkTS APIs. For details, see the APIs marked with **20+** in [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-graphics-drawing).

#### ArkGraphics 3D

Adds support for casting rays from a given point on the screen, enabling the detection of all hit 3D objects and the retrieval of their information. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-scene-nodes#raycast20))

#### ArkUI

- Enhances text and input component capabilities as follows:
  - Adds the text decoration line style, enabling strikethrough and underline effects for text. (API Reference)
  - Adds support for defining whether the line spacing of the text components takes effect for the first line. (API Reference – Text, API Reference – TextArea)
  - Adds support for setting the display effect for ultra-long text. (API Reference)
  - Adds the input mode ONE_TIME_CODE of the verification code type to the text input components (TextInput, TextArea, and Search). (API Reference – TextInput, API Reference – TextArea, API Reference – Search)
    The C API property **ARKUI_TEXTINPUT_TYPE_ONE_TIME_CODE** is also provided. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-text-input-h#arkui_textinputtype))
  - Adds the text stroke style to text components, with configurable stroke width and color. (API Reference - Attribute String, API Reference - TextInput, API Reference - TextArea, API Reference - Search)
  - Adds C APIs to count the number of text lines (NODE_TEXT_LINE_COUNT) in text components. (API Reference)
  - Adds C APIs to trigger the long press event NODE_TEXT_SPAN_ON_LONG_PRESS of the Span component. (API Reference)
- Adds support for setting the maximum pull-down distance for the Refresh component. (API Reference – ArkTS APIs, API Reference – C APIs)
- Adds support for customizing the page-turning animation curve when swiping between tabs in the Tabs component. (API Reference)
- Adds support for setting the start and end margins of the scroll bar for scrolling components. (API Reference – ArkTS APIs, API Reference – C APIs)
- Adds support for keeping the visible content position unchanged in the Swiper component when data is inserted or deleted above the viewport. (API Reference – ArkTS APIs, API Reference – C APIs)
- Adds support for obtaining the ID of the screen where a drag event occurs. (API Reference – ArkTS APIs, API Reference – C APIs)
- Adds support for setting a unidirectional rotation angle during graphic changes. (API Reference)
- Adds support for obtaining the initialization status of a custom pop-up window. (API Reference)
- Optimizes grid layout breakpoints. If the number of columns for a smaller breakpoint is not configured, the system automatically inherits the column count from the next larger breakpoint. (API Reference, Development Guidelines)
- Adds the ToolBarItem component for adding items to the window's title bar. (API Reference)
- Adds the accessibility event capabilities. When the accessibility mode is enabled, the system can intercept accessibility events. (API Reference)
- Adds support for customizing the display of badges. (API Reference – ArkTS APIs, API Reference – C APIs)
- Adds the query of whether the ComponentContent object has released its reference to its backend entity node. (API Reference)
- Adds C APIs to set component translation (NODE_TRANSLATE_WITH_PERCENT) using either percentages or specific values. (API Reference)
- Adds support for dynamically setting properties for drawing components using attributeModifier. (API Reference – Canvas, API Reference – Shape)
- Adds support for drawing rounded rectangles through CanvasRenderingContext2D. (API Reference)

#### ArkWeb

- Adds support for setting a vibration effect when the long-press menu appears. (API Reference)
- Adds support for checking whether a bound Web instance exists based on the name when a web page triggers window.open(url, name). (API Reference)
- Adds support for upgrading the Chromium version used by ArkWeb to M132. (Development Guidelines)
- Adds support for synchronous JSBridge calls between ArkWeb and the client. (API Reference)
- Adds support for setting a custom application-level user agent. (API Reference, Development Guidelines)
- Adds support for querying, registering, and unregistering the binding status between WebViewController and Web components. (API Reference)
- Adds support for undo, redo, and paste-as-plain-text in the context menu. (API Reference)
- Adds support for providing the picture-in-picture (PiP) function for the Web component, enabling applications to create a floating window on a web page for video playback. (Development Guidelines)

#### Audio Kit

Adds support for querying whether the specified source type supports echo cancellation. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiostreammanager#isacousticechocancelersupported20))

#### Basic Services Kit

Adds support for enumerating device types, which can be used to verify the return value of **deviceType**. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-device-info#devicetypes20))

#### Data Augmentation Kit

This new kit provides advanced capabilities like knowledge bases, knowledge retrieval, and RAG-driven Q&A to help you build a personalized smart data platform and deliver a tailored intelligent experience. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/dataaugmentation-introduction), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-rag-api))

#### Device Certificate Kit

Adds support for obtaining the issuer name of the X.509 certificate ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#getissuername20)) and that of the certificate revocation list ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-cert#getissuername20-1)) based on the encoding type.

#### Device Security Kit

- Adds the digital shield service to secure password operations (setting, changing, and authentication) and prevent the interception, overwriting, or tampering of sensitive information. (Development Guidelines, API Reference)
- Adds the privacy protection capability that allows applications to adjust privacy settings based on the current privacy protection mode. For example, it can disable personalized recommendations and hide sensitive information (such as browsing, payment, and favorites records) when the device is not used by its owner. (Development Guidelines, API Reference)

#### Enterprise Space Kit

Designed for security-focused enterprise MDM applications, this new kit enables efficient and intelligent data transmission. It supports spatial data management and application services, ensures transmission security and compliance through a rigorous review process, and implements independent management and isolation of spatial data. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/enterprisespace-introduction), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/enterprisespace-spacedatatransfer))

#### Graphics Accelerate Kit

Adds the game launch acceleration service. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/graphics-accelerate-launchacceleration-service), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/graphics-accelerate-launchacceleration))

#### Location Kit

- Adds support for querying POI information. (API Reference)
- Adds support for calculating the straight-line distance between two locations. (API Reference)

#### MDM Kit

- Adds support for disabling updates in public network environments. (API Reference)
- Adds the maintenance mode (maintenanceMode), backup and restore (backupAndRestore), and MMS (mms) to the features that support enabling or disabling. (API Reference)

#### Online Authentication Kit

Adds support for using the passkey service. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/onlineauthentication-passkey), [API Reference – ArkTS APIs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/onlineauthentication-passkey-api), [API Reference – C APIs](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/passkey))

#### Remote Communication Kit

- Adds support for returning request data when processing callbacks using HttpEventsHandler. (API Reference)
- Adds support for Happy Eyeballs connection racing when setting dnsRules. (API Reference)

#### Screen Time Guard Kit

This new kit provides open capabilities such as screen time control and application usage restrictions while ensuring application security and privacy protection, addressing the diverse time management needs of users. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/screentimeguard-introduction), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/screen-time-guard-api))

#### Share Kit

- Adds support for sharing data between smartphones and PCs/2-in-1 devices using Tap to Transfer. (Development Guidelines)
- Adds support for receiving shared data through the application sandbox on PCs/2-in-1 devices using Tap to Transfer. (Development Guidelines)

#### Test Kit

Adds support for testing text input in multiple scenarios. ([API Reference – 1](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#inputtext20), [API Reference – 2](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-uitest#inputtext20-1))

#### UI Design Kit

- Adds support for configuring the custom area, dynamic title bar visibility, semi-modal style, and icon type for component navigation. (Development Guidelines)
- Adds the HdsSideBar component, which allows applications to use the sidebar component to implement custom sidebars and content areas. (Development Guidelines, API Reference)
- Adds the HdsSideMenu component, which allows applications to set the level-1 and level-2 menus of the sidebar and display the number of new messages. (Development Guidelines, API Reference)
- Adds the HdsTabs container component, which supports tab area dividers with three states: permanently hidden, permanently visible, and animated show/hide. (Development Guidelines, API Reference)
- Adds the HdsSnackBar pop-up window, which supports displaying text and icons and handling button operations, for providing brief notifications and actions. (Development Guidelines, API Reference)
- Adds the HdsActionBar component, which supports multi-button interaction animations with an expandable and collapsible primary button and also a multi-button action area without the primary button. (Development Guidelines, API Reference)
- Adds the HdsListItemCard component, which allows applications to achieve system list card styles and horizontal swipe effects across multiple devices. (Development Guidelines, API Reference)
- Adds the HdsListItem component, which allows applications to achieve system list card styles and horizontal swipe effects across multiple devices. (Development Guidelines, API Reference)
- Adds the lighting and shadow effects for a wide variety of UI scenarios. (Development Guidelines)

#### Debugging Tool

Adds a general normalization instruction to the packing tool. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/packing-tool#generalnormalize-command))
