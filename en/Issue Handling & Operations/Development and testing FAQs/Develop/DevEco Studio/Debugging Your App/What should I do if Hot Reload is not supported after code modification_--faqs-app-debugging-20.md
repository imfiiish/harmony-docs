---
title: "What should I do if Hot Reload is not supported after code modification?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-20
fileName: faqs-app-debugging-20
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:31"
---
# What should I do if Hot Reload is not supported after code modification?

**Symptom**

During the hot reload process, if the current code changes are not supported by hot reload, the console will display an error message, requesting reinstallation and restart.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/FyznobMwSva20fyTaLZqCw/en-us_image_0000002194318220.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=88A045037C2413695F66A379DCFAAC06B19F552F6B6A5359955F6CF38C4E5130)

**Solution**

This issue occurs when the code changes exceed the supported range. For details about the range of supported code changes, see [Constraints](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hot-reload#section995453874915).

**Common unsupported code scenarios**

- Addition or modification of member variables and functions in struct Index decorated by @Entry
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/ym4FhY3uSb6lcXo2oZiLYg/en-us_image_0000002229604013.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=F769C973C6236274072643F2C0A4F82E260E40FB8252CD4AEDF9B3841A431E18)
- Addition of class member functions in the @Entry file
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/67/v3/ZAbXdkv-TR619X44kzkpqQ/en-us_image_0000002194158608.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=D2FDA0FC9C66B514303A9E7736173D43F1D3D07327337E6A8297020C97A26597)
- Modification of the enums in the @Entry file
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/jkO-XMafQRCRHbbt-pcDnw/en-us_image_0000002194158604.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=B3ED1D41A303911085B199A0993599688629E71087C4944E65FA727ABB483B0E)
- Addition and modification of a module that is not imported
  If a code file is not imported at the start of the hot reload, adding imports for this file during hot reload is not supported. For example, if **TestC.ets** is not imported in **Index.ets** at the start of the hot reload, adding **import *xxx* from './TestC.ets';** will not be supported during hot reload.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/xQsYVCUJQ3qDD5qFVV4xgg/en-us_image_0000002229604005.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=4452CBC4B4C25B1A09572C8593DC0BF9233A2CAEC50D3DBCF3419AAFCE76E12B)
  If an import statement is dimmed before hot reload, the file will not be compiled and will be treated as an unloaded module.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/48/v3/Q9fMoSRrQfuaZ82koppmxw/en-us_image_0000002194318228.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=6181FA91C599CCB22249A419D619DCFBFE9A8919956B7F9D8103C4C3E624A338)
- Modification of top-level closure variables (though addition and deletion are supported)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/ErS5frNcTV6LLCQv04U5Rg/en-us_image_0000002229758481.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB1E3FDA0A9896BC1587042FA5A3942F35DD02641EBBF6550AA154ED23534063)
- Placement of class inheritance classes and inherited classes in the @Entry file. You are advised to write class in a non-@Entry file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1c/v3/USMKDWxsTlKFS8ewfLeZJw/en-us_image_0000002229604009.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=BFE49E500D83A63E62DC0638A78D3994F33879CDE38D0E0437131F2C738C3C2E)
- Modification of most decorators in the @Entry file
  Currently, hot reload does not support the modification of most decorators. The @Styles decorator can be added and modified in the @Entry file. The @Builder decorator can be modified but cannot be added. The @State decorator cannot be added or modified.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/qk6dhxymRiuVqPES_z6loQ/en-us_image_0000002229758473.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=F076A0A8C9F971D902F48154C0D0637D01DEA2A2EA993FA3DD91197060B8E00F)
- Addition and modification of custom components in other structs inside the @Entry file
  It is recommended that you import these components instead.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/iuYqxHHOS-S-4VI-tycymQ/en-us_image_0000002194318224.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=D33EF0338863129FCF07C167250B94E1921098C22A460E82193226DB369586DE)
- Addition and modification of classes or functions with the same name as @State decorated variables in the @Entry file
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/YKJFKU9gRGWHh9ros_YLCQ/en-us_image_0000002194318216.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=925E23B3B393549A9C7262147CD29013A3D1746BB46834BE4ADD7382D895D55D)
- Modification of non-ETS or non-TS code files
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/D4n03eIzTjWfv4z4fKpytQ/en-us_image_0000002229758489.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2E56BFA68D685A07D624433D2A5E41BA5D46EB7D55019573849FCE734B2B64C)
- Modification of Worker thread files
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/vtNYtG-RR06wxvmr5aFwgg/en-us_image_0000002194158612.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=28E8A3436B9CFE5B53A7D14686D293D6524273A1EE4B9C877D929EFFE988B95B)
