---
title: "How do I use Git in DevEco Studio to manage multiple remote repositories?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-project-management-19
fileName: faqs-project-management-19
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Project Management"
updated: "2026-05-15 01:46:28"
---
# How do I use Git in DevEco Studio to manage multiple remote repositories?

Add a remote repository:

1. Right-click Remote to display the shortcut menu.
2. Click Manage Remotes to open the Git Remotes window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/74/v3/5di2UFZURqma5pLl5gGTdg/en-us_image_0000002194318352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BEAA49B74EB1356CB81B53A883CEDA225014460BEBF6A0020EF5B24B46F052B)
3. Click the add button.
4. Enter the remote repository name and URL.
5. Click OK in the Define Remote dialog box. When prompted, enter the domain account and password.
6. Click OK in the Git Remotes window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/XALiGHu7QoKoje-ONxSSeQ/en-us_image_0000002229604125.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=9DB054F937C868DED7D2EDFE12AA30A7EB5169B91380593CC8A0470922F15647)
7. Click the pull icon as indicated below to obtain all remote records. The newly added remote repository is displayed in the submenu under Remote.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/jLgJbzW3QsaRk7v8PSELBQ/en-us_image_0000002229758613.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=B7756152603CBEC2B6E7254AA3FD8507E26D01326642CC94360048F6E3EDFD57)

Push your commit:

The process of pushing to a remote repository is similar to the standard process of pushing commits. To switch the remote repository, click the branch name (marked 1 in the figure below). To submit a pull request (PR), select the option marked 3.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/kWBYeF3VQnSlwGxA7S2vxQ/en-us_image_0000002194158744.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=53F686D50ACB5805C99CE9E19E39C0A41970ED93584B7B965A4079029A3EE486)

Switch the default associated remote repository:

Run the following command to switch the repository:

```
git branch hmos_dev_20230907 --set-upstream-to=codehub_origin/hmos_dev_20230907
```
