---
title: "New and Enhanced Features"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/os-new-feature-510
fileName: os-new-feature-510
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.0(18) > OS Capabilities"
updated: "2026-09-14 03:12:08"
---
# New and Enhanced Features

#### Key Features

This section lists the key open capabilities provided by HarmonyOS 5.1.0 Release. For details about all new APIs, see [API Change List](https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/apidiff-510).

#### Ability Kit

- Adds the function of creating an application context based on the specified data encryption level to obtain the corresponding path. (API Reference)
- Adds the processName property for obtaining the process name of the current process synchronously. (API Reference)
- Adds support for obtaining the reason why an application is started (LAUNCH_REASON_MESSAGE). (API Reference)
- Adds support for HAR/HSP and SO files to the startup framework. (Development Guidelines, API Reference)
- Adds support for obtaining the detailed reason why an application exits unexpectedly last time. (Development Guidelines, API Reference)
- Adds support for setting the color mode of UIAbility. (API Reference)

#### Account Kit

- Adds support for obtaining information such as the user profile picture, nickname, mobile number, and risk level on wearables through HUAWEI ID authorization. (Development Guidelines)
- Adds support for obtaining the user risk level under the sign-in scenario. (Development Guidelines)

#### AppGallery Kit

Adds wearable device support for the AppGallery update and icon management services. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-introduction#supported-devices))

#### AR Engine

- Adds the ArkTS APIs to support the motion tracking, environment tracking, and hit detection capabilities, including managing AR sessions, obtaining device poses, detecting planes in the environment, recognizing plane semantics, obtaining depth estimation information, obtaining mesh scanning information, image tracking, and placing AR objects.
- Adds the C APIs to support the following features:
  - Image tracking, which is used to identify and track objects in the real world based on the input image data. (Development Guidelines)
  - Acquisition of mesh scanning information, which helps detect objects in the current environment and mesh the object surfaces. (Development Guidelines)

#### ArkData

- Adds the rootDir configuration to RelationalStore, which allows you to open databases in non-database directories. (API Reference)
- Adds the support for quick retrieval and similarity search of vector data to ArkData RDB vector data management. (Development Guidelines – ArkTS, Development Guidelines – C/C++)
- Adds the APIs to relational database (RDB) for obtaining the column data type based on the specified column index or column name. (API Reference)

#### ArkTS

- Adds to TaskPool the support for specifying the task execution concurrency and queuing policy. (API Reference)
- Adds to TaskPool the support for canceling a task in the task pool by task ID. (API Reference)
- Adds the following APIs to the collections module (API Reference):
  Array: from, isArray, of, copyWithin, lastIndexOf, some, reduceRight, reverse, toString, every, toLocaleString
  TypedArray: toString, toLocaleString, lastIndexOf, reduceRight
- Adds the Sendable feature for discarding the least recently used data to make room for new elements when the cache is full. (API Reference)
- Adds to Worker the support for specifying the priority of a task during task creation. (API Reference)

#### ArkUI

- Enhances text and input component capabilities as follows:
  - Adds the NODE_IMMUTABLE_FONT_WEIGHT API to text components to enable the font weight to remain unaffected by changes in the system font weight settings. (API Reference – C APIs)
  - Adds the APIs for providing sharing services for selected text (API Reference) and for enabling line breaks to occur between any two syllabic units (API Reference).
  - Adds the API to the RichEditor component for setting the maximum number of lines. (API Reference)
  - Adds the API for setting the text truncation position. (API Reference)
  - Adds the API to the TextInput, TextArea, Search, and RichEditor components for enabling half leading. (API Reference – TextInput, API Reference – TextArea, API Reference – Search, API Reference – RichEditor)
  - Adds new content types for autofill in the TextInput and TextArea components, including license plate number and passport number. (API Reference – ArkTS APIs, API Reference – C APIs)
  - Adds support to the RichEditor component for enabling haptic feedback in the preview menu triggered by a long press. (API Reference)
- Adds the following events and components designed for round screens:
  - Crown event, which provides the timestamp, rotation angular velocity, rotation angle, and crown action information for each crown rotation when the component has focus. (Development Guidelines, API Reference)
  - ArcList and ArcListItem components, which present homogeneous data in a continuous, multi-row format in an arc shape. (API Reference – ArcList, API Reference – ArcListItem, Development Guidelines)
  - ArcAlphabetIndexer component, which allows for quick navigation through alphabetically sorted items. (Development Guidelines, API Reference)
  - ArcScrollBar component, which provides a circular scrollbar for scrollable components. (Development Guidelines, API Reference)
  - ArcButton component, which provides buttons in emphasized, normal, and various other styles. (Development Guidelines, API Reference)
- Adds the following APIs to enhance the general drag and drop capabilities:
  - APIs for defining custom drop animations (API Reference)
  - API for customizing whether to trigger automatic scrolling for dragging to the edge of a scrollable component (API Reference)
- Enhances the dialog box capabilities as follows:
  - Adds the API (levelOrder) for setting the display sequence of dialog boxes, which enables control over which dialog box appears on top of others. (Development Guidelines, API Reference)
  - Adds the APIs for creating and closing custom dialog boxes in custom content. (API Reference)
  - Adds the maxWidth API for setting the maximum width for the Popup component. (API Reference)
  - Adds the placement API for setting the display position relative to the target node and the placementOnTarget API for setting whether to overlap the target node for sheets in the popup style. (API Reference)
  - Adds the backgroundBlurStyleOptions and backgroundEffect APIs for customizing the blur effect for menus and dialog boxes. (API Reference – Menu, API Reference – Dialog)
  - Adds support for two-way binding of variables through the !! syntax for modal transitions and the MenuItem component. (API Reference – Sheet Transition, API Reference – Modal Transition, API Reference – MenuItem)
  - Adds the keyboardAvoidDistance API for setting the minimum distance between the dialog box and the keyboard after keyboard avoidance is applied. (API Reference – ArkTS APIs, API Reference – C APIs)
  - Adds the effectEdge API for setting the edge scrolling effect for sheets. (API Reference)
- Enhances the selection component capabilities as follows:
  - Adds the SegmentButtonV2 component, which is used to create tab-style, single-select, and multi-select capsule-style buttons. (API Reference)
  - Adds callbacks triggered when an item enters the divider area for the TextPicker and TimePicker components. (API Reference – TextPicker, API Reference – TimePicker)
  - Adds the start and end APIs to the TimePicker and CalendarPicker components for setting the start and end time. (API Reference – TimePicker, API Reference – CalendarPicker)
  - Adds the enableCascade API to the TimePicker component for setting whether the AM/PM indicator automatically switches based on the hour in 12-hour format. (API Reference)
- Enhances the scrollable and swipeable component capabilities as follows:
  - Adds the callbacks triggered when the selected element changes in the Swiper or Tabs component, which return the index of the element that is about to be hidden. (API Reference – Swiper, API Reference – Tabs)
  - Adds the API to the Swiper component for setting whether child components stop autoplay when the screen is pressed by fingers, a mouse device, or other input devices. (API Reference – Swiper)
  - Enhances the C APIs of the Swiper component for setting whether to display the cached nodes, and the style of the digit-style navigation indicator and navigation arrow. (API Reference – C APIs)
  - Adds the C APIs to the List component for setting layout styles and scrolling effects (NODE_LIST_SCROLL_TO_INDEX_IN_GROUP, NODE_LIST_LANES, NODE_LIST_SCROLL_SNAP_ALIGN, and NODE_LIST_MAINTAIN_VISIBLE_CONTENT_POSITION). (API Reference – C APIs)
- Adds the C API for configuring the callback for gesture interruption events. (API Reference)
- Adds the APIs for setting the custom focus movement logic for the component. (API Reference, API Reference – C APIs)
- Adds the API for dynamically obtaining gesture configuration parameters, including the number of consecutive taps required for the gesture to be recognized. (API Reference)
- Adds support for returning gesture event information in the onActionCancel callback triggered when a gesture is canceled. (API Reference – LongPressGesture, API Reference – PanGesture, API Reference – PinchGesture, API Reference – RotationGesture)
- Adds the APIs for setting the next focus target during focus traversal (API Reference), how the component is announced by screen readers (API Reference), and whether to enable automatic scrolling for screen readers (API Reference).
- Sets the events occupied by the EmbeddedComponent or UIExtensionComponent component. (API Reference)
- Adds the APIs for moving the current FrameNode to the specified position of the target FrameNode to implement cross-instance node migration. (API Reference – ArkTS APIs, API Reference – C APIs)
- Adds the lifecycle callbacks for NodeController: onAttach, onDetach, onWillBind, onWillUnbind, onBind, and onUnbind. (API Reference)
- Adds the API for taking a snapshot of the provided ComponentContent object. (API Reference)
- Adds support for enabling haptic feedback in the menu. (API Reference)
- Adds a listener to the Window module for the completion of the soft keyboard display animation. (API Reference)
- Adds support to the Window module for setting the display level of the current subwindow (without modality property set). (API Reference)

#### ArkWeb

- Adds the API for obtaining the element information of the area being clicked last time. (API Reference)
- Adds the API for setting whether the Web component can change the font weight according to the system settings. (API Reference)
- Adds the API for setting whether to support an application to connect to the media controller. (API Reference)
- Adds support for setting accept to specify the acceptable file types, which are in compliance with the W3C specifications. (API Reference)
- Adds the static method for removing all webview cache files in an application. (API Reference)

#### Asset Store Kit

Adds support for group-based asset access control, which means you can add multiple applications of the same developer to a group to allow the applications in the same group to access data with each other. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/asset-js-group-access-control))

#### Audio Kit

- Adds support for audio output in Float32 format. (API Reference)
- Adds support for spatial audio management. (Development Guidelines, API Reference)

#### AVCodec Kit

Adds the MPEG-2 and MPEG-4 support for video decoding. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avcodec-support-formats))

#### AVSession Kit

Adds **"setTargetLoopMode"** to the list of commands that can be sent by a cast controller ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-t#avcontrolcommandtype10)) and a listener for the loop mode setting event ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avsession#onsettargetloopmode18)).

#### Basic Service Kit

- Adds support for the application cache download capability, which allows applications to cache files to the application memory or sandbox directory. (API Reference)
- Adds the APIs for setting the maximum number of bytes that can be transmitted by a task per second (API Reference) and setting the content-type field in the form for the file to be uploaded (API Reference).
- Adds the APIs for obtaining the number of times that the pasteboard data changes. (API Reference – ArkTS APIs, API Reference – C APIs)

#### CANN Kit (formerly HiAI Foundation Kit)

- Renames the kit from HiAI Foundation Kit to CANN Kit, and updates the related kit API references accordingly. (Development Guidelines, API Reference)

#### Car Kit

Adds support for Point of Interest (POI) search in map applications from navigation information services. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/car-navigationinfomgr#commandtype))

#### Cloud Foundation Kit

Adds wearable device support for Cloud Functions, Cloud DB, and Cloud Storage. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-introduction#supported-devices))

#### Device Security Kit

Adds ArkTS APIs for secure image compression and cropping. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-taas-secimage-process))

#### Distributed Service Kit

Adds support for cross-device data transmission. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/abilityconnectmanager-guidelines), [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-distributed-abilityconnectionmanager))

#### Form Kit

Adds the **renderingMode** API for configuring the rendering mode. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration))

#### Game Service Kit

- Adds the nearby transfer capability, which enables data exchange when devices are close to each other. (Development Guidelines, API Reference)
- Adds the addGameCustomData API for reporting custom data. (API Reference)

#### Graphics Accelerate Kit

- Adds ArkTS APIs for resource package pre-downloads. (Development Guidelines, API Reference)
- Adds the system display mode where, after the game app triggers a frame generation task, the system sends predicted frames for display. (Development Guidelines, API Reference)

#### Health Service Kit

- Adds the data models for emotion sampling and heart rate variability sampling. (Development Guidelines, API Reference)
- Adds the manual data synchronization capability. (Development Guidelines, API Reference)

#### IAP Kit

Adds wearable device support for the consumable and non-consumable purchase capabilities. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-introduction#supported-devices))

#### Image Kit

Adds the C API for obtaining the editable flag of images. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-pixelmap-native-h#oh_pixelmapinitializationoptions_geteditable))

#### Localization Kit

- Adds the APIs for obtaining the preferred temperature unit and start day of a week for a user and the simplified representation of a language. (API Reference)
- Adds the APIs for date/time formatting and number formatting. (API Reference)
- Adds the API for formatting a number to a rich text object. (API Reference)
- Adds the API for file path mirroring. (API Reference)

#### MDM Kit

- Adds the mtpClient, mtpServer, and resetFactory APIs for enabling or disabling the corresponding features. (API Reference)
- Adds support for installing a user certificate based on the system account. (API Reference)
- Add the support for subscribing to system events of account addition, deletion, and switching. (API Reference)

#### Media Kit

- Adds the API for transparently transmitting SEI field data from the media player to an application, which is applicable to HTTP-FLV live streaming. (API Reference)
- Adds preferredBufferDurationForPlaying (preferred buffer duration for playback) to the list of AVPlayer playback strategies. (API Reference)
- Adds the capability of creating multiple SoundPool instances. (API Reference)
- Adds the enum that defines the video fill mode during screen capture. (API Reference)
- Adds the enableStableQualityMode property to AVRecorderProfile for configuring whether to enable stable quality mode for video recording. (API Reference)
- Adds support for applying for media data from the media source. (API Reference)
- Adds support for dynamically enabling the video super-resolution algorithm in the player. (API Reference)
- Adds thresholdForAutoQuickPlay to the list of AVPlayer playback strategies. (API Reference)

#### Media Library Kit

- Adds support for specifying the display mode when a single image is selected in Gallery. (API Reference)

#### NearLink Kit

- Adds support for data transmission using NearLink. (Development Guidelines, API Reference)
- Adds support for obtaining the logical link connection status. (API Reference)
- Adds support for obtaining the data transfer link connection status. (API Reference)

#### Performance Analysis Kit

Adds support for dumping the original heap snapshot of the VM for the calling thread. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hidebug#hidebugdumpjsrawheapdata18))

#### Remote Communication Kit

Adds the **boundary** field to **MultipartForm** to allow for accurately separating and transferring form data when uploading multiple forms. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/remote-communication-rcp#multipartform))

#### Scan Kit

Adds the **setAutoZoomEnabled** API to support auto zoom. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#setautozoomenabled))

#### Scenario Fusion Kit

- Adds the FunctionalInput component for applications to quickly display a region selection page for users to select a region. (Development Guidelines, API Reference)
- Adds support for license plate number form filling for SmartFill. (Development Guidelines)
- Adds wearable device support for scenario-specific APIs. (Development Guidelines)
- Adds support for invoice title filling for SmartFill. (Development Guidelines)

#### Share Kit

Adds support for obtaining the user sharing result to collect statistics on user content sharing channels. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-share-completed))

#### Test Kit

- Adds the APIs for searching for matching components by ID and type in fuzzy matching or regular expression matching mode. (API Reference: id, type)
- Adds the APIs for obtaining the component hint text (API Reference) and searching for components by hint text (API Reference).
- Adds the APIs for scrolling on a component to search for the target component, which is available for swipeable components. (API Reference)
- Adds support for simulating a multi-finger swipe gesture on the touchpad, which is supported only on 2-in-1 devices. (API Reference)
- Adds support for simulating stylus actions, such as clicks, double-clicks, long-clicks, and swipes. (API Reference)

#### UI Design Kit

Adds the **HdsNavigation** and **HdsNavDestination** components, which inherit the page redirection capabilities and basic styles from the [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-navigation) component in ArkUI, and include the following extended features:

- Dynamic blur style for the title bar that scrolls with the content area (Development Guidelines)
- Notification capability of the menu bar (Development Guidelines)

#### Vision Kit

Adds support for listening for the event of moving the cursor into or out of a text component on a PC. ([API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/vision-image-analyzer#ontype-cursormoveintext))

#### Wear Engine Kit

Adds wearable device support. ([Development Guidelines](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/we-business_introduction#supported-devices))
