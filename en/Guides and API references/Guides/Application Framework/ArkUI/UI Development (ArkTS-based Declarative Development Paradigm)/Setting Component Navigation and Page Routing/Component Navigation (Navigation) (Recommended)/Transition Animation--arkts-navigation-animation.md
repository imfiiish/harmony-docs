---
title: "Transition Animation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-animation
fileName: arkts-navigation-animation
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Setting Component Navigation and Page Routing > Component Navigation (Navigation) (Recommended)"
updated: "2026-12-02 11:51:47"
---
# Transition Animation

[Navigation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation) provides default transition animations, as well as custom transition animations and shared element transition animations.

#### Default Transition Animations

The system provides multiple default transition types, which can be implemented through the [NavDestination.systemTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#systemtransition14) API. For details, see [Setting Default Transition Animations for the NavDestination Component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#example-3-setting-system-transition-animations-for-the-navdestination-component).

- The default transition uses a spring curve. Its duration depends on the curve's physical parameters and may vary across devices. Therefore, the default animation duration is not controllable. Avoid coupling the default duration with service logic. To listen for animation completion, implement a custom transition.
- Since API version 13, default transition animations are provided for the NavDestination component of the Dialog type. In earlier versions, such animations are not provided.

You can disable the default transition animations in either of the following ways:

- On a Global Basis
  You can call the [disableAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#disableanimation11) API provided by **NavPathStack** to disable or enable all transition animations for the current **Navigation** component.
  ```
  pageStack: NavPathStack = new NavPathStack();
  
  aboutToAppear(): void {
    this.pageStack.disableAnimation(true);
  }
  ```
- On a One-Time Basis
  The [pushPath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pushpath10), [pop](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#pop10), and [replacePath](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#replacepath11) APIs provided by **NavPathStack** accept an optional **animated** parameter. If you want to disable the transition animation on a one-time basis, set **animated** to **false**. The setting does not affect the next transition animation.

#### Defining a Custom Transition

**Navigation** provides two levels of custom transition support: one for the entire **Navigation** component, and one for individual **NavDestination** pages.

- A custom transition animation for the **Navigation** component is provided by **[customNavContentTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#customnavcontenttransition11)**, which can control all pages in **Navigation** and unify the transition animation effect. The procedure is as follows. For details about the sample code, see [Setting an Interactive Transition Animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#example-3-setting-an-interactive-transition-animation).
  1. Implement a custom transition animation utility class CustomNavigationUtils to manage custom animation objects CustomTransition for each page via a Map. A page registers its custom transition animation object when created and unregisters it when destroyed.
  2. Implement a transition protocol object NavigationAnimatedTransition, where: transition contains the custom animation logic. The system calls this method when the transition starts. timeout specifies the maximum duration of the transition (default: 1000 ms). onTransitionEnd represents the callback invoked when the transition finishes.
  3. Call the customNavContentTransition API and return the implemented transition protocol object. If undefined is returned, the system default transition will be used.
- The **NavDestination** component supports custom transition animations, which are used to control the transition effect of a single page. You can set the [customTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#customtransition15) attribute to implement the custom transition effect of a single page. The procedure is as follows. For details about the sample code, see [Setting a Custom Transitions for the NavDestination Component](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#example-2-setting-a-custom-transitions-for-the-navdestination-component).
  1. Implement the transition delegate for NavDestination, returning custom transition protocol objects NavDestinationTransition for different stack operation types. event is a required parameter where the logic for custom transition animations should be implemented; onTransitionEnd, duration, curve, and delay are optional parameters corresponding to the callback after animation completion, animation duration, animation curve type, and delay before start, respectively. If multiple transition protocol objects are returned in the transition delegate, these animation effects will be applied incrementally.
  2. Complete the custom transition setup by calling the customTransition attribute of the NavDestination component and passing in the implemented transition delegate.

When both [customNavContentTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navigation#customnavcontenttransition11) and [customTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-components-navdestination#customtransition15) are used, **customNavContentTransition** takes precedence.

#### Defining a Shared Element Transition

You can implement shared element transitions between **NavDestination** components using [geometryTransition](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-transition-animation-geometrytransition#geometrytransition). The following is an example. Ensure that the default transition animations are disabled for pages configured with shared element transitions. Otherwise, the default animations and shared element animations will be superimposed, resulting in an abnormal effect.

1. Add the **geometryTransition** attribute to the components that need to implement shared element transitions, ensuring that the **id** parameter is consistent between the two **NavDestination** components.
  ```
  // Set id of the source page.
  NavDestination() {
    Column() {
      // ...
      // Replace $r('app.media.startIcon') with the actual resource file.
      Image($r('app.media.startIcon'))
        .geometryTransition('sharedId')
        .width(100)
        .height(100)
    }
  }.title('FromPage')
  ```
  ```
  // Set id of the destination page.
  NavDestination() {
    Column() {
      // Replace $r('app.media.startIcon') with the actual resource file.
      Image($r('app.media.startIcon'))
        .geometryTransition('sharedId')
        .width(200)
        .height(200)
    }
  }
  .title('ToPage')
  ```
2. Wrap the navigation operation inside an [animateTo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-uicontext-uicontext#animateto) closure, and then configure the animation parameters and disable the default transition.
  ```
  NavDestination() {
    Column() {
      // Replace $r('app.string.ToPage') with the actual resource file. The value in the resource file is "Go to target page."
  
      Button($r('app.string.ToPage'))
        .width('80%')
        .height(40)
        .margin(20)
        .onClick(() => {
          this.getUIContext()?.animateTo({ duration: 1000 }, () => {
            this.navPathStack.pushPath({ name: 'ToPage' }, false)
          });
        })
      // ...
    }
  }.title('FromPage')
  ```
