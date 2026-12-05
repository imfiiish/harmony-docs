---
title: "Using Profile Manager"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-previewer-profile-manager
fileName: ide-previewer-profile-manager
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Previewing the UI"
updated: "2026-12-03 06:51:04"
---
# Using Profile Manager

Different models of the same device type may come with different screen resolutions, and it is infeasible to debug apps/atomic services on all the real devices out there in the market. This is where Profile Manager comes into the picture. You can add a custom preview profile, which includes the resolution and language, to Profile Manager, and choose the profile in the Previewer to see how your HarmonyOS app/atomic service looks on devices. Currently, you can customize the device resolution and system language.

You can add a custom preview profile and click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/onMy1SEpSIyC2rc6YO0l3g/en-us_image_0000002821742423.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=31F3CC8474328D959D0956CD5D63B117EEE7878BF3DB0A91D7AA0A3CA0A3BE6E) in the upper-right corner of the Previewer to switch to that profile, as shown below. You can then see how your app/atomic service looks on devices under the respective profile settings.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d4/v3/kO42i1BoTuKaJDvd2ZHIRg/en-us_image_0000002792862514.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=333BDB082A21B7789156B817FB408EEA58D2D5088F462B6A997690D8A07CF98C)

Profile Manager also supports multi-device previews. For details, see [Previewing Your App/Atomic Service on Multiple Devices](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-previewer-multi-profile).

In the following example, a preview profile is defined for a specific phone model.

1. In the Previewer, open the **Profile Manager** dialog box.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/uZWsI1sLQbiJEYUnzuzroA/en-us_image_0000002792862508.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=17B36B8B5DF3F1B35D16DFCB4E35F546FC23B48D650B4BF0636C4D39098FAE7F)
2. Click the **+ New Profile** button to add a profile.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/wcme3TaiSwe3oV7tYJzXBA/en-us_image_0000002821742419.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9EC47EADB0EBFFCD87A06656E1B3BA5C7CD59AC803877A39C515330AF63A8F3)
3. In the **Create Profile** dialog box, fill in the fields. Note that **Device type** must be set to a value of the **deviceType** field in the **module.json5** file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/14/v3/v-79tZweRyypMwFfMxBjkw/en-us_image_0000002793022474.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B0855B0D63262C85ADEB710C4CE0CD5564FCACC56CFB8229E82DAEDB2742A67)
4. When you are done, click **OK**.
