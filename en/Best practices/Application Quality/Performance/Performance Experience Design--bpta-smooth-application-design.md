---
title: "Performance Experience Design"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-smooth-application-design
fileName: bpta-smooth-application-design
lang: en
section: "Best practices > Application Quality > Performance "
updated: "2026-11-23 13:52:46"
---
# Performance Experience Design

#### Overview

During application development, you should ensure that users can enjoy seamless, natural, and comfortable experience when using applications. Smooth experience can improve user satisfaction and enhance user favorability, which is conducive to application success.

However, perception smoothness is not equivalent to system performance. Excellent system performance is a prerequisite for ensuring smooth user experience, but good system performance may not bring satisfactory user experience. Metrics such as system performance, resource scheduling capability, graphics rendering technology, and hardware startup speed can affect user experience only through UI feedback. Therefore, the UI design, interaction experience, and performance optimization of applications must be elaborately considered. For example, smoothness of starting and loading an application needs to be measured by user experience from a tap action to the complete content display on the UI home page. This includes whether the home page appears in time, whether the drawing process is natural and coherent, and the like. All these factors affect the perception smoothness of the user.

Perception smoothness is the comprehensive experience of touch control, visual perception, and psychological expectation. Specifically, it includes two aspects:

instantaneity from interactive operation to response start, such as tap response latency and scrolling response latency;

and synchronization of animation and loading from response start to loading completion to ensure sensory smoothness, such as the maximum continuous frame loss rate and the animation duration.

Generally, the completion latency of touch control and the loading effect of visual perception should meet the psychological expectation. Smooth application experience can be designed through the following steps:

1. Research users and formulate objectives. Research users to understand information such as requirements, preferences, and behavior habits of target user groups. Obtain user information through user interviews, questionnaires, and user behavior analysis to provide basic data for subsequent design. Then, based on the research result, formulate clear user experience objectives, and determine experience effects to be achieved in the application.
2. Information architecture design is essential to user experience design. It focuses on how to organize and present information to meet user requirements.
3. User experience design encompasses both interaction experience and visual experience. Interaction experience design focuses on the interactive UI of an application, including the page structure, navigation design, interaction element layout, and interaction mode design, to ensure that users can perform operations smoothly and reduce user hesitation and errors. Visual experience design focuses on the visual elements of an application, including animation design, UI style, color matching, and icon design, to improve the visual experience and attractiveness of users.
4. Design a prototype of the application and test it subject to users. Collect user feedback to understand user experience and problems, providing a basis for subsequent optimization.
5. Obtain user feedback and improve the application. After an application is released, collect user feedback in time, understand user experience and problems, and continuously improve and optimize the application to meet user requirements and improve user satisfaction.

These design steps can improve user satisfaction and loyalty, reduce application risks, and enhance market competitiveness. The following parts describe the overall metrics and evaluation methods of user perception, and then describe the design principles and evaluation metrics of interaction smoothness and visual smoothness.

**Figure 1**Schematic diagram of perception smoothness 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/28/v3/VCvyfUo0R66ruESLXJeT3Q/en-us_image_0000002824005571.png?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=74F7570E0D460534EC492DD07D5A4454F3B275D7CBC6648B877B215D3457BC85)

#### User Experience Design

User experience design is a user-centered design method that aims to meet user requirements and create a pleasant, efficient, smooth, and meaningful product experience. This requires you to have a deep understanding of user needs and behaviors in order to provide them with the best interaction and visual experience.

In interaction experience design, you need to pay attention to the UI intuitiveness, operation convenience, and system response speed. In visual experience design, you need to pay attention to the product appearance, animation effect, and color matching to create delightful visual effects.

In mobile application development, completion latency refers to a period from inputting a touch instruction to completing UI refresh and reaching a readable stable state. It covers response latency, animation duration, and loading completion latency. Completion latency is critical to user experience design and directly relates to user satisfaction and experience. Response latency is a key metric for evaluating smooth interaction experience and will be described in [Smooth Interaction Experience Design](#section1552815191113). Animation duration and loading completion latency are the key to evaluating the visual smoothness experience. Animation duration is designed by a third-party application based on the actual scenario and guaranteed by the third-party application. For details about loading completion latency, see [Smooth Visual Experience Design](#section1374318811135).

#### Smoothness Evaluation Metrics

Completion latency reflects user experience about response speed, and mainly affects user experience evaluation of touch interaction timeliness and enjoyment. When the completion delay is lower than a specific threshold, the smoothness of user experience is no longer improved. The following table lists the recommended metrics.

| Level-1 Metrics | Level-2 Metrics | Recommended Metrics |
| --- | --- | --- |
| Completion latency | Completion latency of a component response | tCompletion latency: ≤ 600 ms |
| Completion latency of a component display |  |  |
| Completion latency of a third-party application startup | tCompletion latency: ≤ 1100 ms |  |
| Completion latency of a third-party application page switchover |  |  |
| Completion latency of an in-application tap operation | tCompletion latency: ≤ 900 ms |  |

The terms in the table are described as follows:

- Third-party applications: Applications developed and provided by independent developers or companies and downloaded from application stores or other channels, such as social media applications, games, and tool applications.

- Component display: A process in which a component is displayed on the UI after a user triggers the component invoking mechanism.
- Component response: When a user performs a specific operation on a component, the component provides feedback to the user in a manner such as a shape, a color, or a position change.

The following table lists the scenario-specific tasks recommended for the completion latency test.

| Level-1 Metrics | Level-2 Metrics | Startup Method | Example Task |
| --- | --- | --- | --- |
| Completion latency | Start of a third-party application | Cold start | Starting social software and payment software |
| Page switching of a third-party application | Initial launch | Putting dialog details in a message list |  |
| Completion latency of a component display | Initial launch | Popping up by keyboard in the input method |  |
| Completion latency of a component response | Initial launch | Enabling Bluetooth |  |

The terms in the table are described as follows:

Cold start: When an application is started, no process of the application exists in the background. The system creates a process and allocates it to the application to start the application.

Evaluate and optimize the application based on the completion latency. The following figure shows the comparison before and after optimization.

**Figure 2**Comparison of the application launch before and after optimization 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d3/v3/LccJq5mpTk-ZNnVEQlouGA/en-us_image_0000002823965583.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=B163E92E0EFBDDB27DC47A74B8407B6142AA3FFF3DA2E7D4DA16B7209FF197B6)

#### Smooth Interaction Experience Design

Interaction experience design connects products and users by aiming to create a pleasant and efficient user experience. Smooth interaction experience allows users to enjoy products and services more naturally, improving user satisfaction and loyalty. Smooth interaction experience cannot only reduce a cognitive burden of a user, improve operation efficiency of the user, but also enhance a sense of trust and enjoyment of the user in using a product. Therefore, interaction design is crucial to improving product competitiveness and user experience. To ensure smooth interaction experience, perform the following steps:

1. Design the interaction UI and layout interaction elements in line with the design principles.
2. Select a touch gesture based on an interaction manner. A correct touch gesture enables a user to operate more intuitively and naturally, thereby improving user experience. Touch gestures are classified into basic gestures and system gestures. You need to deeply understand user behaviors and habits and select proper touch gestures subject to specific scenarios.
3. Evaluate the interaction smoothness based on evaluation metrics. The evaluation metrics provide objective criteria for evaluating the interaction experience quality. Monitor and analyze evaluation metrics, establish an intuitive understanding of user experience, identify problems in interaction experience, and take optimization measures to ensure that the interaction smoothness meets user expectations.
4. Perform iterative optimization based on assessment result. You can iteratively optimize applications based on evaluation results to meet user requirements and provide better experience.

#### Design Principles

Design specifications and principles are the basis of UI design. They help you build UIs that are reasonable, easy-to-use, and user-friendly. During the design process, you need to comply with the following principles:

- Consistency: The display mode and operations of interaction elements must be consistent so that users can easily understand and use different pages or modules. The consistency principle can reduce users' cognition and memory burdens and improve operation efficiency, because an operation manner learned by users on a page or module can be migrated to another page or module without re-learning.
- Simplicity and usability: This principle is to remove redundant and complex functions and elements if possible and use clear elements to avoid information overload. Excessive elements will distract users' attention from the main functions. A simple and easy-to-use design can reduce users' cognitive burden, improve use efficiency, and enable the users to focus more on completing a task, thereby improving user experience.
- Clear feedback: The application must respond immediately after a user operation. A good feedback mechanism enables users to clearly perceive interaction with the application, improving smoothness. When a user performs an operation, the application should provide feedback immediately so that the user can know whether the operation is successful how to perform the next step. This enhances a sense of control and confidence of the user on the system, and improves user satisfaction and experience quality.

In UI design, you should flexibly apply design principles based on specific product features and user requirements.

#### Touchscreen Gestures

[Touchscreen gestures](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-touchscreen-0000001928273206#section328711113449) are specific gesture actions performed by a user on a touchscreen to interact with a device. Basic gestures refer to the most basic touchscreen gestures, including common actions such as tap, double-tap, long press, and scrolling. Basic gestures are not only simple and easy to learn, but also provide an intuitive operation manner for a user, so that the user can interact with and operate a device more easily.

#### Smoothness Evaluation Metrics

Response latency refers to the time from the time when a user inputs a touch instruction to the time when the system responds to the instruction. It is classified into tap response latency and scrolling response latency.

- Tap response latency: indicates the time taken by the system to respond to and display the corresponding content after a user taps a button or link.
- Scrolling response latency: indicates the time taken by the system to respond to and update the content when a user swipes a page or an application.
  Response latency mainly affects user experience of touch interaction timeliness, control, and enjoyment. Users expect the system to respond quickly to their operations to obtain immediate feedback. Response latency should be within the longest waiting time acceptable to users. Research shows that users' perception of response latency is subject to a certain threshold. Though response latency exceeds this threshold, shorter response latency brings smoother user experience. However, if response latency is close to or shorter than the threshold, the improvement by continuously reducing response latency for smooth experience is no longer obvious. Therefore, it is crucial to balance the response latency and the user perception threshold.

Tap response latency can be classified into application launch response latency, page switching response latency, and component display response latency. Scrolling response latency can be classified into flinging response latency and dragging response latency. The following table lists the recommended metrics for perception smoothness.

| Level-1 Metrics | Level-2 Metrics | Recommended Metrics |
| --- | --- | --- |
| Touch response latency | Application launch response latency | tResponse time ≤ 100 ms |
| Page switching response latency |  |  |
| Component display response latency |  |  |
| Scrolling response latency | Flinging response latency | tResponse time ≤ 80 ms |
| Dragging response latency | tResponse time ≤ 60 ms |  |

The following table lists the scenario-specific tasks recommended for the response latency test.

| Level-1 Metrics | Level-2 Metrics | Startup Method | Example Task |
| --- | --- | --- | --- |
| Tap response latency | Application launch response latency | Cold start | Starting a third-party application |
| Page switching response latency | Initial launch | Redirecting a third-party application page |  |
| Component display response latency | Initial launch | Popping up through keyboard in a short message dialog |  |
| Scrolling response latency | Flinging | Initial launch | Flinging a list up and down |
| Dragging | Initial launch | Dragging a list up and down |  |

#### Smooth Visual Experience Design

Visual experience design focuses on users' visual perception and experience during product design to achieve aesthetic, comfortable, and smooth design. The specific steps include overall style design, color matching, and layout. Animation design is a key step to ensure application smoothness. With carefully designed animations, users can more intuitively understand UI changes and interaction operations, thereby improving their satisfaction and experience with the product. The following steps are required to ensure smooth visual experience:

1. Design animations based on design principles. When designing an animation, determine its type, duration, speed, and effect to meet user experience and interaction design principles. Consider users' psychological cognition and habits and ensure that the animation design can guide users to complete operations, improving users' operation efficiency and enjoyment.
2. Select an implementation mode based on the animation. After the animation design principles are determined, select an appropriate implementation mode compliant with the specific technology and platform. When selecting a proper implementation mode, consider the complexity, performance requirements, and cross-platform compatibility of the animation. For details, see [Animation Usage Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-animation-usage-guide) and [Page Transition Animation (Not Recommended)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-page-transition-animation) in Best Practices.
3. Evaluate the animation smoothness based on metrics. After designing and implementing an animation, evaluate its smoothness based on metrics such as the loading latency and the maximum number of consecutive lost frames. The evaluation can help you identify and solve performance issues to ensure smooth interaction experience for users.
4. Perform iterative optimization based on evaluation result. You can iteratively optimize applications based on evaluation results to meet user requirements and provide better experience. For details about how to minimize frame loss, see [Optimizing Frame Loss for Long List Loading](https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-best-practices-long-list).

#### Design Principles

Animations can provide more vivid and interesting UIs, increase users' interest in the product, and improve user experience. For details about the design principles, see [Design Principles](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/animation-design-principles-0000001750237392) in the animation guide.

#### Animation

Animation covers two aspects: animation effects and effect properties. Animation effects indicate how to move a component, and effect properties indicate where to display the component and what to display. Effect properties are called properties for short, which cover layout, background, and appearance. The animation drives property changes frame by frame to produce an animation effect of one frame. Common animations include transition animations and property animations. When a transition occurs, especially when a large part of UI is changed, check whether the backgrounds of the previous and next pages are the same to avoid flicker. If the background color must be changed, you can use animation for transition. For details, see [Animation](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-animation-0000001750078484) in Universal Design Guide.

In scenarios where multiple animations are involved, pay attention to the cooperation between animations to avoid animation exceptions caused by differences in factors such as the animation start time and animation curve.

#### Smoothness Evaluation Metrics

Objective metrics for smooth device UI perception include:

- Loading completion latency: indicates the duration from the time when a page starts to be loaded to the time when all placeholders of an application are loaded.
- Maximum number of consecutive lost frames: indicates the maximum number of consecutive frames that fail to be displayed because the refresh frequency of the display is lower than the preset frame rate during the process from the time when the page starts to respond to changes to the time when the page ends to be refreshed. Generally, if the number exceeds 3, the user can obviously perceive frame freezing and frame loss. A larger value indicates a longer frame freezing time.

(1) Loading completion latency reflects a duration of a process in which an element component appears after a new page appears, and mainly affects a user's evaluation on touch interaction timeliness, continuity, and enjoyment.

Loading completion latency reflects the time required for displaying an element component after a new page appears. This directly affects users' evaluation on touch interaction timeliness, continuity, and enjoyment. A long loading completion latency deteriorates user experience. The user may be impatient due to a long waiting time, and even give up using the application. A short loading completion latency can improve user satisfaction and user loyalty. The following table lists the loading completion latency for perception smoothness.

| Level-1 Metrics | Level-2 Metrics | Recommended Metrics |
| --- | --- | --- |
| Loading completion latency | Startup loading completion latency | tAnimation duration ≤ 1100 ms |

The following table lists the scenario-specific tasks recommended for the loading completion latency test.

| Level-1 Metrics | Level-2 Metrics | Startup Method | Example Task |
| --- | --- | --- | --- |
| Loading completion latency | Startup loading completion latency | Cold start | Starting a third-party payment application |

(2) Maximum number of consecutive lost frames

The maximum number of consecutive lost frames reflects image discontinuity and frame freezing. A value closer to 0 indicates smoother user experience. The following table lists the metrics for perception smoothness.

| Level-1 Metrics | Level-2 Metrics | Recommended Metrics |
| --- | --- | --- |
| Maximum number of consecutive lost frames | Maximum number of consecutive lost frames during page scrolling | 0 frames |

The following table lists the recommended test tasks for the maximum number of consecutive lost frames.

| Level-1 Metrics | Level-2 Metrics | Startup Method | Example Task |
| --- | --- | --- | --- |
| Maximum number of consecutive lost frames | Scrolling | Cold start and high-speed scrolling | Swiping on the home screen of a third-party application |

Optimize the application to reduce the maximum number of consecutive lost frames. The following figure shows the comparison before and after optimization.

**Figure 3**Comparison of the maximum number of consecutive lost frames before and after the optimization 
![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/pVQkA3UWRjWqaosHSe4xHQ/en-us_image_0000002795565534.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130728Z&HW-CC-Expire=31536000000&HW-CC-Sign=8395350E18294FA34D41CE0B554E4C1DBDAB7E8E254A6E48C8F334EE4F0E4C01)

#### Summary

Smooth and intuitive UIs can enhance the participation and enjoyment of users, and improve user satisfaction and use experience of a product or a service. This document focuses on how to design and implement smooth applications from the perspectives of interaction smoothness and visual smoothness.

- The basic requirements for smooth interaction experience include conforming to user habits, consistent style, and clear feedback.
  Conforming to user habits means that an interaction design of an application should comply with users' operation habits, so that users can quickly get started without being unfamiliar with the application. Consistent style indicates that the overall style and interaction mode of the application should be consistent, to avoid abrupt changes of the UI style or operation logic. Clear feedback means that after a user performs an operation, the application can clearly provide feedback to notify the user of a result or state of the operation, to avoid confusion and perplexity of the user. Meeting these basic requirements enables users to feel more natural and comfortable when using applications.
- The basic requirements for smooth visual experience include stable frame rate, timely response, and timely loading.
  Stable frame rate means that a running application can maintain stable frame rate output, to avoid frame freezing and image flicker, so that a user can experience smooth UI switching and animation effects. Timely response indicates that an application quickly responds to user operations, enhancing the immediacy and efficiency of interaction. Timely loading means that an application quickly loads and displays the required content and functions, avoiding long-time waiting or frame freezing and improving user experience and participation. The satisfaction of these basic requirements enables users to experience the efficiency and smoothness of applications.

The above basic requirements ensure the smoothness of applications, and the completion latency intuitively reflects user satisfaction and user experience.

During application experience design, you need to consider the impact of completion latency when designing and optimizing mobile applications to improve user experience smoothness. The measures to reduce latency include optimizing code, reducing unnecessary background tasks, and using efficient algorithms and data structures. Proper system architecture and server performance are also critical to reducing response latency. In addition to technical optimization, you also need to pay attention to the impact of response latency on user experience. You can design intuitive interaction UIs, proper animation effects, and optimized user interaction processes to further reduce latency perceived by users.
