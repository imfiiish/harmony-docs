---
title: "Service Widget"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/system-features-service-widget-0000002087671904
fileName: system-features-service-widget-0000002087671904
lang: en
section: "Design > App design > System Features & Capabilities > System Features"
updated: "2025-10-31 08:49:40"
---
# Service Widget

#### Overview

A service widget (often simply referred to as a "widget") in HarmonyOS serves as a vessel for information and interactivity. It offers users a streamlined and efficient experience by presenting timely, essential, and practical data and functionalities from applications or atomic services.

#### Introduction

Widgets present important information about HarmonyOS applications and atomic services directly on the home screen, allowing users to engage with them through shortcut gestures for quick and lightweight interactions. At the heart of widget design is the goal of presenting users with intuitive and clear information, while seamlessly integrating smart features that enrich the user interaction. These widgets should be crafted with flexibility in mind, ensuring they can adapt to a variety of devices and provide a consistent user experience.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164930.94584266916684634847680834942929:50001231000000:2800:ABB419A65759DCBB48F4453CBBEBEAED4A63D50CC3CC75DFD2C0455043DCDBB7.png)

#### Entries for Adding Widgets

Users can easily search for and manage widgets via multiple entries provided by HarmonyOS.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164930.16140405431016557587414693065772:50001231000000:2800:9C67640FC4A5D11E4BDC5804B89E85D995C9FCE4971168CB25E659E798998FD9.png)

- Entries on the home screen or lock screen

On the home screen, users can touch and hold an application icon or pinch with two fingers to search for a service widget, select a size, and add the service widget to the home screen. On the lock screen, users can touch and hold the clock icon or pinch with two fingers to search for and add lock screen widgets.

- Entries in applications

Users can touch and hold a widget that can serve as a service widget in an application to directly add it to the home screen. Alternatively, they can access the corresponding widget panel through the system service panel of an atomic service to add the widget to the home screen.

- Entries in atomic services

Users can tap **More** in the capsule located at the upper-right corner of an atomic service to open the atomic service panel, from which they can select and add a widget directly to the home screen.

#### Experience Principles

- Highlight service content rather than always using widgets as redirection entries

Limit the use of buttons and other operation components. If your widget contains only one group of information, allow users to access the service or application by tapping the widget. Thus, do not use buttons unless the content to display contains a button tapping instruction. Cluttering widgets with too many buttons and operation components can detract from their primary purpose of displaying service information, and make them look more like a collection of shortcuts or entry points. This should be avoided to maintain a clean and focused design.

- Make good use of the limited space of widgets

Due to limited space in a widget, properly arrange text, images, and operation entries. Generally, users do not spend a long time browsing a widget. Therefore, displaying too much information on it may affect reading experience. You are advised to arrange more content on larger-sized widgets. Before designing operable buttons in a widget, consider the touch target to minimize the chance of misoperation. In addition, to avoid conflicts with system interaction gestures, do not design interaction gestures like swiping, dragging, and touching and holding on widgets.

- Display only necessary information and images

You are advised to display only one or two information points on a small widget. When designing larger-sized widgets, avoid providing entries that are too scattered. All information to be displayed must be related to an application's service capabilities. Do not provide irrelevant operation content, advertisements, or traffic entries. Design a neat UI for your widget and avoid using attention-grabbing colors that might distract from the content.

- Comply with the lightweight interaction principle

Simplify user-perceivable operations and allow users to directly access the service or a new service page. Do not define complex interactions and scenarios on a widget. Also, do not design workflow operations for a widget. For example, do not require users to tap a button to display level-2 operation options and select a command from them, or require them to touch and hold an icon or perform multi-finger gestures on a widget.

#### Widget Composition

A widget is primarily composed of the main content, the name of the associated application or atomic service, and the widget name. You should use the widget content and name to clearly convey the service information to users.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164931.68037320223288719168711927169760:50001231000000:2800:8E881C1C372A8FBAC8E07012AD9538C96CA6DCAE1EBE10C21FD7B222DCBB0B04.png)

- The name of a widget displayed in Service widgets is the name of the associated application or atomic service. Its display rule cannot be changed.
- An application can have different types of widgets. Users can switch between different widget dimensions and types on the widget management page.
- When providing service widgets for an application, you are advised to include the small 2 × 2 size option, which offers the best compatibility across different devices.

#### Widget Dimensions and Use Cases

- Round widgets for the lock screen and wearable devices
- Mini widgets for the home screen and lock screen
- Small widgets for the home screen
- Medium-sized widgets for the home screen
- Large widgets for the home screen

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164931.85641510018712521063799266340324:50001231000000:2800:DFBDB094244B3832DAAA40EB5A4F3ADCC28433D3B0411647A6C725E4427DFD78.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164931.89859228477081693495644162487583:50001231000000:2800:4C36B2BE5F3245F09C30B1046B336E19508E590DD9EEC5FCAA00FB9DEEAE03AF.png)

#### Widget-based Interaction

#### Basic Principles of Widget-based Interaction

- Consistency

A widget can contain multiple touch targets, allowing users to perform gestures to redirect to corresponding pages.

- Simple interaction

Do not make the entire widget responsive to swipe-left and swipe-right gestures. Avoid providing swipe-up or swipe-down gestures unless necessary. Refrain from designing interactions using complex gestures such as multi-finger or multi-tap gestures within the widget.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164931.52503524983589498811544451772182:50001231000000:2800:25736B8E60C4ED40D56CB92F0EC999D244B4FDD62AE59368A86499C9695ACC1B.png)

- Conflict avoidance

Users can touch and hold widgets on the home screen to drag or manage them. Therefore, you should not design touch and hold or drag gestures for widgets.

#### Rules for Redirection to the Application UI via Widgets

- Users can tap a widget to go to the corresponding atomic service or application screen.
- When users return to the home screen from an atomic service or application interface, tapping the widget again will redirect them to the corresponding atomic service or application interface, not the last page they were on.
- When users return to the home screen from an application service interface, they will be redirected to the position of the current widget, rather than the application icon position. This is the principle of "returning to the place where you start".
- Widgets are the main entries for starting services, so avoid inconsistent interaction behaviors. That is, do not allow users to perform operations (such as touching) on widgets to go to pop-up, semi-modal, or other operation screens.
- After a user taps a widget, only the atomic service or application corresponding to the widget can be accessed.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164931.99790481787354129291697003365471:50001231000000:2800:5042EBB6AA3BC2BEEE816012A1B3CF94B0FAB7465167D5322F06EA8756DFEDD1.png)

|  |  |
| --- | --- |
| **Global back gesture** After the user accesses a service page by tapping a widget, a global back gesture should take them back to the originating point, which is the widget itself. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164932.65666678233527581852034541235749:50001231000000:2800:5880A17D0D3AC23CC50763680843918EC8EBA93C02AC73089DEBF41FFC1F8D83.png) |
| **Back button for the current screen** Users can tap the back button in the upper-left corner of the application UI to return to the previous screen within the application. This operation is available until there are no more previous screens, at which point the back button is no longer be presented. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164932.33503143441451671653875726300463:50001231000000:2800:CB833C894D1499C15D1A1C9E47C85EB3CEDF5034EB8E01483B0577DFC2B59A30.png) |

#### Touch Targets

Ensure consistent interaction logic for touch targets and screen content. Otherwise, users' judgment on operational content of the widgets may be affected.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164932.16697687652226948416247714161341:50001231000000:2800:C5B7DBA714EE3EB6E0FBBD82F5C1D0324AC838744F8102C9CBFD1809535DA3B6.png)

- (Recommended) Design only one touch target on a widget to reduce operation costs for users.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164933.25684781343413636548458561415464:50001231000000:2800:13BA01B2A93E75A6AB7F00F8FBCF0E08C7364054DC9DF9F0970CB750DCD00C6C.png)

- Clarify functional areas to avoid misoperations if a widget contains multiple touch targets.

- Widgets aim at providing intuitive service information for users, so do not put too many operation buttons on widgets, which make them disorganized.
- Provide a tap effect for each touch target to specify which elements can be tapped when you divide functional areas.
- Set a block whose content is highly associated with an application UI as an entire touch target.

#### Adding Widgets to the Home Screen

The system provides multiple entries (on the home screen, HUAWEI Assistant·TODAY, and within applications) for adding widgets to the home screen. Regardless of the entry chosen, unified interaction rules are applicable. You must configure the corresponding application/service name, widget name, and widget description for a widget before releasing it. Such information will be displayed to users when they add the widget, helping them quickly understand the provider and functionality of the widget during the search and browsing process.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164933.89763309494474542932301190788289:50001231000000:2800:C9EE4C3A0BD5DAE9CE2B6C475BDA6823F1DBCB0FF26052CB31F0E7634A9DF422.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164933.32963727970768112582283996075230:50001231000000:2800:212C148DA973495C920B0265CD407C4D1E8C8B315EFFA13C98EF345FF9804EE4.png) |

The widget name and description must be concise and clear. The name can contain a maximum of 30 characters, 2 to 7 characters recommended. The description can contain a maximum of 255 characters.

**Adding widgets to the home screen via in-application entries**

If an application contains widgets that can be added to the home screen, users can touch and hold the widgets in the application to reveal the widget menu.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164933.05810497261920550222540409946199:50001231000000:2800:1741DAEF9B18DE945E69EE5DE6DB036694BA63C16BBC579BD97F64B797FB8187.png)

The widget menu consists:

1. System-level widget addition menu, which cannot be modified after the capability is configured.
2. Application widget operation menu, including options to edit, sort, and customize the widgets.

System-level widget addition menu allows users to:

1. Tap Add to home screen to directly add the widget to a currently idle location on the home screen.
2. Tap More widgets to open the widget adding panel to view all widgets provided by the application or atomic service and select one to add it to the home screen.

#### Widget Editing and Multi Instances

You can configure multiple widgets for an application and tailor the design of each widget to meet specific service requirements. Widgets are available in different dimensions. You can select a proper size based on the information you want to display. Yet, the small size is mandatory to ensure compatibility across different devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164934.86589360200950648052160347148110:50001231000000:2800:84F59BC6D3EC231C280BB9FD8A9F83C35F3F5F141669C6225F03D0F4A42BEA40.png)

In addition, widgets support multi-instance creation. For example, users can create a widget that displays the local weather and then create multiple instances by repeatedly adding the created widget.

**Widget editing process**

You can design editing features for your widgets based on service requirements. To ensure consistent user experience on HarmonyOS and avoid chaos brought by different edit patterns across service widgets, you are advised to use the system-provided editing template, rather than devise a custom **Edit** button or icon on the service widget.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164934.96053133956656642133093670665344:50001231000000:2800:430F7D8AF16E9DB76B234E8A0F4738C1F8FECB680D5B8F4BF881D6EFEF4CF079.png)

When a user touches and holds an editable widget on the home screen, display the context menu with an **Edit** option, on which the user can tap to enter the editing screen. Make sure the UI depth of an editing operation is no more than two levels.

1. Display the context menu with an Edit option when users touch and hold an editable widget on the home screen.
2. Redirect to the level-1 editing screen when users tap Edit.
3. The level-1 editing screen provides details about the editing items and entries. In the figure, 1 indicates the real-time preview of the system-provided widget, which cannot be edited while 2 indicates the developer-customized editing items.
4. Make the configuration take effect when users tap Done and redirect them to the previous level when they use the system return gesture or tap the icon in the upper-left corner. Ensure that all operations and redirections are completed within a single semi-modal panel and avoid designing multi-level semi-modal interactions.
5. When design the editing process, consider the display and functionality across multiple devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164934.52690450873609239891408250237612:50001231000000:2800:7E619BAF7B5E9DDC1FA32424B2FE00BA47FECEBEA3A085741F2D5D448DD8C646.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164934.81180828130661096814954429820684:50001231000000:2800:7542B523313447D696E3BD2896B0BD49191E3C687CE5F6B10E2B3F847715B8B6.png)

#### Widget Refresh Mechanism

Widgets support an automatic refresh mechanism. You can define the refresh interval and frequency, delivering up-to-date content to users. Consistent and predictable updates also align better with user expectations. However, frequent content updates do not necessarily bring significant traffic gains and may result in doubts about information authenticity instead, affecting user experience. To avoid this problem, custom the refresh mechanism based on the relationship between service attributes and time. For example, for consumption-related widgets, refresh their content based on the dining time. In this way, widget content becomes more user-friendly.

|  |  |
| --- | --- |
| **Proactive refresh** An application refreshes its widget content proactively or upon an event update. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164935.17955990764682494201168568313249:50001231000000:2800:1E124009D55EDAA21F611BFACF1B0271E90B9547663D27F373A4B9DFCE7566E7.png) |
| **Passive refresh** Widget content needs to be kept up-to-date even when an application is not running in the background. You can set a fixed time or an interval to update the widget content. The minimum interval for refreshing widget content is 30 minutes. This interval can be increased based on service requirements. For example, with an entertainment widget not running in the background, you can increase the interval to 2 hours, which reduces the power consumption while still allowing users to access relatively current content. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164935.57229140075458155732021516987730:50001231000000:2800:D360B481103EAF8251973B8739BD927AE323865B2CC55AC72793BCC1246C8937.png) |

#### Animation Transition for Widget Refresh

Regardless of proactive or passive refresh, employ appropriate animations for a smooth transition during the widget refresh process, avoiding any abrupt changes to the user interface. Common animation transitions include:

|  |  |
| --- | --- |
|  |  |
| **Element change** When small elements such as buttons in a widget need to be refreshed in response to a user operation, consider using straightforward visual changes or the default animation effects of symbol icons to provide immediate feedback. For example, switch the button from the play to pause symbol upon a touch on the button | **Element scrolling** For numeric elements such as dates and data, a flip-scrolling animation of the picker can be used to show changes since the last refresh. For example, when there is a change in the real-time temperature, the displayed temperature value adjusts accordingly to a higher or lower figure through the element scrolling animation. |
|  |  |
| **Fade-in and fade-out** It is recommended that you use fade-in and fade-out transition effects for changes in large-area elements, such as widget content, background images, and backplanes, to ensure stable widget display on the home screen. For example, use fade-in and fade-out transition effects for refresh of push content on a news widget. | **Push-to-replace** When the content of a widget undergoes periodic changes or carousels, directional push-to-replace transition effects can be used to express the variation of widget content within a certain range. For example, apply push-to-replace transition effects to the periodic refresh of the images in the gallery. |

It is recommended that you select the HarmonyOS animations during widget development for a consistent, efficient, and smooth animation experience.

#### Widget Content Design

You can define the functions of each widget. Generally, the smaller the widget size, the fewer the functions and content you can display, and the fewer the components you can use. Therefore, design widgets based on core requirements and focus on key information.

#### Dimensions and Basic Parameters

Based on the 4 × 6 grid layout on the home screen of mobile phones, widgets are categorized into four sizes. 1 × 1 round widgets are supported on the lock screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164935.73233919332311054532798331579512:50001231000000:2800:9C8E8A8141F2EF5E0477A0681C65B810DBBCF686B2053C01FB457487F035597C.png)

#### Rounded Corner Design

Ensure that the content of the widget stays within a safe margin to prevent any content from being affected or cut off when rounded corners are applied.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164935.31133420615349526717675406929129:50001231000000:2800:6DDCDF665B19D7D035DFB1020B3AB03584E075CF524B628698C6656B096558C0.png)

To ensure the final effect, use the 18 vp (for 1 × 2 and 2 × 2 grid layouts) and 22 vp (for 2 × 4 and 4 × 4 grid layouts) rounded corner previews in your design tool, and use right-angled corners in the deliverables.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164935.60102159448530857496689947238378:50001231000000:2800:E3B2E611F8CD95158D7D84EE9EB093795BAD5E45714B56B48B6469EC5A634EC3.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164935.60113539803628876605654187483880:50001231000000:2800:49FFE9D634BE84572C7F2F6B9FB379098500726C14AA62BC6F56DBA811777C62.png) |
| Ensure that the background is a rectangle during delivery. The client of a widget can customize the rounded corners to maintain consistency in the corner radius of the widget across different devices. Since the rounded corners of a widget change dynamically based on the scenario, avoid the design approach that heavily relies on nested rounded rectangles within the widget to ensure the overall appearance exquisiteness. | In lock screen scenarios, widgets of the 1 × 1 or 1 × 2 grid layout are cut into circles or capsule shapes with the maximum rounded corners. Pay attention to the position of these rounded corners in your design. If the widget involves an icon, an embedded geometric backplane is not recommended. Displaying the icon directly can prevent issues with non-concentric circle cropping. |

#### Widget Layout

Widget layouts should prioritize orderliness, cleanliness, and distinctiveness. Orderliness ensures a structured arrangement of content that is well-organized, consistently aligned, and easy to read. Cleanliness is about maintaining content quality by stripping away non-essential elements, leaving ample whitespace to create a strong first impression. Distinctiveness is achieved through vertical-specific widget designs or leveraging brand-specific elements, including brand colors, brand textures, characteristic graphics, and unique layouts.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164935.29372314853716204694707586902004:50001231000000:2800:5A22C5E998814E45EBD26596DC9A69A6175918B484FB1B299626A70C01C4ECB2.png)

When the widget content layout is fixed across different scenarios, it is recommended that the content be left-aligned by default. Ensure that the content maintains a safe margin of 12 vp from the edges to avoid any impact on content display during rounded corner cropping.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164936.62409583521952067122944736533517:50001231000000:2800:6DF666437361337B818323D173B23E54109836EE8E5D3FB84BBDE6BB72552596.png)

In special layouts, it is essential to comply with fundamental principles of widget design, including alignment, whitespace, and spacing.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164936.02474887610761932498164380085037:50001231000000:2800:41CD27A3F17986BF3C3147F7D03F1534F61DDCEDE2909C657499BE71D31CFFA2.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164936.69384993806685940672007807933629:50001231000000:2800:3E65FD7E107B5F117D488FE89527CA4B418AF25C7A5000DF6D598565CE2651D7.png) |
| **Lock screen widgets of the 1 × 1 grid layout** Data bar width in widgets of the data progress type and data scale type: 6 vp Icon size in widgets of the data progress type and data scale type: 16 vp Icon size in image-text widgets: 28 vp Icon size in icon-only widgets: 32 vp | **Lock screen widgets of the 1 × 2 grid layout** Icon size in image-text widgets: 32 vp Icon size in list-type widgets: 10 vp |

#### Widget Color

**Color mode**

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164936.07639703956920532845964384917962:50001231000000:2800:516A6CA99A318571452D9CE26E86D3AD9717A30BAD51CBC8623421DA569EB9D0.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164936.42176308830334281016923134041126:50001231000000:2800:9470CA4DD277359087B648C6F67569B8F3FCE4F33FBE8289ED274514FA2FF33D.png) |
| **Full-color mode** Full-color display is used in common scenarios. | **Monochrome mode** In lock screen scenarios, the monochrome mode is used, with elements being differentiated by their transparency and blur levels, eschewing the use of any hues. |

**Default widget background color**

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164936.51362559460036825508539952043731:50001231000000:2800:38A91291A0DD0AB4E89216DA90C77E52B82986D7F2F100020ABED681300F56B9.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164936.47875977699687801145545234906358:50001231000000:2800:E7FB8DEFC7A348FB8C674574033798A923FB327C6764AE8178705D70E8C90ECF.png) |

1. Keep the background color of standard information-rich widgets as clean and tidy as possible to avoid visual fatigue.
2. Use brand color properly without affecting readability and user experience.
3. The system defaults to a white background in light mode. When users switch to dark mode, widgets must correspondingly adapt to the color scheme of the dark mode. Gray backgrounds are mainly used in widgets that contain other white color blocks, excluding the background itself, to prevent any overlap with those white elements.
4. Apply the frosted-glass effect using the blur capability provided by the system to improve the design of service widgets.

**Color picking**

For immersive widgets that contain images or rich colors, the background color can be picked from the colors within the content image. In this scenario, a single set of colors can be used for both dark and light modes, without the need to change with the system's dark/light mode settings.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164936.33357750084722443304159279130556:50001231000000:2800:930F69A00263CE0A7EA2720FDFD9A07C75C2382657392D9F205F8C5179A2C196.png)

**Monochrome widget**

To design a monochrome lock screen widget, comply with the following rules:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164936.23514447538266407065388363152893:50001231000000:2800:BF5D0FB8FE87E91A1FED6D2EE66FA7C9BCA59F2DD287B685EBAE9865C446546C.png)

1. A widget consists of the foreground and backplane. The backplane is provided by the lock screen. You only need to deliver the foreground content.
2. The color of the main graphic and primary information must be #FFFFFF with 100% opacity.

**Dark mode**

If the blur effect is not used, the default widget background color is #FFFFFF in light mode and #2E3033 in dark mode.

|  |  |
| --- | --- |
| **Scenario 1** Use PNG resources with 100% opacity for local elements to ensure that the background color is invisible in dark mode. The text corresponds to the system color palette, and layering parameters are used to match color values. Image colors do not need to be adapted in dark mode. Therefore, you do not need to use multiple sets of resources. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164937.72075957822124090833027934729050:50001231000000:2800:CD4AC064AB2C42CF0E6C0C6C2C0ED07AD6C0ABCFB891F85C04472035C43A603C.png) |
| **Scenario 2** Use vibrant colors based on system parameters. Please follow the brand's visual identity (VI) color guidelines for the dark mode if the brand hue is used. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164937.44042527320925503472120347075123:50001231000000:2800:957CB26822BB4B391C2C10A73D07E3B2B2E62B0F44A88DF0F932730E71DE132E.png) |

#### Widget Font

Given the limited display space on a widget, avoid using large font sizes. Ensure content is clearly distinguishable and easily recognizable.

Utilize Regular, Medium, Semi-bold, and Bold font weights strategically within the widget to assist users in swiftly filtering information on complex widgets.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164937.50453509956636148405621880248349:50001231000000:2800:08F9F22D242C11796A7805AEFAFA9FD1C079E1697168A54BF4AF9CDE2EF70699.png)

**Text combination**

- When placing a title in the upper-left corner of a widget, you are advised to use the 18 fp or 14 fp font size, with the title positioned at a default distance of 12 vp from the upper-left corner of the widget.
- For digits, choose from font sizes like 20 fp, 32 fp, and 40 fp based on the specific scenario requirements.
- For text list combinations, it recommended that you use the standard body font size for mobile phones to display more effective information and achieve a more refined widget appearance.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164937.76004296674823890226090426243357:50001231000000:2800:67065ACD08C50C3EE2EBEDB5F0A002F7DC77555C61618B27AF9267471071A826.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164937.23565131410187897931383943096690:50001231000000:2800:6C7215B54AB231D45E29D064155710DC6A10435A5B334B328052AC6F0728334A.png) |
| Lock screen widgets of the 1 × 1 grid layout Font size in widgets of the data progress type: 16 fp Font size in widgets of the data scale type and image-text type: 12 fp | Lock screen widgets of the 1 × 2 grid layout Font size in image-text widgets: 10 fp, 14 fp, or 20 fp Font size in list-type widgets: 10 fp |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164937.07222583648627015391513999247478:50001231000000:2800:172AEA0208C1543963B0F692945BC8E529A39B4D5935E9D0656B9D125B03FAAE.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164937.05571959868845388869753132695545:50001231000000:2800:A5701F008E0A16BB0B7D274EF85457B9CD1777E28D65465C024D46EBEE65D074.png) |
| Home screen widgets of the 1 × 2 grid layout Font size of main titles: 14 fp Font size of subtitles: 12 fp | Home screen widgets of the 1 × 2 grid layout Font size of digits: 20 fp Font size of subtitles: 12 fp |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164937.70701252065779547204909091145303:50001231000000:2800:2983BEDCBE19B491E01509979010129290253509F0EAF5D2EE74C606D19A89FF.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164937.88002487448610360496849005969053:50001231000000:2800:CB1D42E6F0E15619B1BE2C9528387DF216B094F0B305CBA0FBF0E8A6BD0DF9E9.png) |
| Home screen widgets of the 2 × 2 grid layout Font size of main titles: 14 fp or 18 fp Font size of subtitles and auxiliary text: 12 fp | Home screen widgets of the 2 × 2 grid layout Font size of digits: 32 fp or 40 fp Font size of subtitles and auxiliary text: 12 fp or 14 fp |

**Default text color**

Vibrant colors in a widget comply with HarmonyOS color standards and can be used to highlight text and icons to emphasize key information. Vibrant colors, which are characterized by high saturation, should be used sparingly. For instance, avoid applying vibrant colors directly to the background or text of a widget.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164938.07867420229830385140066862136369:50001231000000:2800:2D76C8D2DDC0BC73DE48161BADEFA9252E5D84998CB52F6232A97BEA4BC0C725.png)

**Font magnification adaptation**

Given the limited display space of a widget, increasing font sizes for elderly users can greatly affect the readability of content and potentially disrupt the overall layout. Therefore, a maximum magnification ratio is defined to ensure normal use of the overall widget content.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164938.33026448475188177038940981975720:50001231000000:2800:AB5D880C69D7C5B409BC457197A93E326EA502BF60DBC67F443D089755D652D2.png)

**Maximum and minimum adaptation ratios**

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164938.48987566045270838230464496102395:50001231000000:2800:75A9CCEDF93E3B12BB2695D38514528319608FF17703F4347D31454E48624FB8.png)

- According to the font size adaptation rules of mobile phones, the font size ranges from 0.8 times to 1.45 times or the maximum font size for elderly users. The font size is capped at a maximum of 1.3 times for widget adaptation.
- For text that needs to be adapted, set a maximum font magnification ratio, for example, 1.15 or 1.3 times, any scaling beyond the limit will not be responded.
- When the font size is scaled to 0.8 times, the fonts within widgets will also scale down proportionally.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164938.63482530891153826485986939068792:50001231000000:2800:788D360F3817AC0D6B6C00E47DB4AB7352A7047138B5328BA8403B553DFE045B.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164938.01453078698370400887267895541413:50001231000000:2800:75A5013E28F0FA14C7DE0045AE80C46170F7FA501CA9B6EAADAFF4791B3AADA7.png) |
| Fonts larger than 20 fp do not respond to large font mode or senior mode. Large-font text has a great impact on the widget layout and can meet the normal visual reading requirements. Therefore, you are not advised to adapt the large-font text on the widget. | Text fonts of lock screen widgets do not respond to large font mode or senior mode. Given the limited display space of a lock screen widget, you are not advised to perform adaptation in the widget. |

**Selective text adaptation**

In a widget, not all text requires font size adaptation due to the layout constraints. Ensure the key information responds to the font size adaptation.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164938.06437313571363609829583564580728:50001231000000:2800:A8437B994E3C56D0BBFFA3BFC7AEC16ABD75AADAF9CFAE2693D33823E66C4C8A.png)

#### Rules for Using Buttons

According to HarmonyOS design rules, use round and capsule buttons.

To ensure the accuracy of tap operations, the element size must be greater than or equal to 24 vp, and the touch target size must be greater than or equal to 40 vp.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164938.24010800344076850917025733815283:50001231000000:2800:DFBE1D4B09687D2DA6F8F838BFB12F0B7581E7B0225FEF2D2F73D8AF1946EE87.png)

Buttons are classified into round buttons and capsule buttons. You can select the desired button size based on the service scenario and widget size. The button color can be configured based on the theme color or the system highlight color.

- Recommended button size of widgets of the 1 × 2 grid layout : 32 vp × 32 vp
- Recommended button size of widgets of the 2 × 2 grid layout : 30 vp × 30 vp
- Recommended height of the capsule button: 36 vp. The width can be customized based on the widget. Ensure that the button maintains a safe margin of 12 vp from the edges of the widget.
- Font size and weight of button text:14 fp, Medium

#### Widget Snapshot

When designing an atomic service widget, you need to provide a snapshot for the widget. A snapshot serves as a preview image that is presented to users when a widget is distributed within the system. It offers an intuitive display of the service content, functions, and style provided by the widget, particularly in scenarios where the user previews a service they have not yet engaged with, such as in HUAWEI Assistant·TODAY, AppGallery, and AI Search. You can refer to the following table to provide the widget snapshot of the corresponding size.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164938.79372826833757691754332167677396:50001231000000:2800:F0632051D12A4F1A8A141235C9A015605750A8776A6E31B0E8847CAD79688FAE.png)

1. The snapshot should be consistent with the content displayed on the service widget. In other words, the snapshot should be one of the layouts with representative functions in multiple states of the service widget.
2. If some images are deemed sensitive or possess a high degree of uncertainty, you can replace them with abstract graphics. You only need to highlight the key content of the widget.
3. Snapshots must not include any content or elements that are intended for advertising purposes, including but not limited to red packets, lucky draws, and promotional offers.

**Snapshot resources provided by developers**

You must provide widget snapshot resources that include a right-angle image and versions adapted for both dark and light modes. Do not crop the rounded corners in advance when submitting the snapshot resources.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164938.12052260822261551514909636556083:50001231000000:2800:AF100F508A1FEDCE39365A645A5ED24AF2B44E3371EF3311AD49A19C0B7AC6D4.png)

- Recommended

The snapshot is consistent with the actual widget presented to users, with certain data elements designed to update dynamically, which meets the expectation.

|  |  |
| --- | --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164939.19330817751217194661896414125592:50001231000000:2800:86DA98592F609F7AF0DD75DE48EB0D10CE76E173C6EE1F89E02928EE43F7CC4A.png) | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164939.28148456092259714605832884918767:50001231000000:2800:F0FDA206AE2979956E6B1011A7A310127923BA2D513AA74EA65C8D1036EFD469.png) |
| Data type For widgets that primarily display information or user data, their snapshots should match the layout and style of the actual widget, with placeholder data used in the snapshot to represent the real content. | Content type For widgets that primarily display online content or images, their snapshots can be filled with a fixed preset image resource of the same content type. |

- Not recommended

The snapshot is completely different from the actual layout of the widget, and is not one of the forms of the widget.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164939.82788545473446621436637699903369:50001231000000:2800:F7126BBE3BCC31BC1FDC5C44E902B579CAD6A9B197D4BC46F4621B0D1535EAAE.png)

#### Preview Placeholder Image

To meet users' expectations, consider the preview style of a widget when the network connection is abnormal. In this way, users can predict the content to be displayed on the widget. Use text placeholders or unified color blocks to replace the content that is not displayed in a timely manner. The placeholders or icons must be consistent with the content to be displayed.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164939.81644728931517330676801374461783:50001231000000:2800:48D595A180F14D5009566DBF577AE561020D1884178187A3A27197B54222A75F.png)

**Text placeholder**

The text can be replaced with a horizontal bar with a fixed height. The color of the bar can match the color and transparency of the current text. The corresponding grid image can be replaced with a geometric shape of the same size.

**Icon placeholder**

Icons and label content can be replaced with geometric shapes, with colors adapted according to the icon parameters. For example, for a single-color icon, replace it with a single-color geometric shape and apply transparency as required. And for a complex or realistic icon, replace it with a geometric shape filled with the color that occupies the largest area within the icon.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164939.56409438771338894877399471205852:50001231000000:2800:27ACBDE67DB5E09B39C9925BB121C62BE0FA680B1A5F21D2C82DAD9FDAB4F9DD.png)

**Dimension**

- You can customize the value based on the site requirements.

**Color**

- Level-1 placeholder color: 10% #000000 (light color) and 40% #FFFFFF (dark color)
- Level-2 placeholder color: 5% #000000 (light color) and 20% #FFFFFF (dark color)

**Rounded corner**

- If the height of the placeholder content area is greater than 10 vp, use level-1 rounded corners. If the height is less than 10 vp, use level-2 rounded corners.
- Level-1 rounded corner: 4 vp
- Level-2 rounded corner: 2 vp

#### Properly Integrating Brand Features

Properly use the brand color or logo to make widgets more recognizable without violating the original design specifications.

To maximize the limited space within a widget for more critical information, you are advised not to display the application name on the widget. This is because the service name or the name of the application to which the widget belongs is already presented in the HarmonyOS widget scenarios.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164939.91289179303642123955461069575574:50001231000000:2800:C7ED73A0F7B2622FE2098D74904E54A02AEDB253A6D47AD054C2D7E4A403C498.png)

You can use a text-based logo or a valid service information name as the widget title. The service information name is not equivalent to the application name. Place the service information name in the upper-left corner of the widget. If only icons are used, place them in the upper-right corner of the widget.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164939.68509536175789624232942071268081:50001231000000:2800:B31FBFC176DDDF55EF009D238DEE577E4CDCECE86104D3A40248CE9A037E22EE.png)

To highlight the brand image of an application, you can choose to display the application icon in the upper-right corner of the widget or use other special-shaped icons as embellishments.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164939.84537377425075607807831121946817:50001231000000:2800:B0B88D4D0EFFD7DBB3DC287CAEC4A65E81927446D017E0B5E474E4477F148092.png)

Text-based logos, designed with a strong visual impact, are often long and have an irregular shape. It is recommended that they be placed with their left edge aligned to make them easier to read, following the natural way people read and look at things.

When using a brand logo alone for a widget, use a 20 vp × 20 vp icon with 4 vp rounded corners. If the logo is in a special shape, ensure that its size does not exceed the standard size. Pay attention to the color scheme and the contrast with the background to prevent any ambiguity in the separation between the icon and the background.

#### Multi-Device Adaptation

**Deploying different functions based on widget dimensions**

During widget development, consider the adaptability of multiple devices, especially on pan-mobile devices. Variations in widget size due to differing screen sizes directly affect the display of the widget content. Use your imagination to design widgets that can be adapted to different sizes. Do not directly adapt a widget to a larger size without any processing. In principle, a larger widget displays more information and provides a wider interaction area.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164940.85374074614664971066297277823067:50001231000000:2800:4CE5BDDE667B630EFCE61AC2F181E1E13A21B86A9EC01063685F1D78A81EAB6A.png)

**Marking size changes in percentage**

The widget size varies with the device size. Therefore, you can mark the size changes in percentage when submitting the layout of a widget.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164940.99314940708924910556287810182061:50001231000000:2800:62661F5AAB7CD2BB7C2B31AEE928F903F6AF35730EBECB8D3AD8F6DEB682254B.png)

**To obtain the design resources of service widget components**, visit [HarmonyOS NEXT Service Widget Components](https://developer.huawei.com/consumer/en/design/resource/).
