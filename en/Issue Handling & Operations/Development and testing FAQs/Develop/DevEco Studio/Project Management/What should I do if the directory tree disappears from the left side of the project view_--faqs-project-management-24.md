---
title: "What should I do if the directory tree disappears from the left side of the project view?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-project-management-24
fileName: faqs-project-management-24
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Project Management"
updated: "2026-05-15 01:46:32"
---
# What should I do if the directory tree disappears from the left side of the project view?

**Symptom**

The **.idea/modules** folder, which should be present in the project directory as shown below, has been deleted or is missing.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/uOPelyPMSlu6Iuqqm4nyIA/en-us_image_0000002229758589.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=D7FDE05BB8357294B78BD40AE5ED509738A91B9F9D322267C8AA98E6F3895277)

After the project is reopened, the directory tree is not displayed on the left side of the project view, as shown below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/78/v3/p878-wQjT-a3voQfuKsRsQ/en-us_image_0000002194318328.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=74C9FB81134E8A2681A84FB994C04189368281EFA0EA77D05A8862F83FCEC7BE)

**Possible Causes**

The .iml file in the **modules** folder defines the module structure information of the project, and the **modules.xml** file specifies the location of the module structure file. When the **modules** folder is not present, the corresponding .iml file cannot be found.

**Solution**

To restore the project directory tree, close the project, delete the **modules.xml** file using the file manager, and then open the project again in DevEco Studio.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/l1gnlH0BR9aiuEYv_4oalw/en-us_image_0000002194158720.png?HW-CC-KV=V1&HW-CC-Date=20261205T130720Z&HW-CC-Expire=31536000000&HW-CC-Sign=6341394E6C86622EECFB6660735C59D36578277DF92CA25D6D1B7D36B058EE1F)
