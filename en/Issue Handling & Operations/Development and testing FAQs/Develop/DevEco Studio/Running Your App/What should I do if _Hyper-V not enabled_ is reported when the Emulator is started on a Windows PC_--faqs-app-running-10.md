---
title: "What should I do if 'Hyper-V not enabled' is reported when the Emulator is started on a Windows PC?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-running-10
fileName: faqs-app-running-10
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Running Your App"
updated: "2026-05-15 01:46:24"
---
# What should I do if "Hyper-V not enabled" is reported when the Emulator is started on a Windows PC?

**Symptom 1**

When starting the Emulator, if Hyper-V is not enabled, or if the Emulator is used in a virtual environment, "Hyper-V not enabled." is reported.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/IbxZFgDvQ-O-OGUjOD6NiQ/en-us_image_0000002394049758.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=021776D62AA0517786F08F07E7C4CA2820150BDB95776D71CF01DD3613963C77)

**Solution**

1. Ensure that the [Working Environment](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-requirements) of the Emulator meets the requirements.
2. If the CPU supports virtualization, choose **Control Panel** > **Programs** > **Programs and Features** > **Turn Windows features on or off** (for Windows 11, go to **System** > **Optional features** > **Related settings** > **More Windows features**), select **Hyper-V**, **Windows Hypervisor Platform**, and **Virtual Machine Platform**, click **OK**, and restart the PC. If the issue persists, open the CLI as an administrator, run the **bcdedit /set hypervisorlaunchtype auto** command, and restart the PC.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/7Yo9wMEJSWaf1oAk3LfOwg/en-us_image_0000002394210146.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEB3FEB627FD5B500F66120F097C9055FC1A2E8FFDE313C282604894C061AC7D)
3. If the error persists, open the CLI as an administrator, run the following command, and restart the computer.
  ```
  bcdedit /set hypervisorlaunchtype auto
  ```
4. If the issue persists, choose **Task Manager** > **Performance**. If **Virtualization** is disabled or not enabled, it is disabled in the BIOS. In this case, go to the BIOS settings page based on the mainboard model of the computer and enable the virtualization feature.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/mqYgGrtiTn6wCueTLtRwMw/en-us_image_0000002427649925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130723Z&HW-CC-Expire=31536000000&HW-CC-Sign=B12FAC64A915434FE977D859A44E4DB179E7756D0197B3F57C22D3AF18C5318C)

If you encounter other problems during the installation and startup of Hyper-V, refer to related documents based on the system version. For more information about Hyper-V installation, see [Install Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/Install-Hyper-V?f=255&MSPPError=-2147217396&tabs=powershell&pivots=windows), [System requirements for Hyper-V on Windows and Windows Server](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/host-hardware-requirements?pivots=windows).
