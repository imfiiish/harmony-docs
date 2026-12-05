---
title: "Accessing Device Files"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-device-file-explorer
fileName: ide-device-file-explorer
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App"
updated: "2026-12-03 06:51:10"
---
# Accessing Device Files

DevEco Studio provides Device File Browser that simplifies file management on connected devices. You can create, delete, upload, and download files on the target device without using any CLI. Currently, Device File Browser offers two views: file view and app sandbox view.

#### Scenarios

- Display the file list and basic file information of a device.
- Search for a file or folder on a device.
- Create or delete files on a device.
- Upload files from the local PC to a device or download files from a device to the local PC.

#### Constraints

- Devices can be connected using a USB cable or via Wi-Fi.
- Unauthorized access to directories is not supported. Permissions are required for creating, deleting, uploading, and downloading files on a device.
- Files cannot be dragged.
- File modification on the device is not supported. If you need to modify a file, download it to the PC, modify the file locally, and upload the modified file to the device.
- The app sandbox view is not compatible with emulator devices.
- To use the app sandbox view for inspecting the file structure and performing operations like adding, deleting, uploading, or downloading within the app sandbox, the app must be a debug app.

#### Procedure

1. On the menu bar, choose **View** > **Tool Windows** > **Device File Browser** to start Device File Browser.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/d7ES8wE1RzqIGyg7t36bLg/en-us_image_0000002821742831.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1C307ED8E788E0F018188B7DA802FDD50E11997C2323844C8DCDDEC1A51ACECB)
2. Select a device from the drop-down list box.
3. After you select a device, the file/folder list of the device is displayed. You can perform the following operations:
  1. Create or delete a file or folder.
  2. Transfer files between the local PC and the device. To download a file or folder to the local PC, right-click the file or folder and choose Save As. To upload a file to the device, right-click the file on the local PC and choose Upload.
    To view a database file, you can download the database file (for example, **data > app > el2 > 100 > database > *Project name* > entry > rdb > *File name**) to the PC and use other tools to view the file.
    Since DevEco Studio 6.0.0 Beta2, you can hold down **Ctrl** or **Shift** and click the left mouse button (hold down **Command** or **Shift** and click the left mouse button on macOS) to select multiple files or directories for downloading to your local computer. Since DevEco Studio 6.0.2 Beta1, the same multi-select capability is supported for deleting multiple files or directories.
  3. Enter a keyword in the search box to search for directories and files.
  4. Double-click a file to open it on DevEco Studio. The file opened is downloaded to a temporary directory (%USER%\AppData\Local\Huawei\DevEcoStudio{*Version number*}\device-file-browser\{*Device name*}\{*File path on the device*}) by default. After the file is closed, the temporary file will be automatically deleted.
  5. If a file is uploaded to the device using a command, you need to right-click the folder and choose Synchronize from the shortcut menu. Then, the file can be displayed in the Device File Browser window.

#### Accessible Directories

Device File Browser provides access to the following directories: [app sandbox directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory), temporary directory, log directory, device public directory, and media library directory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e/v3/J7iSCsgITMuqiP8JAcz8Pg/en-us_image_0000002792862936.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=405DEFD25132E5A80EA487D13ACB9C506560B1921558073DBC795D61C9769518)

#### App Sandbox Directory

The app sandbox directory is where data and resource files related to the app are stored. You can access this directory in two ways:

- File view
  The file view displays the file structure of the current device as it exists on the device according to the device's actual physical paths.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0f/v3/hZOm8njRS2-8TfBdEAPCsg/en-us_image_0000002821742853.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=82BD23FCA0B2B54BEF1B2ACFED9F20A41AB0BE3002260B1106715A5CCB08545F)
  The physical path of the app sandbox on the device is **/data/app/{el1,el2}/100/{base,database}/{*packageName*}**.
  Under the file view, files in the **el1** directory are read-only, while files in the **el2** directory can also be downloaded, but no other operations are allowed.

- App sandbox view
  The app sandbox view displays the structure of all debug apps within their respective sandboxes.
  Since DevEco Studio 6.1.0 Beta1, you can click ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/98/v3/bv6Kvx4QRXi65ufVXepwng/en-us_image_0000002821822853.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F719A6F036C153D4C77A0C7471851FC165D79A519E0463825D92C0536DFFC32) to filter the sandbox directory corresponding to the current project.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/IlxLlsXnR7Ww3Bwno8-kpw/en-us_image_0000002821822855.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6C09E333D722467F2DFFD22F210A970B9079C614A31DCA6013EA85A78B4BCE24)
  To view the file structure of an app using the sandbox view on API versions earlier than 15, you must configure the **ohos.permission.INTERNET** permission to enable Internet access within the **module.json5** file, and then reinstall the app.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/WPf1r7pyTFmVv9jNq1KRdQ/en-us_image_0000002792862926.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=71A5C3BC93BBCA97214F1ABC715955AA26D747E29341EF654216AF7BE2F59FFF)
  The sandbox path is **/data/storage/{el1,el2}/{base,database}**, which corresponds to the physical path.
  Under the app sandbox view, files in both the **el1** and **el2** directories can be created, deleted, uploaded, and downloaded.
  Since DevEco Studio 6.0.1 Release, the cloud space directory **/data/storage/el2/cloud** has been added. For details about how to use this directory, see [Device-Cloud File Sync](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloud-sync-file-overview).

#### Temporary Directory

The temporary directory, at **/data/local/tmp/**, is used to store temporary files generated during debugging and testing. You can create, delete, upload, and download files in this directory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/5KngsSL6RVSOrVUdgQb17Q/en-us_image_0000002793022894.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=515EDC17F27C588B726468CB5BF298767B2F86F5B6414403716431A753610DCA)

#### Log Directory

When your app is running, logs are generated in real time using HiLog and stored in the HiLog output buffer, which is typically 256 KB. When the buffer reaches its capacity, historical logs are saved as compressed packages in the **/data/log/hilog/** directory.

To view historical logs, download the compressed packages and the **hilog_dict.XXX.zip** file (data dictionary file) in the directory, and then use the [hilogtool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hilog-tool) to parse the log files.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/Hk2-DVn6TxacoZqqniegtA/en-us_image_0000002792862934.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E65C0DCBEA72E15BA2AEBF0F5F4ED7A19CE6AF82BB3EBD1ADC12AD3DE2E6D6CB)

#### Public Directories

The public directories, such as **Desktop**, **Documents**, and **Downloads**, are at **/storage/media/100/local/files/Docs**. You can delete, upload, and download files in these directories.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/06/v3/eIINe4WzRieXPJZob61Ksw/en-us_image_0000002793022906.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A49A63FCB37A16CABFBF11E2C9873784D173A36A604991DF081D4BF82BA1BFC)

#### Media Library Directory

Since API version 22, the media library directory **/mnt/data/100/media_fuse/Photo** has been added. The original directory **/storage/media/100/local/files/Photo** is now a symbolic link that redirects to **/mnt/data/100/media_fuse/Photo**. This new directory enables upload, download, and deletion of image and video files.

Wearables do not support the media library directory.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/LwK4eiTuQj-XqAfbzlLU5A/en-us_image_0000002792862928.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=55FB8AD593167876A75EEDA19B36A3F839D8DEF36D0285A3C06E0E7AAAA9185D)

#### Special Directories

There are two special directories on the device: **faultlog** and gallery directories. These directories are not displayed in Device File Browser, but can be accessed using hdc commands.

#### faultlog Directory

When an app crashes, a crash log is generated and saved in

/data/log/faultlog/faultlogger

. While you cannot view this directory directly in Device File Browser, you can access and export its contents using hdc commands.

1. To query the crash log list:
  - For devices running versions earlier than 5.1.0.54:
    ```
    hdc shell hidumper -s 1201 -a "-p Faultlogger"
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d7/v3/Q53NV8brS8CKrZ1Ru_5GMA/en-us_image_0000002821742843.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=EE8A2252E2BDD92F387E7D5817498E43DD06080AFC6B9348F58606D3B5A3CFCA)
  - For devices running 5.1.0.54 or later (the timestamp includes milliseconds):
    ```
    hdc shell hidumper -s 1201 -a "-p Faultlogger %s -LogSuffixWithMs"
    ```
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a1/v3/-pikHXoIRbaKRfSWR-v3_g/en-us_image_0000002793022904.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=471FCE5E482FE41478CC9EEF331E16E7AF9F1CC50B290037224D0DFE2B2241C0)
2. To view a specified crash log file:
  ```
  hdc shell hidumper -s 1201 -a "-p Faultlogger -f {filename}"
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/uZTY0EZMQA6I3l30xNy5CA/en-us_image_0000002821822851.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=0774668F198F22EFD1543A8304B2AE6DF553119280EA61FC82F5E6DC70B38C64)
3. To download the log file to the specified path on your local PC:
  ```
  hdc file recv /data/log/faultlog/faultlogger/{filename} {path}
  ```
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/DkrwIL2zR-iZ3pSMpGTsgw/en-us_image_0000002792862956.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=BC43F93091AA43A7FA872AACEA9E8C3DAF2DA9C2259AD2C299FBFE2E931D861D)

#### Gallery Directory

The gallery directory stores image and video files generated by system apps, such as the screen recorder and camera. To download these files to your local PC, perform the following:

1. View the file name and extension of the desired media file, for example, a.mp4.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/a4R9S6hPRtSgHJWd6wuwuA/en-us_image_0000002792862954.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B156CA6375157D25FF4E9043F52ABE0E2BF81E5F20D6504528D490504E8E173)
2. Query the file path and record it as {FilePath}.
  ```
  hdc shell mediatool query a.mp4 -u
  ```
  - If the query result contains the uri field, the file path (on the third line of the result) cannot be directly used for download.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4e/v3/6mkUMpwfQvCVV22yXVDklg/en-us_image_0000002793022908.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1187D2E88E976028759FDC97BFB73FD0D817F1CCAAC210D59DEB840461429798)
    In this case, use the value of **uri** to save the file to a path on which you have the download permission, for example, **/data/local/tmp**:
    ```
    hdc shell mediatool recv file://media/Photo/2/VID_1744944984_000/a.mp4 /data/local/tmp
    ```
    The second line in the output is the downloadable file path.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/cb/v3/1yGzGcOMQ560yVk8qOthUQ/en-us_image_0000002793022910.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1D99FF5A409AFD939931E0AEA3C1C2E86CD69E18F41F68E29B1B09306A9EF6F1)
  - If the query result does not contain the uri field, the downloadable file path is listed on the second line of the output.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/KK0iAP7kRhy2hmjPFaDneg/en-us_image_0000002821822861.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=122FD3F9950C22F310BE11FAF546CC8E8589AA9F135739EE603E22BC72C51E10)
3. Use the downloadable file path to download the file to your local PC.
  ```
  hdc file recv {FilePath} .\
  ```

#### Accessing the App Sandbox in CLI Mode

You can access the [sandbox directory](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory#mappings-between-application-sandbox-paths-and-physical-paths) of debug apps through the CLI.

- Since API version 15, you are advised to use the hdc tool to access the sandbox directory of your debug app. For details about hdc, see hdc.
  1. Start the app on the device.
    ```
    $ hdc shell aa start -a {abilityName} -b {bundleName}
    start ability successfully.
    ```
    - abilityName: ability name of the app.
    - bundleName: name of the app bundle to debug.
  2. Run commands to access the app sandbox directory, create directory files, and delete files from the specified directory.
    ```
    $ hdc shell -b {bundleName} ls -lZ -A "./data/storage/el2/base"          // List files in the app sandbox /el2/base directory (return full file information).
    $ hdc shell -b {bundleName} ls -A "./data/storage/el2/base"          // List files in the app sandbox /el2/base directory (return only file names).
    $ hdc shell -b {bundleName} mkdir -p "./data/storage/el2/base/test"     // Create a test directory under the app sandbox /el2/base directory.
    $ hdc shell -b {bundleName} rm -r "./data/storage/el2/base/test.txt"  // Delete the test.txt file under the app sandbox /el2/base directory.
    $ hdc shell -b {bundleName} rm -r "./data/storage/el2/base/test"      // Delete the test directory under the app sandbox /el2/base directory.
    ```
  3. Run commands to send files to the app sandbox directory and download files from the sandbox to the local PC.
    ```
    $ hdc file send -b {bundleName} "D:\test.txt" "./data/storage/el2/base"    // Send the file to the device sandbox /el2/base directory.
    $ hdc file recv -b {bundleName} "./data/storage/el2/base/test.txt" D:\  // Download the file from the device sandbox /el2/base directory to the local PC.
    ```
- For API version 22 and earlier, perform the following to access the sandbox directory of your debug app. Since API version 23, this method is no longer supported. Use the hdc tool described above instead.
  1. Add the Internet access permission to the module.json5 file of the entry module.
    ```
    "requestPermissions": [
      {"name":  "ohos.permission.INTERNET"}
    ]
    ```
  2. Launch the bftpd service for the app on the device and check whether the service has started successfully on the specified port:
    ```
    $ aa process -b {bundleName} -a {abilityName} -p "/system/bin/bftpd -D -p {port}"  -S
    start native process successfully.
    $ ps -ef | grep bftpd
    20020143     12254   613 0 11:52:53 ?     00:00:00 bftpd -D -p 9021   // The bftpd service starts successfully on the corresponding port.
    shell        13035 11901 10 11:54:44 ?    00:00:00 grep bftpd
    ```
    - bundleName: name of the app bundle to debug.
    - abilityName: ability name of the app.
    - port: available port number.
  3. Run commands to access the app sandbox directory, create directory files, and delete files from the specified directory.
    ```
    $ ftpget -p {port} -P guest -u anonymous localhost -l /data/storage/el2/base           // List files in the app sandbox /el2/base directory (return full file information).
    $ ftpget -p {port} -P guest -u anonymous localhost -L /data/storage/el2/base           // List files in the app sandbox /el2/base directory (return only file names).
    $ ftpget -p {port} -P guest -u anonymous localhost -M /data/storage/el2/base/test      // Create a test directory under the app sandbox /el2/base directory.
    $ ftpget -p {port} -P guest -u anonymous localhost -d /data/storage/el2/base/test.txt  // Delete the test.txt file under the app sandbox /el2/base directory.
    $ ftpget -p {port} -P guest -u anonymous localhost -D /data/storage/el2/base/test      // Delete the test directory under the app sandbox /el2/base directory (only empty directories can be deleted).
    ```
  4. Run the command to send files to the app sandbox directory and download files from the sandbox to the local device. (/data/local/tmp/ is used as a transit directory.)
    ```
    $ hdc file send test.txt /data/local/tmp/test.txt    // First, send the file to the data/local/tmp directory on the device.
    $ ftpget -p {port} -P guest -u anonymous localhost -s /data/local/tmp/test.txt /data/storage/el2/base/test.txt  // Then, push it to the app sandbox directory.
    $ ftpget -p {port} -P guest -u anonymous localhost -g /data/local/tmp/test.txt /data/storage/el2/base/test.txt  // First, download the file to the data/local/tmp directory on the device.
    $ hdc file recv /data/local/tmp/test.txt test.txt  // Then, obtain it from the device.
    ```

#### FAQs

What should I do if opening a folder in the app sandbox view displays the "[Fail][E003001] Invalid bundle name" message?

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/_TwlGKSATie5EKumht8j7g/en-us_image_0000002821742841.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=451AE0BC485778B40C0A989CE12BC21F525F9122362BD6566625DC34D5837D83)

Follow the steps below to troubleshoot:

1. Check whether the app is a debug app. Only debug apps support sandbox file access.
2. Check whether the app has been launched at least once. If the app has not been run yet or the device was restarted after installation, the app sandbox may not be mounted. To fix the issue, run the app and then right-click the target folder in Device File Browser and choose Synchronize.
