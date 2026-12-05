---
title: "Intelligent Cockpit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/smart-cockpit-0000002045925712
fileName: smart-cockpit-0000002045925712
lang: en
section: "Design > App design > Device Design"
updated: "2025-10-31 09:16:53"
---
# Intelligent Cockpit

#### Overview

The intelligent cockpit is a smart mobile space, typically centered around one or more displays. When combined with intelligent in-cabin hardware devices, it provides users with enhanced driving and entertainment experiences. Therefore, the system and application experience of the intelligent cockpit screen is critical for users.

To design excellent intelligent cockpit applications or services, you need to be familiar with and make full use of the hardware features, usage methods, and applicable scenarios.

|  |  |
| --- | --- |
| Hardware Features | **Display**: To meet the requirements of different vehicle models, the intelligent cockpit can be equipped with various screens. The following figure shows the common screen sizes. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171652.31474034379562573923668474834296:50001231000000:2800:95ED8C1DFC828DABE38EDAF37C378A8B54E0F1547B819F337385230DE1912B10.png) **Camera**: Since vehicle cameras are important sensors for intelligent cockpits and autonomous driving, intelligent cockpits typically integrate several camera-based systems, including the camera monitor system (CMS), driver monitoring system (DMS), and occupant monitoring system (OMS), and standalone cameras such as the backup camera and gesture camera. **Audio**: Intelligent cockpits feature robust spatial audio input and output capabilities, typically equipped with in-vehicle surround speakers, driver headrest speakers, and external speakers. **Lighting**: Intelligent cockpits are typically equipped with external lighting (such as high and low beam headlights, external signal lights, and external ambient lights) and interior lighting (such as ambient lights and reading lights). These lights can be customized for brightness, dynamic lighting effects, projection of patterns, and video animations to provide alerts and interactive ambiance for the driver and other road users. **Seat**: In an intelligent cockpit, seats can be adjusted to optimal positions based on different scenarios. Beyond basic adjustments like horizontal movement, height, and backrest angle, these smart seats also provide rotation, leg rests, shoulder support, and side bolster adjustments for personalized comfort. They are equipped with additional features like heating, ventilation, massage, memory settings, and welcome functions, ensuring a comfortable experience for both drivers and passengers. **Air freshener**: The in-vehicle air freshener evenly disperses fragrance throughout the vehicle using the air conditioning system and allows users to adjust the scent intensity based on the selected mode. **Biometric authentication**: The fingerprint recognition, facial recognition, voiceprint recognition, and iris recognition are usually employed. **Geographical location**: Users can obtain the geographical location of the device using technologies such as GPS. **Others**: Sensors such as gyroscopes and accelerometers can provide information on the motion status of the intelligent cockpit. |
| Usage Methods | **Long-distance use**: The physical distance between the human eyes and the cockpit visual display system (such as the instrument panel and central control system) ranges from 60 cm to 70 cm, which is about twice the distance between the eyes and a mobile phone or tablet. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171652.19987981495438103061717277356381:50001231000000:2800:3A8F03DD82D704CC60C27FAA867D28ABA1B02E7DB85DCA528A95125AB4F89FF5.png) **Dual-task concurrency**: When driving, users interact with the cockpit system in a "dual-task" mode. Since they must maintain sufficient visual focus on the road, their interactions with the cockpit system are typically brief glances rather than sustained gazes. **Multimodal interaction**: In addition to conventional touch operations, intelligent cockpit applications must support interaction modes such as voice, gesture, steering wheel, and remote control. HUAWEI HiCar applications, in particular, need to accommodate voice, steering wheel, knob, and button interactions. |
| Applicable Scenarios | **Driving assistance**: In driving scenarios, the intelligent cockpit not only provides navigation but also offers additional service recommendations, delivering a more reassuring and comfortable driving experience to users. **In-vehicle entertainment**: When not driving, users can enjoy movies and music in the cockpit. The combination of surround sound and ambient lighting enhances the experience, providing an immersive environment. |

It is recommended that your application support stepless adjustment.

#### Application and Service Design

#### Ensuring Basic Experience

When designing applications and services, you must focus on a consistent cross-screen user experience and comply with basic UX requirements. Failing to do so can compromise the user experience. For example, if the touch target of a UI element is too small, users may struggle to interact with it successfully, making it difficult for them to complete the intended task. For details, see [Application UX Standards](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-overview-0000001760867048).

#### Ensuring Driving Safety

The use of intelligent cockpits is crucial for user safety. In driving scenarios, users must prioritize the primary task of driving safely while interacting with the cockpit system using limited attention. To ensure driving safety, the design of applications and services in intelligent cockpits should adhere to principles of safety, controllability, and efficient operation. For specific requirements, see *Intelligent Cockpit UX Standards*.

#### Designing Application and Service Experience

**Using built-in components**

Use system-provided built-in components such as bottom tabs, title bars, and dialog boxes to reduce the design and development workload while ensuring a good basic experience. If necessary, customize the style and size of the components to reflect your brand features.

**Picking the appropriate application architecture**

Select a proper architecture for your application based on service characteristics. It is recommended that the column layout be used with frequently used, important features placed in the left column. The following figure shows common column layouts.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171652.30036804581537832580359042031202:50001231000000:2800:6FA959550E6342509876B61E3EB5FE1887073AA8B31156DCF1CF2FC84590ED60.png)

The single-column layout is ideal for utility applications with simple hierarchies, where content is primarily displayed using immersive models and widgets, such as Weather.

The dual-column layout (A+B) is well-suited for content-based applications whose content primarily consists of lists and images, such as Music, Video, and Driver's Guide. For such applications, you can add shortcuts such as the audio player and search function to the list on the left.

The triple-column layout (A+B+C) is applicable to efficiency-oriented applications with complex structural hierarchies, such as Calendar.

**Considering hardware obstruction**

To ensure proper page display and an uninterrupted user experience, avoid placing key information and important operation components in areas that may be blocked by the steering wheel when designing applications or services.

Diversify the interaction modes. This can significantly enhance the efficiency and quality of user interactions. For example, voice, gestures, steering wheel controls, knobs, physical buttons, and remote controllers are all effective interaction modes. For more interaction modes, see [Human-Machine Interaction](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/hmi-overview-0000001795410269).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171652.25004703825848462521652878765956:50001231000000:2800:DF32D4DBBC4496AE219E7A30AF3E8E9E5503B59F75B303ECDEAA38E65DDFE3D6.png)

Other key considerations

When designing a navigation application, which is the most commonly used category of application in driving scenarios, prioritize driving-related functions and allow drivers to obtain essential information from quick glances at the screen.

Key screens include the home screen, destination search screen, route selection screen, and navigation screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171652.43382218331898407053791032694175:50001231000000:2800:28787DC8835E6957E2D297D1C5650AA9A7BDF6F3D6F3D60EBB53C1650361ABE7.png)

Special notes for HUAWEI HiCar application design

HUAWEI HiCar displays are characterized by a variety of sizes and a relatively wide aspect ratio, with some screens being small in size. When designing applications and services for HUAWEI HiCar, it is essential to optimize the use of screen space to display more content effectively.

For navigation applications, sufficient screen space must be allocated to display the map during navigation, enabling users to quickly assess their current location and route.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171653.00612447926424969353419918586746:50001231000000:2800:E076D00BA271428B13E8D4E1D248102470FE58C1D05BB316A84929B9A31BC33C.png)

For content such as images, widgets, and video previews in entertainment applications, use scaling and stretching techniques to adapt to various screen sizes, ensuring a visually appealing and reasonable display effect. Avoid situations where a single image exceeds half the height of the screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171653.88065071504948362839488912701977:50001231000000:2800:0850060A2E7E3B6CD463DFDCDEE48208CC10952AF19FE304B54DBFB518D6A92F.png)

For audio players in entertainment applications, adapt the full-screen music playback UI to various screen sizes, ensuring all key functions are displayed completely. Additionally, employ responsive layout techniques to adjust content such as album covers based on the screen size.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171653.34723344236546141739955972589864:50001231000000:2800:FAFC4DF7E3C028C31A43E1EB67DD5A12D3F27623D6174DE21D0B5148FA6A9712.png)

For video players in entertainment applications, render video content with proportional scaling and center-aligned framing to prevent aspect ratio distortion or content clipping. For vertical short videos, position the comment feed panel on the right to maintain a balanced screen layout. For details about the responsive layout techniques, see "Layout."

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171653.38799037714764193890317952792154:50001231000000:2800:163A54A93C731DB9A6A51CD2E906D5E1A30A34B28E951E670170212DEBA9EEA7.png)

For details about the responsive layout techniques, see [Layout](https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-layout-0000001748539680).

#### System Features

#### Premium Car Features

**Dark and light modes**

Your application must support both dark and light modes.

**Multi-window interaction**

Your application should support windows in full-screen, two-thirds screen, and one-third screen modes, with layouts tailored to resemble those of tablets, foldable devices, and mobile phones in portrait mode, respectively. It is recommended that your application support stepless adjustment.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171653.77836197242098061997988962505828:50001231000000:2800:7159A8DE31C88E8BB02BA48BFA851308A71F6274D7CBC051D91757FDC30AC187.png)

#### HUAWEI HiCar System Features

**Dark/light mode**

Your application must support both dark and light modes.

**Immersive navigation bar**

To facilitate the display of information such as the time and enable easy navigation between the home screen and frequently used applications, HUAWEI HiCar features a persistent system navigation bar with the following features:

1. When the device's screen height-to-width ratio is greater than 1:2, the navigation bar is positioned on the left side of the screen; when the ratio is less than 1:2, it is placed at the bottom of the screen.

2. The content area of applications may include the width of the navigation bar to achieve an immersive effect. However, important information and functions (such as application navigation) should be positioned away from the system navigation bar to avoid overlap.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171653.39721963745099707845542575199752:50001231000000:2800:9C98D903AEAF958150F11721523F02E367A238C2A38BDD70885153AC96BB2E18.png)

**Split-screen mode for navigation and other applications**

To facilitate scenarios where navigation and other applications are used concurrently, the system supports the split-screen mode. Below lists split-screen rules applied to different screen sizes:

1. Split-screen mode is unavailable for displays under 9 inches or with ultra-wide aspect ratios.

2. Standard rectangular displays support a 1:2 split ratio (left window/right window), with individual application windows maintaining a 9:5 aspect ratio.

3. Vertical orientation displays and compact screens utilize a 1:1 split ratio.

It is strongly recommended that your application support stepless window size adjustment.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031171653.94186058395273876775984698885167:50001231000000:2800:48D40773D720005B526040D7829033DE5AFFEC964B8908942039D314A60B4476.png)
