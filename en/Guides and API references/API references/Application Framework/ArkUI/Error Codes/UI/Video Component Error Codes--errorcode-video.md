---
title: "Video Component Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-video
fileName: errorcode-video
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > Error Codes > UI"
updated: "2026-12-02 11:58:47"
---
# Video Component Error Codes

This topic describes only module-specific error codes. For details about media error codes, see [Media Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-media). For details about universal error codes, see [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 103601 Failed to Create the Player

**Error Message**

Failed to create the media player.

**Description**

This error code is reported when the player fails to be created.

**Possible Causes**

The media service does not exist, or the memory is insufficient.

**Solution**

Destroy the current instance and re-create an instance. If re-creation fails, stop the related operations.

#### 103602 Invalid Video Resource

**Error Message**

Not a valid source.

**Description**

This error code is reported when the configured video source is invalid.

**Possible Causes**

The system cannot locate the resource file, or the resource file is corrupted.

**Solution**

Ensure that the resource file exists and is intact, and then reset the video source for the **Video** component.
