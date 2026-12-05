---
title: "Recording Screens"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-screen-recording
fileName: ide-screen-recording
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App"
updated: "2026-12-03 06:51:13"
---
# Recording Screens

During app development, you can use the screen recording feature to capture the app's running state and demonstrate its functional effects to others through the screen recording files.

#### Constraints

- If a lock screen password is set, unlock the device screen before starting screen recording and keep the screen unlocked during recording. A locked screen may prevent the screen recording app from launching properly or cause it to exit.
- Wearables and emulators do not support screen recording.

#### Using DevEco Studio

1. Connect to a real device, and run an app on the device.
2. On DevEco Studio, open the **Log** tab page.
3. Click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/cek-tZ8WQOWxu5dAyi_pGQ/en-us_image_0000002821743803.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=41A36AF336A17452E6A4A8874684807D6A393309651ACA8F39B86D11A7049984) on the toolbar on the left to start screen recording.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/J735ziw9Sxq9K5pncspJtw/en-us_image_0000002793023860.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=7EF680108AB1FB1AAC477BAE18E1C8893C74693103F9EA24A6F45EC61414DFB5)
4. Select the save path for the screen recording file. You can use the default path or [set a custom path](#section89111791511).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/dc/v3/Jp2mtZ9ES7mwxBv1n5OkNA/en-us_image_0000002821823811.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=5126D5EB3B6E92D0C2225AFD79B81ADD74138D0C3C87CF12FB72DC90FFE4F020)
5. After the path is selected, click **Start Recording**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/M7IATjvOSoeK48PRDK5iSQ/en-us_image_0000002821823813.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=57051FE4C9DF558C5C5D30BEE89F5A6E1485BD43A7CADF5110314C1AC1DB3008)
6. When the recording is complete, click **Stop Recording**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/KJGXxfk_REmKQmLhNI578A/en-us_image_0000002821743807.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=83D7EA31A6786E301307110F1E86B205A92B8A9C3F2400CC51DF93006D589CB4)
7. A dialog box is displayed to indicate that the screen recording file is saved in the selected path, from which you can play the recording with a system media player or open the folder containing the file.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ec/v3/_4d3SCx_T7W8eIhsqkflyw/en-us_image_0000002792863900.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3BA2B5973253755263D25743862F33FE1619EAF216DBD92E5B5768123D8A35D)

#### Setting a Custom Path for Screen Recording

1. Click the **Log** tab at the bottom and choose **HiLog** > **Settings** > **Record Screen**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/89/v3/sO3rbeg-Tw6-okHiDOYzeg/en-us_image_0000002793023866.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=DB82D8BC5CC205254A85593CE3388FBE40825D432A4322F0B6901D502BB8BD58)
2. In the dialog box that is displayed, select a custom path. After the path is set and **Use the selected path and auto-generated file name as defaults and don't ask again** is selected, the system automatically uses this path and a timestamp-based file name for saving the recording.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/4ksJMRdrRZuqgGYkS-_x1w/en-us_image_0000002821823817.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=45CB6529B04D89B71F1F74BA4809CBCCF165316D89B89A6BA2B95316F91DDF9A)

#### Using Commands

You can use hdc, a command line tool primarily used for debugging, to record the screen. For details about hdc, see [hdc](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdc).

1. Start screen recording.
  ```
  hdc shell aa start -b com.huawei.hmos.screenrecorder -a com.huawei.hmos.screenrecorder.ServiceExtAbility --ps "CustomizedFileName" "test.mp4"   // Set the name of the screen recording file to test.mp4.
  ```
2. Stop screen recording.
  ```
  hdc shell aa start -b com.huawei.hmos.screenrecorder -a com.huawei.hmos.screenrecorder.ServiceExtAbility
  ```
3. Obtain the path to the screen recording file, which will be used as the value of **{RecordFile}** later.
  ```
  hdc shell mediatool query test.mp4 -u
  ```
  - If the query result contains the uri field, the screen recording file indicated on the third line of the return value cannot be directly downloaded, which means the file path cannot be directly used as the value of {RecordFile}.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/aQYwqR4cQc6nrSkUJsp6Ww/en-us_image_0000002821823819.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=36C7EFAB5DBF304AF45F9209C5995F94CA526B4F9415A8789956596A419CB51C)
    In this case, run the following command with the value of **uri** to save the file to a path on which you have the download permission, for example, **/data/local/tmp**:
    ```
    hdc shell mediatool recv "file://media/Photo/2/VID_1736853237_001/test.mp4" /data/local/tmp
    ```
    The second line in the command output is the value of **{RecordFile}**.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/i2m622rxRkGar91ighvYRg/en-us_image_0000002792863906.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=A227C5F5629BE4805ED9F24D739C77B34AB6DF5CB55391C6F86B3704C1D50B24)
  - If the query result does not contain the uri field, the second line of the return value is the desired value of {RecordFile}.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ba/v3/8v9yTSEqRti4rOrF6yWbRw/en-us_image_0000002793023864.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=441D0295A4D1F35F986C091D6C7443999BF0D9DF22281F904B7A5154574AA28E)
4. Run the following command with the value of **{RecordFile}** obtained in the previous step to download the screen recording file to the local device:
  ```
  hdc file recv {RecordFile} d:\test.mp4
  ```
