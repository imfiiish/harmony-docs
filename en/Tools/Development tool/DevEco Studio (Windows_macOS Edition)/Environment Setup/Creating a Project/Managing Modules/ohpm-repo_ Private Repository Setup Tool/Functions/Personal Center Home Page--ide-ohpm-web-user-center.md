---
title: "Personal Center Home Page"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-web-user-center
fileName: ide-ohpm-web-user-center
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Functions"
updated: "2026-12-03 06:51:52"
---
# Personal Center Home Page

The personal center home page is the core management page of ohpm-repo. The entire system is managed and operated in a centralized manner, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9c/v3/QHhzE0cFRVSKoqn_0MknQg/en-us_image_0000002821743639.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3046445D72EB41FEF10F3930059CE0FEC4641AFAB6340682A16DAE4AA915C12)

Area 1: personal information area, which displays the information about the login user. You can edit the information, copy the publish ID, and change the password.

- Editing the information: Since ohpm-repo 6.0.1, you can edit your personal email address and phone number.
- Copying the publish ID: Click Copy to copy the publish ID (publish_id) of the user to the clipboard. The publish ID must be configured if the certificate authentication mode is used when you use the ohpm CLI tool to publish a package. For details about the publishing process, see Publishing with the CLI Tool.
- Changing the password: Click this button to change the user password.

For account security, do not use a simple or repeated password, and change the password periodically.

Area 2: background management area, which displays the operation panel of the corresponding menu in area 4.

Area 3: login and registration area. After login, hovering over the user name in this area brings up the function menu. Selecting **Login out** enables account switching for re-login. Other functions are the same as those in area 4.

Area 4: function menu area, which displays

User manage

,

Repository manage

,

Package permissions

,

Security manage

,

Organize manage

,

Operation Log

, and

System setting

functions in the personal center. After you click a function, the operation panel is displayed in area 2. The administrator has full menu permissions, while regular users have authentication, package, and organization management permissions.

- Administrator menu:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/HfjjGvHxSW6o9FyyRxST7A/en-us_image_0000002792863742.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9CEAC375B7FCD0C26D7838B1351ABCC9DE57FE44CC94F6EB39A9544743D6CFC)
- Regular user menu:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/25/v3/_GuSaZRORIacikmGlCD7Mw/en-us_image_0000002793023698.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=C573AAEDD89CCE775371C51ACB3B3BFF3DAF99AF92D56918ED618A8B29CA7166)
