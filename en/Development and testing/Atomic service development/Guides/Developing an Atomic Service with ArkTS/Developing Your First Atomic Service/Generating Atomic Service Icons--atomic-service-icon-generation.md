---
title: "Generating Atomic Service Icons"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-icon-generation
fileName: atomic-service-icon-generation
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Developing Your First Atomic Service"
updated: "2026-11-19 02:50:09"
---
# Generating Atomic Service Icons

DevEco Studio provides Image Asset to help you generate a unified icon style for your atomic service. The procedure is as follows:

DevEco Studio 5.0.3.800 or later provides the capability to generate icons for atomic services.

1. Right-click a module or file in the project directory and choose **New** > **Image Asset** from the shortcut menu to access the icon configuration page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/LWD_8_BaTjWkGyuNJJrdnQ/en-us_image_0000002152570048.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC0E3AC860F4E6B13947542AF135CD857B1779A7C6F97423F0692418A391EC34)
2. Select a local image path from the **Path** drop-down list box. The image requirements are as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/phYDlGO7TdeJK7LA5j0dCA/en-us_image_0000002188008905.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=C0701FE7AB5A9FADA2C406B39566803E35351E5D2A39A7842FB0B5F46592DFF9)
  - Format: static images in .png, .jpeg, or .jpg formats
  - Size: 1024 px x 1024 px (square)
  - Background: opaque
  - Quality: The icon's content is distinct and readable, with no blurring, aliasing, or distortion present. For details, see Service Widget Icon Design Specifications.
3. Configure the icon color, name, and save path in the preview panel.
  - Color: recommended icon color. After you select a color, the corresponding effect is displayed in the icon preview panel on the right.
  - Name: name of the generated icon.
  - Res Directory: directory of the generated 512 px x 512 px icon in the project.
  - Save to: directory of the generated 216 px x 216 px icon in the local PC. This icon is used when you release the atomic service in AppGallery Connect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/wCJIVOoASlq3bYemdvoGtQ/en-us_image_0000002188087185.png?HW-CC-KV=V1&HW-CC-Date=20261205T130651Z&HW-CC-Expire=31536000000&HW-CC-Sign=4ECBF157D80A4D97307AF487965D147FB9AC444C6B8B718DBCEA1B22638F561A)
4. Click **Finish** to save the configuration. The icon is generated in the **src > main > resources > base > media** directory of the corresponding module. You can configure the icon in the **icon** field in the **module.json5** file of the module.
