---
title: "UI Development (ArkTS-based Declarative Development Paradigm) Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-development-overview
fileName: arkts-ui-development-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm)"
updated: "2026-12-02 11:49:48"
---
# UI Development (ArkTS-based Declarative Development Paradigm) Overview

Powered by the ArkTS-based declarative development paradigm, ArkUI is a simplified, high-performance UI development framework for cross-device applications. It provides the capabilities required for building the application UI, including:

- **ArkTS**
  ArkTS is the preferred programming language for application development. Extending the [TypeScript](https://www.typescriptlang.org/) ecosystem, ArkTS enhances it with capabilities tailored for application development, including declarative UI description, custom components, dynamic UI element extension, state management, and rendering control. State management in ArkTS provides clear page re-render processes and pipes through decorators with different functions. It covers UI component states and application states, allowing for a comprehensive data update and UI rendering mechanism across the application. To learn more about ArkTS, see [Getting Started with ArkTS](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/arkts-get-started).
- **Layout**
  Layout defines how components are laid out in the UI. ArkUI offers a diverse array of layout options. Besides the basic layouts, such as linear, stack, flex, and relative, advanced layouts including list, grid, and swiper are available for more complex UI design requirements.
- **Component**
  Components are essential elements of the UI, working together to shape the UI. They can be classified as system components provided by ArkUI and custom components defined by developers. The system components include buttons, radio buttons, progress indicators, and text. You can set the rendering effect of these components in method chaining mode. You can combine system components to create custom components. In this way, page components are divided into independent UI units to implement individual creation, development, and reuse of different units on pages, making pages more engineering-oriented.
- **Page routing and component navigation**
  You can design the application's UI into multiple functional pages using [NavDestination](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination). These pages are managed in a stack structure, and transitions between them, such as navigating to a new page or going back to the previous one, are handled by the navigation container [Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation), enabling functional decoupling within the application.
- **Graphics**
  ArkUI offers diversified graphics capabilities, including capabilities to display images in various formats and custom drawing capabilities. By leveraging these capabilities, you can easily bring your custom drawing ideas into reality.
- **Animation**
  Apart from animations embedded in components, ArkUI offers additional animation features: attribute animation, explicit animation, transition animation, and animation APIs. You can customize animation tracks by calling the provided animation APIs in addition to using the encapsulated physical models.
- **Interaction event**
  Interaction events are important for interactions between the UI and users. ArkUI allows users to interact with your application UI, with support for various universal events and gesture events. Universal events include touch events, mouse events, key events, and focus events. Gesture events accept single gestures (tap, long press, pan, pinch, rotation, and swipe), and a combination of gestures.
- **Customization**
  ArkUI offers comprehensive customization capabilities for UI development and personalization: custom combinations, extensions, nodes, and rendering techniques.

#### Highlights

- Simplified and efficient development
  - Simple code: You can describe the UI in pseudo-natural language, without caring about how the framework implements UI drawing and rendering.
  - Data-driven UI change: This allows you to better focus on your service logic processing. When the UI changes, you do not need to write code for switching between different UIs. Instead, you only need to write the data that causes the UI change and let the framework take over the rest.
  - Improved development experience: Just code to get the UI developed.
- High performance
  - Declarative UI frontend and backend layering: The UI backend, constructed using the C++ programming language, provides basic components, layout, animations, interaction events, component state management, and rendering pipelines for the frontend.
  - Language compiler and runtime optimization: The productivity punch includes unified bytecode, efficient Foreign Function Interface (FFI), ahead-of-time (AOT), engine minimization, and type optimization.
- Promising ecosystem
  ArkUI can gain traction with its relatively neutral and developer-friendly programming language. It can tap on the ecosystems of mainstream languages and advance along an evolutionary path with standards organizations.

#### Architecture

**Figure 1** Overall architecture

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3e/v3/PnSp3AkZTiqTgc7Q1bYRyg/en-us_image_0000002800108694.png?HW-CC-KV=V1&HW-CC-Date=20261205T130416Z&HW-CC-Expire=31536000000&HW-CC-Sign=B2E07474ECB132BB8F8C177DC69CC3747807B24988182F8F572D64016DC27084)

- **Declarative UI frontend**
  Provides basic language specifications of the UI development paradigm, built-in UI components, layout, and animations, and multiple state management mechanisms, with a wide array of APIs for you to call as required.
- **Language runtime**
  Provides the parsing capability for the UI paradigm syntax and allows for cross-language API calls for a high-performance operating environment of the TS language.
- **Declarative UI backend engine**
  Provides UI rendering pipelines that are compatible with different development paradigms, multiple basic components, layout calculation, animations, and interaction events, with state management and drawing capabilities.
- **Render engine**
  Provides efficient drawing capabilities, which enable rendering instructions collected by the rendering pipeline to be drawn to the screen.
- **Platform adaptation layer**
  Provides abstract APIs to connect to different systems, such as system rendering pipelines and lifecycle scheduling.

#### Development Process

The table below lists the main tasks involved in UI development with ArkUI.

| Task | Description | Guide |
| --- | --- | --- |
| Get started with ArkTS | Learn the basic syntax, state management, and rendering control scenarios of ArkTS. | - [Basic Syntax Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-basic-syntax-overview) - [State Management](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-state-management-overview) - [Rendering Control](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rendering-control-overview) |
| Set component navigation and page routing | Set up navigation between components and implement page routing. | - [Component Navigation (Recommended)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-architecture) - [Page Routing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-routing) |
| Lay out components | Implement your UI using common layout techniques. | - [Layout Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-overview) |
| Use lists and grids | Work with list and grid components. | - [List and Grid Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-list-grid-development-overview) |
| Use text | Integrate and manage text components such as text boxes, rich text, and styled strings. | - [Text Display](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-text-display) - [Text Input](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-text-input) - [Rich Text](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-richeditor) - [Symbol Glyph](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-symbol) - [Styled String](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-styled-string) |
| Display media | Show media content using media display components. | - [Image Display (Image)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-graphics-display) - [Video Playback (Video)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-video-player) - [Creating a Swiper (Swiper)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-looping) - [Creating an Arc Carousel Component (ArcSwiper)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-arcswiper) |
| Buttons and selections | Describe how to use several commonly used button and selection components. | - [Button and Selection Component Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-forms-overview) |
| Add components | Use the **XComponent** component for custom rendering and **Progress** indicators. | - [Custom Rendering (XComponent)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-xcomponent-guidelines) - [Progress Indicator (Progress)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-common-components-progress-indicator) |
| Use popup windows | Learn when and how to use popup windows. | - [Dialog Box Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-base-dialog-overview) - [Menu Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-menu-overview) - [Popup Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-popup-overview) - [Modal Page Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-modal-overview) - [Toast](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-toast) - [OverlayManager](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-create-overlaymanager) |
| Graph Drawing | Understand how to draw custom geometry and make custom graphics on the canvas. | - [Geometric Shape Drawing Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-shape-overview) - [Drawing Custom Graphics Using the Canvas](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-drawing-customization-on-canvas) |
| Implement interactions | Implement interactions using basic mechanisms, input device events, and gesture response. | - [Interaction Mechanism Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-basic-principles) - [Input Devices and Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-development-guide-raw-input-event) - [Adding Gesture Response](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-interaction-development-guide-support-gesture) |
| Using animation | Describes typical scenarios for using animations on components and pages. | - [Property animation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-attribute-animation-overview) - [Transition animation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-transition-overview) - [Particle animation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-particle-animation) - [Component animation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-component-animation) - [Animation curve](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-traditional-curve) - [Animation smoothing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-animation-smoothing) - [Motion blur](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-blur-effect) - [Frame animation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-animator) |
| Use customization capabilities | Learn the basic concepts of customization capabilities and how to apply them. | - [Custom Composition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-composition) - [Custom Node](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-node) - [Custom Extension](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-user-defined-modifier) |
| Implement UI internationalization | Implement an internationalized application UI, including resource configuration and support for right-to-left (RTL) layouts. | - [Implementing UI Internationalization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-internationalization) |
| Implement accessibility and aging-friendly support | Implement accessibility features and aging-friendly adaptations. | - [Accessibility supported](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-universal-attributes-accessibility) [Supporting Aging-Friendly Design](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkui-support-for-aging-adaptation) |
| Theme settings | Describes theme setting capabilities at the application and page levels. | - [Application dark/light color adaptation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ui-dark-light-color-adaptation) - [In-app theme skinning](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/theme-skinning) |
| Utilize UI contextual capabilities | Use **UIContext** APIs to access instance-bound objects and launch atomic services in full-screen mode. | - [Using the UI Context API for UI Operations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-global-interface) - [Atomic Service Full Screen Launch Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-fullscreencomponent) |

#### General Rules

- **Default Unit**
  The default unit for input parameters representing length is vp, which means that input parameters of number type, as well as the number units in [Length](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#length) and [Dimension](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-types#dimension10) types, are in vp.
- **Abnormal Value Processing**
  If the input parameter is **undefined**, **null**, or an invalid value, the following processing rules apply:
  (1) If a default value is specified for the parameter, it is used.
  (2) If no default value is specified for the parameter, the property or API associated with that parameter is ineffective.
