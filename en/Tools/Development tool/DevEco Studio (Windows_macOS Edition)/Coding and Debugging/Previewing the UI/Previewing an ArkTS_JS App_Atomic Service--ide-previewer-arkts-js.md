---
title: "Previewing an ArkTS/JS App/Atomic Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-previewer-arkts-js
fileName: ide-previewer-arkts-js
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Previewing the UI"
updated: "2026-12-03 06:50:56"
---
# Previewing an ArkTS/JS App/Atomic Service

The Previewer supports both live preview and dynamic preview for apps/atomic services developed in ArkTS or JS.

- The Previewer supports ArkTS projects for phones, tablets, 2-in-1 devices, telematics devices, wearables, and TVs, as well as JS projects for lite wearables and wearables.
- Before using the Previewer, make sure the OpenGL version on your computer is 3.2 or later.
- The ability lifecycle does not run during previews.
- Since DevEco Studio 6.0.0 Beta3 onwards, previews are available when HAPs/HSPs reference HSPs, but not when HARs reference HSPs. Preview them directly within the HSPs or set the mock implementation for the HSPs.
- During previews, files in the resources directory cannot be accessed with a relative or absolute path.
- Components cannot be dragged on the preview canvas.
- Previews are not available for APIs of certain modules, such as Ability, App, and MultiMedia.
- Previews are not available for the following components: RichText, Web, Video, and XComponent.
- Calling the C++ library is not supported.
- The Previewer does not show any menu bar for a HAR, regardless of whether it is used in an app or an atomic service. However, on a real device, a menu bar is shown for the HAR in an atomic service. Keep in mind this difference when you are developing a HAR.

- Live preview: During UI code development, if you add or delete UI components, the Previewer will refresh the layout and display the effect immediately after you have saved the changes by pressing Ctrl+S. If you modify the attributes of a component, the Previewer refreshes the layout and displays the effect in subseconds. (This feature is available for ArkTS components.) Data binding is supported in certain cases, for example, where the variable is decorated by @State. The live preview feature is enabled by default. If you do not need it, disable it by clicking the ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/5j-GMWOXQOqbVAATvZHEBA/en-us_image_0000002821742751.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=280E4A3BD683868B42D16FC8254EEC05ACAD827BB87A20721BFAC49D9979277A) button in the upper right corner of the Previewer.
  Live previews are not available for changes made to a configuration file (for example, **main_pages.json** or **form_config.json**) under **resources/base/profile**. To see the results of these changes, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/7zEErRw6SyqBNwEA_MNX6w/en-us_image_0000002821822751.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=12E85D5BFB5EA06A82B497FD4C8C8DF4024E6AF127A44F5F39D36C2AB5841AA6).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f1/v3/8Vtr2TJSScaYgSk2_oELog/en-us_image_0000002821742747.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=343DBAC1076AB6D73FAF919AFC611308BDBFF47B071D953E9F68D8CA34A97855)
- Dynamic preview: In the Previewer, you can interact with your app/atomic service UI just as you would on a real device, including touching, navigating through pages, and swiping.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/xpNlBIeLQJe8FMX_Y0RPKg/en-us_image_0000002792862850.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=CFC786C29BED6F4D219B3CE13A5F506EF71E214443E318B5CF256BCDE8CDB8BB)

In this example, an ArkTS app/atomic service is being previewed.

1. Create or open an ArkTS app/atomic service project. In this example, a local ArkTS demo project is being opened.
2. In the project directory, open any .ets file (.hml/.css/.js file for a JS project).
3. You can open the Previewer in either of the following ways:
  - On the menu bar, choose View > Tool Windows > Previewer.
  - On the toolbar in the upper right corner of the editing window, click Previewer.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/XGJuXTcwTG-CDNWmDYmmtA/en-us_image_0000002793022808.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=5819B40F8EA9E40E31CC6FFA3145CD93F6C3601C074322FE66F9F0C8155EE117)
4. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/84/v3/NSCz_tBRTF-aUNOwOq20uQ/en-us_image_0000002821822757.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E9EF787A02FA6BBBC5D68C4ACA1BF48070EF520945DD35399D00FBAB95E6D1E) to stop the preview.
