---
title: "Registering a Device"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-add-device-0000002283189937
fileName: agc-help-add-device-0000002283189937
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Devices"
updated: "2025-12-22 03:58:08"
---
# Registering a Device

Before debugging your HarmonyOS app or atomic service on a real device, or using the internal testing feature, you must first register the device with the AppGallery Connect device list using its UDID. The device specified in the profile will then be selected from this list.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115808.88940700993844449140976386484885:50001231000000:2800:C9154B1680C45F80B82A9BC8AD938949B5C685D891B9D033B260098FA7082EAA.png)

An account can register a maximum of 100 devices each year.

#### Procedure

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Devices.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115808.56596967553802759982142204388677:50001231000000:2800:E4F83D36DA83602F493DB48BB064F53727B5ECC7F0E888DC89A66ED54E25FF63.png)
  - To add a single device, click Add device in the upper right corner. Set required parameters in the displayed dialog box and click Submit.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115808.72676007495119611622030741635027:50001231000000:2800:337890014DFB292FB3F2F1D0E4D5C1F97A2CFBB2252A31884FE3AD91643FCA3B.png)
    | Parameter | Description |
    | --- | --- |
    | Name | Custom device name, which can contain a maximum of 100 characters. To identify different test devices, you are advised to use an easily identifiable name, such as **User *XX** or **Model *XX**. |
    | Type | Type of the device to be registered. |
    | UDID | Unique ID of a device, which is a string of 64 characters containing only letters and digits. You can obtain the UDID from the corresponding device. For details about how to obtain the UDID for each device type, please refer to the [description](#section67331926102911). |
  - To add devices in batches, click Import devices in the upper right corner. The dialog box for importing devices is displayed.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115808.70686411386041727148434400659931:50001231000000:2800:443C4763BCE7F702FC588BFB8EB2BD79D98F8280974CAA36083B1C5B9F9E10BD.png)
    1. Click Import template to download the template.
    2. Fill out the template with information about the devices to be imported.
      | Parameter | Description |
      | --- | --- |
      | Name | Custom device name, which can contain a maximum of 100 characters. To identify different test devices, you are advised to use an easily identifiable name, such as **User *XX** or **Model *XX**. |
      | Type | Type of the device to be registered. |
      | UDID | CAUTION: Ensure that the **UDID** column is in text format. Unique ID of a device, which is a string of 64 characters containing only letters and digits. You can obtain the UDID from the corresponding device. For details about how to obtain the UDID for each device type, please refer to the [description](#section67331926102911). |
    3. Click Upload a file or drag the filled template file to upload it. Click Submit.
3. Check the imported devices on the Devices page.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115808.02766652424429394554825303296505:50001231000000:2800:E29A5AE189689B0802AEF6F867227BADFF1E8C41F68B86B8960F6FD150F236D5.png)

#### Obtaining the UDID

- Phones, tablets, PCs/2-in-1 devices, smart watches, and Vision devices:
  1. Enable USB debugging on the device.
  2. Connect the device to a PC, start the command line tool on the PC, and go to the HDC directory (usually *DevEco Studio installation directory*/sdk/default/openharmony/toolchains). Then run the hdc shell bm get --udid command to obtain the UDID.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115808.39608674561216312920576257995511:50001231000000:2800:1BE4E928EABFE536A3FB0D03CE72C4DF1BBA2E419810E5DF39A527AEF96FC5DF.png)
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115808.41505287185067001459405199043687:50001231000000:2800:57CB1F2F142F46EB0C4B57DF9460B90B42472DBF7718C11BD025BD6CBC39AFFF.png)
    - The commands for obtaining the UDID on HarmonyOS and macOS are the same.
    - If "[Fail]ExecuteCommand need connect-key? please confirm a device by help info" is returned after the command is executed, the possible cause is that multiple debugging devices are connected to the PC, or the Emulator and real device are used at the same time.
      - If both the Emulator and real device are used, disconnect the Emulator.
      - If the PC is connected to multiple debugging devices, use the -t parameter to specify the target device each time you run the command. You can run the hdc list targets command to query the connected devices, and then run the hdc -t *connect-key* shell bm get --udid command to specify the target device to be connected. In the command, **connect-key** indicates the device identifier, that is, the information returned by hdc list targets.

- Sports watches:
  1. Use a Huawei phone to download and install HUAWEI DevEco Assistant and HUAWEI Health from AppGallery.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115808.38682345076805785159556805136528:50001231000000:2800:9853DE1FE8AD7344124B7C326E019692CBBE8A4E8F72965821C55D8D311C3044.png)
    If HUAWEI DevEco Assistant cannot be downloaded, use a phone not running HarmonyOS NEXT.
  2. Open HUAWEI DevEco Assistant and tap the Lite Wearable tab at the bottom.
  3. Tap Connect. This will open HUAWEI Health.
  4. In HUAWEI Health, tap the Devices tab, and then tap Add.
  5. Tap Smart Watch and select a watch model.
  6. Tap PAIR and follow the onscreen instructions to pair the watch with your Huawei phone. When the pairing is successful, the watch model and UDID will be displayed on the HUAWEI DevEco Assistant screen. Tap Copy to copy the UDID to the clipboard.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251222115808.10604184764195554143218892018205:50001231000000:2800:A0325B7E87885F38CD64F83CF75360A0DC081CF2D5A4E3F56ECBEBB00B7E44F2.png)
