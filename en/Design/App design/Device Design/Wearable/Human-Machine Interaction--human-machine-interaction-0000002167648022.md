---
title: "Human-Machine Interaction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/human-machine-interaction-0000002167648022
fileName: human-machine-interaction-0000002167648022
lang: en
section: "Design > App design > Device Design > Wearable"
updated: "2026-02-13 07:50:01"
---
# Human-Machine Interaction

#### **Crown**

As a unique interaction method for wearables, the crown supports various operations such as rotate, press, double-press, and press-and-hold. To ensure a consistent and responsive user experience, you are advised to standardize these operations.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155000.27989116347446402639264445095983:50001231000000:2800:39955110E55DD152725D7678E7C6CDFBB3B28CE2E2F1F5FB2DB58E643E3EC5F1.png)

#### Principles

- Universal applicability: The types and modes of crown interactions should be widely applicable, easy to use, and support function customization.
- Timely response: The watch responds to crown operations through the watch face and voice notifications. Timeliness is crucial both in the feedback speed and the immediacy of information updates.

#### Types

The number of crowns varies depending on the watch. Take a watch with a digital crown and the Action button as an example, below describes the interactions based on the press and press-and-hold operations.

- Digital crown gestures

**Press**

On the home screen, pressing the digital crown will activate the application list through **Launcher**. On a screen other than the watch face, pressing the digital crown will return to the watch face except in some special scenarios.

Exceptions:

1. If users press the digital crown during a workout session, the pause/resume screen will be displayed.
2. If users press the digital crown on the incoming call screen, the call is silenced. Pressing the digital crown again will return to the screen displayed before the incoming call.
3. If users press the digital crown when an alarm goes off, the alarm will snooze and the home screen will then be displayed.
4. If there is a live view notification on the watch face, pressing the digital crown will hide the notification.

**Press and hold**

Pressing and holding the digital crown for 3s will go to the power-off/restart screen.

**Double-press**

Double-pressing the digital crown can display the multi-task selection screen. Pressing the crown again will return to the watch face.

**Rotate**

Rotating the digital crown serves as a universal input method, enabling users to perform interactive operations such as scrolling, scaling, and data adjustment on the screen.

Applications can define additional interactions using the digital crown, as long as they do not conflict with the preceding standard interactions.

- Action button gestures

The mechanical Action button supports only press and press-and-hold gestures.

**Press**

1. On the home screen, pressing the Action button will launch the workout application by default. Users can customize this setting in Settings to launch a different application or disable the launch function altogether.
2. On an application screen, pressing the Action button will trigger specific functions. Third-party applications can customize its behavior, such as starting or pausing a stopwatch.

**Press and hold**

On any screen, pressing and holding the Action button for 1s will activate the voice assistant. Users can disable this function in the voice assistant settings.

#### **Smart Gestures**

Smart gestures are a unique interaction mode for wearables in addition to screen interaction, crown interaction, and button interaction. In scenarios requiring one-handed operations, users can leverage finger taps and knuckle swipes to navigate components and toggle between selections.

#### Scenario Selection Principles

**Focus on convenience rather than providing comprehensive accessibility for all operations.**

1. Scenarios that involve time-sensitive features, such as phone calls and alarms
2. Scenarios that involve frequently used features, such as skipping to the next track in a media player
3. One-handed scenarios, such as remote photo taking

#### Types

- Primary focus confirmation gesture: a double-tap gesture with the thumb and index fingertips.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155001.73927791910367827237114797244744:50001231000000:2800:76DDD32666789AD91272B1EFAD762EDE2C8F0561AD6A8BBEE8EC7021D2887EB1.png)

- Secondary focus switching gesture: a double-slide gesture where the thumb moves along the side of the index finger from the second joint toward the fingertip.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260213155001.46816295660900144257350655540514:50001231000000:2800:58C91917DFA74442D1E84DDD0D16A02EC317B3D16B0BCD39F53D3C426FDFA1B0.png)

#### How to Use

Smart gestures are optimally implemented in applications requiring immediate actions, such as snoozing or dismissing an alarm, answering or declining a call, or activating the camera shutter remotely.

1. Design an obvious circle component that can be tapped on the screen.
2. Avoid using non-circular components, such as arc buttons in wearables.
3. Limit the number of buttons on each screen to three or fewer.
