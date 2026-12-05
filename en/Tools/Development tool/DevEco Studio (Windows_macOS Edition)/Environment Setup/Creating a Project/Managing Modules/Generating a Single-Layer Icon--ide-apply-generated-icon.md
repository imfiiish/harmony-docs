---
title: "Generating a Single-Layer Icon"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-apply-generated-icon
fileName: ide-apply-generated-icon
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules"
updated: "2026-12-03 06:51:33"
---
# Generating a Single-Layer Icon

With the Image Asset feature on DevEco Studio, you can generate device- and screen density–specific icons and easily locate these icons in the directories. Two types of icons can be generated with Image Asset:

- Icon: app icon displayed on the home screen and Settings page.
- Start window icon: icon on the splash screen.

- Currently, the Image Asset feature can be used to generate single-layer and rounded icons for phone, tablet, and 2-in-1 device apps.
- If you use Image Asset in a module-level directory (entry or other modules), icons of the Icon and start window icon type are generated. These can be used to configure the icon and startWindowIcon fields in the module.json5 file. If you use Image Asset in a project-level directory (such as AppScope), only an icon of the Icon type is generated, which can be used to configure the icon field in the app.json5 file.

1. Right-click a module or file in the project directory and choose **New** > **Image Asset** from the shortcut menu to access the icon configuration page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/lgMcfmtwSNWeMfC_eDNCsw/en-us_image_0000002793022664.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=93751F02AE3966C3BEFB859B8C6777D69F16747E91B9C1C98F1B7F3A01DAB845)
2. Follow the onscreen instructions to set the fields.
  - Device: type of device on which the icon takes effect.
  - Icon Type: icon type.
  - Name: icon name. The name can contain a maximum of 128 characters, including letters, digits, and underscores (_).
  - Foreground Layer: foreground of the icon. It includes the following options:
    - Path: path to the foreground image. To ensure the icon clarity, use images with the size of 1024 px × 1024 px.
    - Trim: whether to adjust the spacing between the icon image and the borders and to remove the redundant transparent area around the image.
    - Resize: scale factor of the image.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6e/v3/Qa9kcuSMT2-H502zQZDnfw/en-us_image_0000002792862696.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=41CE6EC74E524CDA95658C48FB639CCE3A7E0D56BD6648E3C69CA6EED3C718C6)
  - Background Layer: background of the icon. It includes the following options:
    - Asset Type: type of the background. Available options are Color and Image.
    - Color: color of the background.
    - Path: path to the background image. To ensure the icon clarity, use images with the size of 1024 px × 1024 px.
    - Trim: whether to adjust the spacing between the icon image and the borders and to remove the redundant transparent area around the image.
    - Resize: scale factor of the image.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ca/v3/8mlsJZrPTAa1nCwsvNpZGw/en-us_image_0000002821822603.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=3EBFBEC175FA9024EC9B586D8EEDE43025AF8DC8F41632CB62DFD499EE36FE68)
3. Click **Next** to confirm the save path and size information. By default, the icon is saved to the **resources** directory. Once you have confirmed the settings, click **Finish** to generate the icon.
  icon.png
  is the icon displayed on the home screen, and
  icon_start window.png
  is the icon displayed on the splash screen.
  Size
  specifies the icon dimensions. The correspondence between each size designation and its target device DPI range is as follows:
  - sdpi: small-scale dots per inch (SDPI), applicable for devices with a DPI range of (0, 120].
  - mdpi: medium-scale dots per inch (MDPI), applicable for devices with a DPI range of (120, 160].
  - ldpi: large-scale dots per inch (LDPI), applicable for devices with a DPI range of (160, 240].
  - xldpi: extra-large-scale dots per inch (XLDPI), applicable for devices with a DPI range of (240, 320].
  - xxldpi: extra-extra-large-scale dots per inch (XXLDPI), applicable for devices with a DPI range of (320, 480].
  - xxxldpi: extra-extra-extra-large-scale dots per inch (XXXLDPI), applicable for devices with a DPI range of (480, 640].
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6b/v3/jweliSbwQs6j18Ls8TiHXQ/en-us_image_0000002821742609.png?HW-CC-KV=V1&HW-CC-Date=20261205T130357Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE33AACD80FB515DC264D96033D068455D3D7646A4750659CA031AC581DAA1C8)
4. To use the new icon as the app icon displayed on the home screen or **Settings** screen, set the **icon** field in the **module.json5** file to the new icon name. To use the new icon as the icon for the startup screen, set the **startWindowIcon** field in the same file to the new icon name.
  - Once the preceding fields are updated, the system will preferentially search for resources from the matching qualifier directories, namely, the multi-density icon files generated in step 3, based on the current device state. For details, see Matching Resources.
  - If the icon field is not configured in the module.json5 file, the system uses the icon configured in the icon field in the app.json5 file.
