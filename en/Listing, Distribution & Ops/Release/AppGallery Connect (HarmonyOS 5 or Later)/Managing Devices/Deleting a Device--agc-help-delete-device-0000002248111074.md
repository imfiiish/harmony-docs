---
title: "Deleting a Device"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-delete-device-0000002248111074
fileName: agc-help-delete-device-0000002248111074
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Devices"
updated: "2026-01-22 08:24:27"
---
# Deleting a Device

If a registered device is no longer used, you can delete it from the list.

1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
2. In the navigation tree on the left, choose Devices.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122162427.57367726239759006615142868639423:50001231000000:2800:F030F841F096FDC04F79094F6912DDFF2F030C550E6A421EAE8BD377E8A1A9B2.png)
3. Select one or more devices to be deleted and click Delete. In the displayed dialog box, click OK.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122162427.29230214415605138276129415470219:50001231000000:2800:2854DEB5C7A7A7A373659FEB9FD08CBD8D4635DBD2082EFDEA4DDF7D3870528B.png)
  If the message shown in the following figure is displayed, some devices have been bound to a profile. Unbind them as follows:
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122162427.51464326772653682460288510441170:50001231000000:2800:1BC13C7B5D13C9DDA206725D95F5F68EA6AB85296F00AD3C876F98DC78DDD994.png)
  1. Choose Profiles from the navigation tree on the left.
  2. Click Edit device next to the profile to be unbound.
  3. Deselect the device to be unbound from the profile.
4. Return to the device list and view the device deletion status.
  - If a device is deleted within a year of being added, it will be grayed out and become unavailable, as shown in the following figure. However, it continues to count towards the annual device quota. However, after one year, the device will be automatically removed from the list and no longer impact the quota. If a device is deleted after being in the list for a year, it will be directly removed and no longer count towards the device quota.
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260122162427.73540345391824854653148789416322:50001231000000:2800:0C459510601AE0BFBA89D6DF4916CDFB7878DA1B8B17FA8C26729A4F1E11780C.png)
  - If you want to re-add devices that were deleted within the past year and are currently grayed out, you can do so by adding the devices individually or importing them in batches. Simply update the device names and enter the original UDIDs to add them. Note that the registration time is subject to the time when the device is added for the first time.
