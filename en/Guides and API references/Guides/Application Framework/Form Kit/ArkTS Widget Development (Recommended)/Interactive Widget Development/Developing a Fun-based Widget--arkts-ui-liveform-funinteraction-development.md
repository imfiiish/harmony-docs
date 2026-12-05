---
title: "Developing a Fun-based Widget"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-liveform-funinteraction-development
fileName: arkts-ui-liveform-funinteraction-development
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > Interactive Widget Development"
updated: "2026-12-02 11:50:34"
---
# Developing a Fun-based Widget

Starting from API version 20, fun-based widgets are supported. Currently, fun-based widgets support only mini-games developed with quick games. This kind of widget is in the inactive state by default. When a user taps the widget, it switches to the active state and the game begins. During the game, users can tap the pause icon to pause the game. In the paused state, users can resume the game by tapping the resume icon or end the game by tapping the stop icon.

#### Basic Concepts

Fun-based widgets can be in one of the following states: active (game running), paused (game paused), and inactive (game ended).

#### Active State

In this state, the widget UI is carried by the mini-game page developed by the widget provider using quick games. The system supports an "overflow" effect, allowing game content to render beyond the widget rendering area.

**Figure 1** Fun-based widget in the active state

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/93/v3/fROY-I8MQ2m6gEudVpVscA/en-us_image_0000002828549589.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=C04DE9CA21651D9356D9DF3E4A369C4ADD09883C37016291D5E6DDCA49EAEC91)

#### Paused State

In this state, the widget UI is carried by the content in the card provider's widgetCard.ets. The system also displays the buttons for continuing and stopping the game on the widget by default.

**Figure 2** Fun-based widget in the paused state

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/g9EznSt2Q_-tqUEzfkJt9Q/en-us_image_0000002828669517.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=C910BEF7FD0AFBF932BDE448C2A13D266566728ADCFEEF43A96383FB1ED2FDAD)

#### Inactive State

In this state, the widget behaves like a common widget, complying with the existing widget development specifications. The widget UI is carried by the content in **widgetCard.ets**.

**Figure 3** Fun-based widget in the inactive state

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/UgJK-EnFQlCqXUrOn4aafg/en-us_image_0000002800269634.jpg?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=9AA64C1BE252122010C3DE53576535897E3F5E1A48E72772BBC1BBC7F0A2694A)

#### Constraints

1. When a user interacts with the widget, such as tapping, long pressing, or dragging, the interactive response hot zone of the widget is always the same size as the widget's own rendering area. Even if the animation rendering area is larger than the widget's own rendering area, the excess portion only presents UI and does not respond to interaction events.
2. In the active state, interactive events within the widget's rendering area are responded to by the mini-game page developed by the widget provider. In other states, interactive events are responded to by the common widget developed by the widget provider.
3. At a time, only one widget can be in the active or paused state for fun-based interactions. When a user taps a widget to activate it, all other fun-based widgets are automatically switched to the inactive state.
4. For details about other design specifications and restrictions, refer to how to develop a creative widget.

#### How to Develop

For details about how to develop game content, refer to how to develop a game widget.

For details about on-device widget configuration and development, see [the configuration of fun-based widgets](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-configuration#funinteractionparams-field).
