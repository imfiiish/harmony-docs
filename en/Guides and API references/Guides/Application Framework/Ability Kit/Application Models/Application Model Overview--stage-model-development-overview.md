---
title: "Application Model Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/stage-model-development-overview
fileName: stage-model-development-overview
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Models"
updated: "2026-12-02 11:49:47"
---
# Application Model Overview

#### Basic Concepts

The following figure illustrates the [stage model](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ability-terminology#stage-model).

**Figure 1** Stage model

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a2/v3/COI7gwKCSceYQSCJy8oTRA/en-us_image_0000002800268568.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DC21A49DED1B69CA4DF9AEF89DFB666C4FD75D4B8945FDB2C1EC73AF1321D2A)

- [AbilityStage](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/abilitystage)
  Each [HAP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package) of the Entry or Feature type has an instance of the AbilityStage class at runtime. When the code in the [HAP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package) is loaded to a process for the first time, the system creates an AbilityStage instance first.
- [UIAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-overview) and [ExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/extensionability-overview) components
  The stage model provides two types of application components: UIAbility and ExtensionAbility. Both have specific classes and support object-oriented development.
  - UIAbility is a type of application component that provides the UI for user interaction. For example, with a UIAbility component, the Gallery application can display images in the liquid layout. After a user selects an image, it uses a new UI to display the image details. The user can touch the **Back** button to return to the liquid layout. The lifecycle of the UIAbility component contains the **Create**, **Destroy**, **Foreground**, and **Background** states. Display-related states are exposed through WindowStage events.
  - ExtensionAbility is used for specific scenarios. You cannot derive directly from ExtensionAbility. Instead, use the derived classes of ExtensionAbility for your scenarios, such as FormExtensionAbility for widget scenarios, InputMethodExtensionAbility for input method scenarios, and WorkSchedulerExtensionAbility for deferred task scenarios. For example, to enable a user to create a widget on the home screen, you must derive a class from FormExtensionAbility, implement callbacks, and configure the capability in the configuration file. The derived class instances are created by applications and their lifecycles are managed by the system. In the stage model, you must use the derived classes of ExtensionAbility to develop custom services of third-party applications based on your service scenarios.
  A HAP can contain one or more UIAbility or ExtensionAbility components, which share the same AbilityStage instance at runtime. When the code (whether it is a UIAbility or an ExtensionAbility component) in the [HAP](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/hap-package) is first loaded into the process, the system creates the corresponding AbilityStage instance.
- [WindowStage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-window-windowstage)
  Each UIAbility instance is bound to a WindowStage instance, which functions as the window manager in the application process. The WindowStage class instance contains a main window. In other words, a UIAbility instance holds a main window through WindowStage, which provides a drawing area for ArkUI and can load different ArkUI pages.
- [Context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage)
  In the stage model, Context and its derived classes provide a variety of resources and capabilities that can be called during the runtime. The UIAbility component and ExtensionAbility derived classes have different Context classes. These classes, which all inherit from the base class Context, provide different capabilities.
- ArkUI page
  An ArkUI page is a user interface component built on the ArkUI framework. It can combine different UI components to achieve complex page effects. The UIAbility component can display its functions through an ArkUI page and interact with users via the ArkUI page as well.
- Application
  Application is a running instance of an app on a device, acting as a complete software entity to interact with users. In the stage model, it consists of one or more HAPs as functional modules, and these HAPs can share code and resources in one or more HSPs.
- Bundle
  A bundle is a static file of an application during the installation and deployment phase, containing all HAPs, HSPs, and related resources. When it is installed and launched, it forms a dynamic runtime instance (Application).

#### Elements

The Application Models topic introduces the elements of the application model, which mainly include application components, configuration files, process models, thread models, and mission management models. Below, we use the Demo.app application as an example to introduce the elements of the stage model from both the development and runtime phases.

The Demo.app application mainly implements the following features:

- Implements two independent windows with UIs (UIAbilityA and UIAbilityB) for user interaction.
- Implements widget functionality to allow users to add the application's widgets to the home screen.

**Figure 2** Elements of the stage model

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cf/v3/GXlu4P6dTr2mARuVzrUVZA/en-us_image_0000002800108630.png?HW-CC-KV=V1&HW-CC-Date=20261205T130411Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EF845379F1C650859EDF8FEC82347DF7424D436E83781A66741ECB641053934)

**Development phase**: You need to use the application components provided by the stage model (UIAbility and ExtensionAbility components) to develop application functionalities and register relevant application information in the configuration files (**app.json5** and **module.json5**).

- Application components: In this example, UIAbility components are used to develop modules with UIs for interaction, and FormExtensionAbility components are used to develop the widget module, implementing widget addition, deletion, and updates. To reduce dependencies and coupling between different modules, UIAbility and FormExtensionAbility implementations are placed in separate HAP files, whereas common functionalities shared by both are placed in an HSP file.
- Configuration files: You can configure the application name, version number, and application icon in **app.json5**, and component lists and permissions of the HAP in **module.json5**. These configuration details are registered with the system during application installation, facilitating system and other modules to obtain detailed information about the application and interact with it.

**Runtime phase**: When the application is installed and running on the device, the system uses a set of application process and thread management mechanisms to ensure orderly operation.

- Process model: In this example, UIAbility components run in the main process by default, whereas FormExtensionAbility components run in separate processes. UIAbility and FormExtensionAbility components are process-isolated from each other. For details, see Process Model.
- Thread model: The stage model provides mechanisms such as Worker and TaskPool to support multithreaded development scenarios. If the application has complex, time-consuming logic to handle, it can create Worker threads to offload the processing.

#### How to Develop

During application development based on the stage model, the following tasks are involved in the application model.

**Table 1** Stage model development process

| Task | Description | Guide |
| --- | --- | --- |
| Application component development | Use the UIAbility and ExtensionAbility components of the stage model to develop your application. | - [Application- or Component-Level Configuration](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-component-configuration-stage) - [UIAbility Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/uiability-overview) - [ExtensionAbility Component](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/extensionability-overview) - [AbilityStage Component Manager](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/abilitystage) - [Context](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage) - [Component Startup Rules](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/component-startup-rules) |
| Process model development | Learn the process model and common IPC modes of the stage model. | Process Model Overview |
| Thread model development | Learn the thread model and common inter-thread communication modes of the stage model. | [Thread Model Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/thread-model-stage) |
| Configuration file development | Learn the requirements for developing application configuration files in the stage model. | [Application Configuration File](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/config-file-stage) |
