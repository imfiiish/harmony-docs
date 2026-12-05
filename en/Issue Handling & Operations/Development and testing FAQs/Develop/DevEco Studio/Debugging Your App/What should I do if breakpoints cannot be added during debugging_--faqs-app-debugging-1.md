---
title: "What should I do if breakpoints cannot be added during debugging?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-1
fileName: faqs-app-debugging-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:18"
---
# What should I do if breakpoints cannot be added during debugging?

**Symptom**

A breakpoint cannot be added during debugging, and the error message "Can't set breakpoint to remote debug server" is displayed, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/23/v3/SDw7ITY9TGi2fowPPq0DmA/en-us_image_0000002250578541.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=2DE4E84B1355538111789C29E18D3ABE154A2C658468FE253C7AF826F5B17346)

**Solution**

Perform the following steps:

1. Check for the *xx***.map** file. If it is not found, compile and build the project again to generate the map file, and then try adding the breakpoint again.
  - For a stage model project, check whether the sourceMaps.map file exists. This file is generated during the build process and is stored under entry\build\default\intermediates\loader_out\default, as shown in the following figure.
    **Figure 1**Directory of the sourceMaps.map file in the stage model project 
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/92/v3/Km-PXDD3Rd-irFQwXB1TDA/en-us_image_0000002250498437.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=065DCFF4C822B0706DF8FEE594E1AC6F1DA16097B759B7DB99D95AE3B419728B)
  - For an FA model project, check whether the .map file corresponding to the file with the breakpoint issue exists. This file is generated during the build process and is stored under entry\build\default\intermediates\loader_out\default, as shown in the following figure.
    **Figure 2**Directory of the .map file in the FA model project 
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/ozZxcLZOTjuy1ctLwYkEmg/en-us_image_0000002215658548.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=1F389C4B2DC7ED5EA97DB822409E63845837904516F813674A906F29C076D272)

1. Make sure the code file where the breakpoint is placed has been loaded. After the debugging session starts, if the code file has not been loaded (it will appear in the Console when loaded), the breakpoint cannot be added. The code file might not be loaded because it was not directly or indirectly referenced by the entry module. Once the code file is loaded, you should be able to add the breakpoint.
  **Figure 3**Code file with the breakpoint issue not loaded 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c0/v3/O0L39TCFRoegRnam3b0O2w/en-us_image_0000002215498752.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=AA0BED63B014AE0EA049B8D606E3DF957F062A011EBC327BD5937B1F9CDB579A)
2. Make sure the breakpoint is not placed at an invalid position. ArkTS does not support adding a breakpoint on the line containing only the closing parenthesis ()) of a method.
  **Figure 4**Invalid breakpoint position 
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/JZrJuXffQl-ilpqlu6y8Fg/en-us_image_0000002250578549.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=3C641801129BF1A4D42DE735B68D2A7A29E5238CCC2E7FEA7F23439B1EE55FC5)
