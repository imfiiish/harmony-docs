---
title: "Optimizing Perception of Smoothness"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-perceived-smoothness
fileName: bpta-perceived-smoothness
lang: en
section: "Best practices > Application Quality > Performance  > Optimizing Performance"
updated: "2026-11-23 13:52:47"
---
# Optimizing Perception of Smoothness

During application development, you can add vivid and smooth interaction effects through animation to improve user experience. However, abuse of animation will deteriorate application performance, excessively consume system resources, and even compromise user experience. For details about how to optimize the perception of smoothness, see [Improving the Smoothness of Animation Perception](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-animation-usage-guide).

#### Optimizing Visual Perception

Application freezing shows up as choppy visuals, which can make users feel uneasy. Therefore, visual feedback should be provided immediately after user operations to alleviate this discomfort.

You can add animation elements, such as tap effects, transition scaling, loading progress bars, and shared animations, when a user interacts on the screen. These animations inform users of status changes and signal that the application is responding promptly. When animations are played, data calculation, layout rendering, and content loading are executed. After a new UI is rendered, the animation element may exit the visual area in a friendly manner such as gradual disappearance or moving out of the screen.

**Figure 1**Two perspectives of the application response 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/8HyF-LhUTV6dfsA0v4m7ZA/en-us_image_0000002795405424.png?HW-CC-KV=V1&HW-CC-Date=20261205T130729Z&HW-CC-Expire=31536000000&HW-CC-Sign=69E3CDF16A2DF9A06DC9E369B2ABB523B32CAB32073ED74E33ED921B259764C3)

#### Smoothness Perception of Transition Animation

HarmonyOS provides a rich transition animation library for you to easily achieve various transition animation effects. You can apply these transition animations in different scenarios of the application based on specific requirements to improve user experience and UI attractiveness. It should be noted that for the best user experience, you should select proper transition animations according to the functions and features of the UI, and follow the guidelines for using the transition animation to ensure the visual and interactive consistency of the transition animation effect. For details, see [Page Transition Animation (Not Recommended)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-transition-animation).

Transition animations consist of basic transition animations and advanced modal transition animations. They come in any of the following types:

- Enter/Exit transition: applied to components during their appearance and disappearance. It is a basic type of transition.
- Navigation transition: used during page navigation, where one page disappears and another page appears. For example, it can be used for switching from a level-1 menu page to a level-2 details page. For details, see Page Transition Animation (Not Recommended).
- Modal transition: achieved by a modal – a view that appears on top of the current view while the current view remains. The dialog box is a typical type of modal. For details, see Page Transition Animation (Not Recommended).
- Shared element transition: achieved by animating the size and position between styles of the same or similar elements during page switching.
- Page transition animation (not recommended): achieved by customizing the page transition effects through the pageTransition API. To achieve a better transition effect, you are advised to use navigation transition and modal transition.
- Screen rotation animation enhancement: achieved by adding custom fade-in and fade-out transition effects to a screen rotation animation.

#### Setting Proper Animation Duration to Improve Application Smoothness Perception

The page transition animation duration directly affects user interaction. Excessively long animations can noticeably delay user response.

Common duration parameters of the page transition animation are as follows:

- animationDuration: used to set the switching animation duration of TabContent of the Tabs component.
- duration: used to set the switching animation duration of the child components of the Swiper component.
- duration: a field in the PageTransitionOptions object, which is used to set the duration of pageTransition. For details, see Animation Latency Scenario.

#### Using Coherent Animations to Enable Quick Application Response

To achieve fast response to user requests, you can use various coherent animations.

If the pan distance is set to an improper value, the application may respond slowly and be lagging when pan gestures are identified. To solve this problem, you can set the distance. For details, see [Reducing the Pan Distance for Gesture Recognition](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-application-latency-optimization-cases#section1116134115286).
