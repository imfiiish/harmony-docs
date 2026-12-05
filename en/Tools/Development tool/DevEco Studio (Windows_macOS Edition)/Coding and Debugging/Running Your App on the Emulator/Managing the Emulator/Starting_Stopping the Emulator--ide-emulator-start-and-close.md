---
title: "Starting/Stopping the Emulator"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-start-and-close
fileName: ide-emulator-start-and-close
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Running Your App on the Emulator > Managing the Emulator"
updated: "2026-12-03 06:51:19"
---
# Starting/Stopping the Emulator

On the **Your Devices** page, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6f/v3/IGN3QY6PRXmOG8DNu8lPWw/en-us_image_0000002793022068.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=68F6F29E7497DC4E99733F67D7F760352DA8B8878EECF550A4AB7916A35E8B84) to start the emulator. When the emulator is started, it carries the user data from the last run by default, including the files uploaded by the user and the installed apps. A freshly created emulator contains no user data. If you want to clear the user data generated during the last run, choose **Actions** > ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/99bX_fJTRLyBs-qVdAVeZw/en-us_image_0000002821741961.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=68629A366EE546679DC912A73EBA997C2C6F5DF2A3C132DB0E5CEE53FB7E37FD) > **Wipe User Data**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/e3ZsGyTqTSOpkGWFRqiqDg/en-us_image_0000002821742049.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB4E975A15C9B944C97702EAB508285C54662A5D4A572906418E19BE4CA4A025)

Since DevEco Studio 6.1.0 Beta1, selecting hot start when creating an emulator causes the emulator to load the snapshot saved from the last shutdown upon startup, restoring the state from the previous session. After a hot start, the multi-screen mode reverts to single-screen.

Since version 26.0.0, if an exception occurs after a hot start, you can choose **Actions** > ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/NmqC4_9zSpGNFhd_9CcPSQ/en-us_image_0000002792862060.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=6D778234A598D22772918D344EBE45B4A029C076DCE26EDB984905500BD377DB) > **Cold Boot** to start the emulator in cold start mode. The previous user data will be retained, and the snapshot will still be saved when you close the emulator.

For example, if you close the emulator after deploying and running an app, the interface from the last session is displayed upon the next startup.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/1q4bNMLgSZCtT2CdYFSjng/en-us_image_0000002821742023.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA59990333BEB2997473C37AD4BB270074E4C08C3179DC31AE5535F4D65765DF)

At emulator runtime, you can choose **Actions** > ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7a/v3/lxeghZgpRWmC9oowHhMwIw/en-us_image_0000002793022030.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=118960CA436102D5A5A82F02212AC05AAEDFD8B21B326133876AADDD48D4F852) > **Show on Disk** to display the user data generated locally by the emulator. Choose **Actions** > ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cd/v3/r6IOaP2mSj20QDlfygTi-A/en-us_image_0000002821822015.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB5D0A8C458445F24EA20B09A10ABCD1AC376F37D0AA18A6AF3AFAFE26E448F7) > **Generate logs** to generate all log information from the emulator's startup to the current moment. To close a running emulator, click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/FoA4001CR1aP5WNq5UkNig/en-us_image_0000002821742001.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=4ED9E7A7C7905F6A07D5720706DBF38D15F6DF6157990639D6E6D4EE11550D0B) on the **Device Manager** page or click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/70/v3/xoby1LthQXKL0AKLy2aRXg/en-us_image_0000002793022048.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=12E85BE25FAED9CF7FE79B83A1DAF5C1F2B43A98ACD7E3AB18C7DAD582710EC1) on the emulator toolbar.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/VVztRv5nTju_35AAaV9rdA/en-us_image_0000002793022008.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=50B9CECAE39A6DE730511B797A48BD8A09517E778F519C8547969DAAD39DE5E7)

After the emulator stops, you can choose **Actions** > ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4c/v3/a63I1T7IR82ayN7Xp3mKgg/en-us_image_0000002792862146.png?HW-CC-KV=V1&HW-CC-Date=20261205T130403Z&HW-CC-Expire=31536000000&HW-CC-Sign=440749A1CBE326E9EF2E1F9FFD3DEF19B295C62FC33911A3A2BA76500185AEFC) > **Delete** to delete the emulator and clear the user data and configuration of the emulator.
