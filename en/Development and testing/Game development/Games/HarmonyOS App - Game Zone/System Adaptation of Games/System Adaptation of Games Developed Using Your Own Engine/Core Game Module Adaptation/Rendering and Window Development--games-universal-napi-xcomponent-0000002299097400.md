---
title: "Rendering and Window Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-games/games-universal-napi-xcomponent-0000002299097400
fileName: games-universal-napi-xcomponent-0000002299097400
lang: en
section: "Development and testing > Game development > Games > HarmonyOS App - Game Zone > System Adaptation of Games > System Adaptation of Games Developed Using Your Own Engine > Core Game Module Adaptation"
updated: "2026-11-17 12:20:06"
---
# Rendering and Window Development

**XComponent** is a rendering component that can be used for EGL/OpenGL ES and media data writing. It uses the held [NativeWindow](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/native-window-guidelines) to render graphics and is typically employed to meet complex custom rendering needs, such as displaying camera preview streams and rendering game graphics. You can specify the **type** field to implement different rendering modes, including [XComponentType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-appendix-enums#xcomponenttype10)**.SURFACE** and **XComponentType.TEXTURE**. For the SURFACE type, you display the custom drawing content on the screen separately. For the TEXTURE type, you combine the custom drawing content with the content of **XComponent** and display it on the screen.

For more information about **XComponent**, please refer to [Custom Rendering (XComponent)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/napi-xcomponent-guidelines).
