---
title: "Transition Animation Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-transition-overview
fileName: arkts-transition-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Animation > Transition Animation"
updated: "2026-12-02 11:51:25"
---
# Transition Animation Overview

Transition animations are used to apply animation effects to components that are about to appear or disappear. For components that remain visible at all times, use [attribute animations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-attribute-animation-overview). Transition animations are designed to simplify the management of component removal nodes. If you use attribute animations to implement component transitions, you must manually delete the component node in the animation end callback. In addition, a node that has been deleted before the animation ends may reappear, so you need to add logic in the callback to check the node state.

There are several types of transition animations:

- [Enter/Exit transition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-enter-exit-transition): used on appearing and disappearing components. It is a basic type of transition.
- [Modal transition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-modal-transition): achieved by a modal – a view that appears on top of the current view while the current view remains. The dialog box is a typical type of modal.
- [Shared element transition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-shared-element-transition): achieved by animating the size and position between styles of the same or similar elements during page switching.
- [Rotation transition animation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rotation-transition-animation): designed to create seamless visual transitions when the screen display orientation changes. There are two approaches to choose from: [rotation transition animation with layout switching](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rotation-transition-animation#rotation-transition-animation-with-layout-switching) and [rotation transition animation with opacity changing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-rotation-transition-animation#rotation-transition-animation-with-opacity-changing).
- [Page transition animation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-transition-animation): achieved by customizing the page transition effects through the **pageTransition** API. To achieve a better transition effect, you are advised to use the [navigation transition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-animation) and [modal transition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-modal-transition).
- [Navigation transition](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-navigation-animation): The route transition mode of the page corresponds to the animation effect when one page disappears and another page appears. For example, the level-1 menu of the setting application is switched to the level-2 page.
