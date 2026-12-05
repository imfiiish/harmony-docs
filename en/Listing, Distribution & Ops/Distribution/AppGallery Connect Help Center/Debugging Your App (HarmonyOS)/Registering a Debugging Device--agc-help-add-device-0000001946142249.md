---
title: "Registering a Debugging Device"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-add-device-0000001946142249
fileName: agc-help-add-device-0000001946142249
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Debugging Your App (HarmonyOS)"
updated: "2026-01-22 09:02:09"
---
# Registering a Debugging Device

Before using a real device to debug your HarmonyOS app or atomic service, you need to register the device with the AppGallery Connect device list using the UDID. The debugging device specified in the profile will be selected from the device list.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122170208.58306657233827082398265285927200:50001231000000:2800:637B6787C81D82753950DB3E740D1DA4554F1D1CD060BD05784F45716A7C4C7B.png)

An account can register a maximum of 100 devices each year.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Devices.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122170208.73765282895892343814436130334816:50001231000000:2800:7AC24103D09D9067120AFFF7BFCE17893BF1323173560856D6A23C706E75EB21.png)
  - To add a single device, click Add device in the upper right corner. Set required parameters in the displayed dialog box and click Submit.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122170208.38040630701546649359393737083963:50001231000000:2800:06DDB4DF13BFB475731BDCA314B5521367BBB53FB413C0CD3B26A38CD7CB781B.png)
    | Parameter | Description |
    | --- | --- |
    | Name | Custom device name, which can contain a maximum of 100 characters. To facilitate the management of different test devices in the device list, you are advised to use an easily identifiable name, such as **User *XX** or **Model *XX**. |
    | Type | Type of the debugging device to be registered. |
    | UDID | Unique ID of a device, which is a string of 64 characters containing only letters and digits. You can obtain the UDID on the debugging device running HarmonyOS. For details about how to obtain the UDID for each device type, please refer to the [description](#section67331926102911). |
  - To add devices in batches, click Import devices in the upper right corner. The dialog box for importing devices is displayed.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122170208.56411520609819821697549476796030:50001231000000:2800:F5318C7D0045B942314743C1557744E096D7AF2AF4B139BF20551B9D679D5575.png)
    1. Click Import template to download the template.
    2. Fill out the template with information about the devices to be imported.
      | Parameter | Description |
      | --- | --- |
      | Device Name | Custom device name, which can contain a maximum of 100 characters. To facilitate the management of different test devices in the device list, you are advised to use an easily identifiable name, such as **User *XX** or **Model *XX**. |
      | Device Type | Type of the debugging device to be registered. |
      | UDID | CAUTION: Ensure that the **UDID** column is in text format. Unique ID of a device, which is a string of 64 characters containing only letters and digits. You can obtain the UDID on the debugging device running HarmonyOS. For details about how to obtain the UDID for each device type, please refer to the [description](#section67331926102911). |
    3. Click Upload a file or drag the filled template file to upload it. Click Submit.
3. Check the imported devices on the Devices page.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122170208.06929085339613381141547890904996:50001231000000:2800:1E4C114A3517ACDE037C94AFADB6381C16622C7900EA2D9010A5C1E0D4EC497D.png)
4. To delete one or more devices, select them and click Delete. In the dialog box displayed, click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122170209.19658826443003656264765353727172:50001231000000:2800:A0CEAB76A9FDF33730076B42FABCD0F3C3D8AD9EC48F3B63C8D64DF59AFD27BD.png)
  - If a device has been bound to a profile, go to Certificates, app IDs, and profiles > Profiles, click the Edit device button of a profile to unbind the device from it, and then delete the device.
  - If a device is deleted within a year of being added, it will be grayed out, become unavailable, and continue to count towards the annual device quota. However, after one year, the device will be automatically removed from the list and no longer impact the quota. If a device is deleted after being in the list for a year, it will be directly removed and no longer count towards the device quota.
  - If you want to re-add devices that were deleted within the past year and are currently grayed out, you can do so by adding the devices individually or importing them in batches. Simply update the device names and enter the original UDIDs to add them. Note that the registration time is subject to the time when the device is added for the first time.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122170209.45769195768671642586926397035752:50001231000000:2800:4C265232EC59389B4CCC33302AD1FEF0FD819FCF436B2583E4405BA67168B692.png)

#### Obtaining the UDID

- Phones, tablets, PCs/2-in-1 devices, smart watches, and Vision devices:
  1. Enable USB debugging on the device.
  2. Connect the device to a PC, start the command line tool on the PC, and go to the HDC directory (usually *DevEco Studio installation directory*/sdk/default/openharmony/toolchains). Then run the hdc shell bm get --udid command to obtain the UDID.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122170209.61243166817529014703105075794952:50001231000000:2800:4C573D7B0D033A36B6E5D29DD78FC71028C076BBBADB8036EFA043A222455D23.png)
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122170209.91420358353915321288860791114140:50001231000000:2800:5940B8779F02AF169B2C05EFB5B753541C8A8DA8C312CE86A1FF1B846DE9A336.png)
    - The commands for obtaining the UDID on HarmonyOS and macOS are the same.
    - If "[Fail]ExecuteCommand need connect-key? please confirm a device by help info" is returned after the command is executed, the possible cause is that multiple debugging devices are connected to the PC, or the Emulator and real device are used at the same time.
      - If both the Emulator and real device are used, disconnect the Emulator.
      - If the PC is connected to multiple debugging devices, use the -t parameter to specify the target device each time you run the command. You can run the hdc list targets command to query the connected devices, and then run the hdc -t *connect-key* shell bm get --udid command to specify the target device to be connected. In the command, **connect-key** indicates the device identifier, that is, the information returned by hdc list targets.

- Sports watches:
  1. Use a Huawei phone to download and install HUAWEI DevEco Assistant and HUAWEI Health from AppGallery.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122170209.65913496152385786062134894022077:50001231000000:2800:D45B8594C4E9A0612097A7C67701DA06163C0C36667CF08EED3B2C58E9148E11.png)
    If HUAWEI DevEco Assistant cannot be downloaded, use a phone not running HarmonyOS NEXT.
  2. Open HUAWEI DevEco Assistant and tap the Lite Wearable tab at the bottom.
  3. Tap Connect. This will open HUAWEI Health.
  4. In HUAWEI Health, tap the Devices tab, and then tap Add.
  5. Tap Smart Watch and select a watch model.
  6. Tap PAIR and follow the onscreen instructions to pair the watch with your Huawei phone. When the pairing is successful, the watch model and UDID will be displayed on the HUAWEI DevEco Assistant screen. Tap Copy to copy the UDID to the clipboard.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122170209.46746044365890337929574827452131:50001231000000:2800:20C8017786324FBF6ED3011B027C10C979EE8104B498CF486BFB8E62B108CD37.png)
