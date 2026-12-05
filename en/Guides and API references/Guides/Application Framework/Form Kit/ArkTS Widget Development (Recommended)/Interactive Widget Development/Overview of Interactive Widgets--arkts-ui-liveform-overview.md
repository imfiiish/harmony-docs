---
title: "Overview of Interactive Widgets"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-liveform-overview
fileName: arkts-ui-liveform-overview
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > Interactive Widget Development"
updated: "2026-12-02 11:50:15"
---
# Overview of Interactive Widgets

Supported since API version 20, interactive widgets provide animation capabilities such as overflow animations, rich information notifications, and shallow interactions, greatly enhancing user experience.

#### Scenarios

There are two types of interactive widgets: fun-based widget and scene-based widget.

#### Fun-based Widget

Users can tap a fun-based widget to play mini games. Currently, this feature can be developed only based on quick games. For details, see [Developing a Fun-based Widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-liveform-funinteraction-development).

**Figure 1** Example of a fun-based widget

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/mMv8YGOuQOmvve6e73LKHg/en-us_image_0000002800109696.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130429Z&HW-CC-Expire=31536000000&HW-CC-Sign=D309E866BAFE1AD40BE64D8A59FCDE921C32CD2D5FCBC06156A37C0B029BF422)

#### Scene-based Widget

Scene-based widgets support scene animations. For example, a weather widget activates and triggers its weather animation effect when the weather changes to a thunderstorm. Once the animation ends, the widget reverts to its original display. For details, see [Developing a Scene-based Widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-liveform-sceneanimation-development).

#### Constraints

- As an enhancement of the widget functionality, the widget's own service logic cannot be heavily dependent on the interactive widget animation capabilities.
