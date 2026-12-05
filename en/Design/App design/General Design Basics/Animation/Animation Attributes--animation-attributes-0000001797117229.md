---
title: "Animation Attributes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/animation-attributes-0000001797117229
fileName: animation-attributes-0000001797117229
lang: en
section: "Design > App design > General Design Basics > Animation"
updated: "2025-10-31 08:47:25"
---
# Animation Attributes

Any type of animation consists of the following attributes: duration, curve, and frame rate. These basic attributes form indispensable basic elements of animations. Different combinations of these attributes can create animations of different styles and characteristics, such as steady, lightheartedly, merry, and soothing.

#### Duration

Animation duration varies for different types of elements and scenarios. Animations that last too long or too short will make users uncomfortable. This section details how the duration should be designed to accommodate different types of animation effects.

#### Unit

The animation duration is usually in milliseconds (ms). 1 second equals 1000 milliseconds. When the frame rate is 60 fps, one frame is equal to 16.67 ms.

#### Complexity

It takes more time to express complex animations than simple animations, and animations are designed based on the characteristics of graphics.

|  |  |
| --- | --- |
|  |  |
| **Simple animation** The status change is expressed only through the change of colors. Duration: 100 ms | **Complex animation** A rotation animation takes some time to display. Duration: 300 ms |

#### Regions

Animation takes place within a certain range, and a small range movement takes less time than a full-screen movement.

|  |  |  |
| --- | --- | --- |
| **Movement in a small range** Toggle. Duration: 150 ms | **Movement in some areas** Deleting a list. Duration: 200 ms | **Movement in full-screen** Opening an image. Duration: 350 ms |

#### Curves

The curve and duration cooperate with each other to produce the rhythm of animation. By adjusting the curve, you can make an animated object speed up or slow down, rather than moving at a constant speed. The movement of objects in the real world takes time to accelerate and slow down.

Transitions without moderating curves are stiff and mechanical.

#### Animation Curves

The animation curve, also known as the animation interpolator, is essentially a method of adjusting the speed of the moving object on the timeline.

|  |  |  |  |
| --- | --- | --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164722.81635874496783064033996069384486:50001231000000:2800:A93CE04D96B5445CBCCB09E113762E6E9462F14115449585BCADF28683EE6C77.jpg) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164723.18884256674963420328563871642448:50001231000000:2800:4F932343460E9F167E9FB871F345976FF19D0D08228A8D6176CE8CA3E75AF7F5.jpg) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164723.49185417764089580105186055009713:50001231000000:2800:7B1FC23D9C024984CF448C1603F492B16075D893F7292E3FACDF02E01A10F3C7.jpg) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164723.62981885051016309458726346274168:50001231000000:2800:FB059EF6A95DFE164B00FA939D28FFEC9659EBD27D87C5E6A7319B1C81811989.jpg) |
| Linear | Easing | Spring | Others |

#### Bezier Curve

Bézier curve is a mathematical curve and is widely used in animation design. By form, it can be divided into: standard curve, deceleration curve, and acceleration curve.

- Standard Curve

The object is stationary at the start, accelerates to a peak velocity, and then slows down to become stationary again at the end. The acceleration phase takes less time than the deceleration phase.

Usage: Use such a type of curve for objects that remain within the users' line of sight before and after movement, to create realism and credibility.

Applicable scenarios: image zooming, tab switching, and switch toggling on/off.

cubic-bezier(0.40,0.00,0.20,1.00)

**Other Types of Standard Curves**

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164723.55051648090314256354799147591311:50001231000000:2800:4A4B56B6E9B9481836719EA047E8D858FAABB90E632C00AA36BD791DD05DF87B.jpg) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164723.74744704988358576475643728165900:50001231000000:2800:962F3D72E06F69EE0345C9A40C590803A2389F6868F964431C286DFD25A2E6A2.jpg) |
| cubic-bezier(0.20,0.00,0.10,1.00) | cubic-bezier(0.33, 0.00, 0.67, 1.00) |

- Deceleration Curve

The object moves at the highest speed at the beginning, gradually slows down over the course, then halts entirely at the end.

Usage: Use such a type of curve for objects that appear in the line of sight. The natural slowdown at the end allows human eyes to follow the objects.

Applicable scenarios: appearing of dialog boxes.

cubic-bezier(0.00, 0.00, 0.40, 1.00)

**Other Types of Deceleration Curves**

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164723.21363386919696199286728889987232:50001231000000:2800:C9636C90462C84FE0252BCC225C11C601C479158A9C4DE9730B5352C57AA9867.jpg) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164723.71348776198579219396078888799678:50001231000000:2800:C2AD1CA84DD8C8A1E9C5189F8C84395D3BA91CCE346796FBC0304C0894E69234.jpg) |
| cubic-bezier(0.00, 0.00, 0.20, 1.00) | cubic-bezier(0.00, 0.00, 0.00, 1.00) |

- Acceleration Curve

The object is stationary at the beginning, then starts slowly and ends fast at full velocity.

Usage: Use such a type of curve for objects moving out.

Applicable scenarios: exiting of windows and deleting widgets.

#### Spring Curve

Spring curve is a physical curve for which the curve formula allows the speed to be variable as a parameter. The same group of parameters can generate different curves at different speeds. Physical property parameters such as rigidity and damp help produce natural spring effect.

- interpolatingSpring curve

The interpolatingSpring curve is determined by four physical attributes: stiffness, damping, mass, and velocity.

| Name | Description |
| --- | --- |
| Stiffness | Extent to which an object resists deformation in response to an applied force. |
| Damping | Force that converges the vibration of the spring by the shock absorber. Damping reduces the amplitude of the spring over time until the spring stops. |
| Mass | Mass of the object attached to the spring. |
| Velocity | Initial velocity of the object attached to the spring. |

- springMotion and responsiveSpringMotion curves

The springMotion and responsiveSpringMotion curves are determined by response, damping fraction, and overlap duration.

| Name | Description |
| --- | --- |
| Response | Period of the undamped natural oscillation. |
| DampingFraction | Damping applied to the animation value. |
| overlapDuration | Duration for animations to overlap, in seconds. |

The interpolatingSpring curve type and the springMotion or responsiveSpringMotion curve type can be converted to each other to produce the same animation effect.

interpolatingSpring: Stiffness: 128, Damping: 12, Mass: 1, Velocity: 0

springMotion: Response: 0.555, DampingFraction :0.53

- Critical Damping

Critical damping allows objects to reach the stable equilibrium state in the minimum amount of time without oscillating.

- Underdamped

The damping is weak, and objects consume rigid energy by oscillations, and finally achieve a stable equilibrium state.

- Overdamped

When the damping is too large, the animation curve of objects is attenuated more slowly, and finally the stable equilibrium state is achieved.

- Characteristics of elastic curves

**1. Automatic matching of interruptible duration**

a. Interruption means an update to the status of the target point. The new animation inherits the velocity of the previous one, delivering a natural transition experience.

b. The interruption time is not fixed. After the interruption, the animation motion duration is naturally matched. For inelastic curves, the duration must be manually specified.

**2. Velocity inheritance**

a. Under the same group of elastic curve parameters, different velocity values are passed in, changing the curve form to some extent. This makes the animation more user-friendly.

**3. Natural duration**

a. The duration is affected by the elastic parameters, attribute changes, velocity passed in, and precision algorithm.

b. The elastic curve is a physical model, and the automatic calculation of the motion duration is more in line with the natural law.

- Design principles

Usage: Use such a type of curve for objects that move with the hand or that need to display the spring characteristics.

Application scenarios: scrolling the list up and down, turning pages left and right on the home screen, and swiping up to exit the application.

**1. Gesture animation**

|  |  |
| --- | --- |
|  |  |
| Hand speed inherited (kinetic energy) | Hand speed not inherited (potential energy) |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164723.58281374697331728323884358840577:50001231000000:2800:3894B3133F5ED228C9E4EC63D247250CE96604B4C90B7DEE77B929D4840E39AF.png) Fling (fast/slow) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164723.28656229957635347270827580850234:50001231000000:2800:EAF79A7590152D980EF25E4B5B57C82AAA9AD8CEE7631294F0EAC1781B7596A7.png) Long press |
|  | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164723.86630698860906873355337179795099:50001231000000:2800:BAF29C3EFC44FC660BB1622BAE770D290038F86B40179C94420DD879E4D9ED26.png) Drag |
|  | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164723.01013354165244132195953484971723:50001231000000:2800:4226686FBB704B80A487D5515E187A09F31F674378419DF16F384F9DC14C338A.png) Touch |

**2. Transition animation**

|  |  |
| --- | --- |
|  |  |
| Transition animation of level switching | Prompt event entry animation |

**3. Micro animation**

Micro animations apply the effect of multiple oscillations to a small-sized element. (Research based on human factors is required.)

|  |  |
| --- | --- |
|  |  |
| Icon micro animation example 1 | Icon micro animation example 2 |

For details about elastic curve development, see [Spring Curve](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-spring-curve).

#### Frame Rate

Frame rate is given in the number of frames per second (FPS). To allow animations to be perceived as smooth, the frame rate must be 10 to 12 fps. This is called visual persistence. Faster animation requires a higher frame rate to ensure smoothness.

Effects at different frame rates with the same duration and distance (The differences between 90 fps and 120 fps may not be perceived due to the limitations of the browser player.)

#### Frame Rate of Interactive Animations

The animation frame rate, consistent with the refresh rate of 60 Hz generally used by mobile device screens, can achieve the best motion effect. Different from watching animations, interactive animations require higher frame rate stability. Otherwise, frame freezing may occur.

|  |  |
| --- | --- |
|  |  |
| 60 fps | 30 fps |

#### Pure Animation Frame Rate

Pure animations, such as the operation guide animations, do not require frame rate as high as that of interactive animations. The basic frame rate of the early Disney hand-painted animation is 24 fps, which can also meet the requirements for smooth watching. Animation with a higher frame rate delivers a more delicate visual experience, especially for fast-moving animations. The frame rate of 8 fps is used for some animations, which is more of animated style needs.

|  |  |
| --- | --- |
|  |  |
| 60 fps: The animation is smooth and exquisite. | 12 fps: Due to a low frame rate, the change between two frames of an element is too large, and the intermediate state is missing. |

#### Style

You can express different animations by adjusting duration and curve parameters for different transitions and features. For example, more use of elastic animations will make the animation style of the product more flexible and lively.
