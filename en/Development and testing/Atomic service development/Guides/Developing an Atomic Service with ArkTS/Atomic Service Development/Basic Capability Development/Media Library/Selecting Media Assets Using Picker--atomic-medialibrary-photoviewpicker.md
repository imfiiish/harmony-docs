---
title: "Selecting Media Assets Using Picker"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-medialibrary-photoviewpicker
fileName: atomic-medialibrary-photoviewpicker
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ArkTS > Atomic Service Development > Basic Capability Development > Media Library"
updated: "2026-11-19 02:50:17"
---
# Selecting Media Assets Using Picker

When a user needs to share files such as images and videos, you can use Picker to start **Gallery** for the user to select the files to share. No permission is required when Picker is used. Currently, use a UIAbility to start **Gallery** with the window component. The procedure is as follows:

1. Import the [selector module](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-photoaccesshelper)(@ohos.file.photoAccessHelper) and [file management module](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs)(@ohos.file.fs).
  ```
  import photoAccessHelper from '@kit.MediaLibraryKit';
  import fileIo from '@ohos.file.fs';
  import { BusinessError } from '@ohos.base';
  ```
2. Create a **PhotoSelectOptions** instance.
  ```
  const photoSelectOptions = new photoAccessHelper.PhotoSelectOptions();
  ```
3. Set the type and maximum number of the files to select.
  The following uses images as an example. For details about media file types, see **PhotoViewMIMETypes**.
  ```
  photoSelectOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_TYPE; // Set the media file type to IMAGE.
  photoSelectOptions.maxSelectNumber = 5; // Set the maximum number of media files that can be selected.
  ```
4. Create a **photoViewPicker** instance and call **PhotoViewPicker.select** to open the Gallery page for the user to select images. After files are selected successfully, **PhotoSelectResult** is returned.
  The permission on the URIs returned by **select()** is read-only. File data can be read based on the URI. Note that the URI cannot be directly used in the Picker callback to open a file. You need to define a global variable to save the URI and use a button to open the file.
  To obtain metadata such as the file size, access time, modification time, file name, and file path, you can use [@ohos.file.fs (File Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs) and [@ohos.file.fileuri (File URI)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fileuri) APIs based on the URI.
  ```
  let uris: Array<string> = [];
  const photoViewPicker = new photoAccessHelper.PhotoViewPicker();
  photoViewPicker.select(photoSelectOptions).then((photoSelectResult: photoAccessHelper.PhotoSelectResult) => {
    uris = photoSelectResult.photoUris;
    console.info('photoViewPicker.select to file succeed and uris are:' + uris);
  }).catch((err: BusinessError) => {
    console.error(`Invoke photoViewPicker.select failed, code is ${err.code}, message is ${err.message}`);
  })
  ```
5. After the GUI returns from the Gallery, use a button to call other functions. Call **fs.openSync** to open a file based on the URI. After the file is opened, **fs.openSync** returns the file descriptor. Note that the **mode** parameter of **fs.openSync** must be **fs.OpenMode.READ_ONLY**.
  ```
  let uri: string = '';
  let file = fileIo.openSync(uri, fileIo.OpenMode.READ_ONLY);
  console.info('file fd: ' + file.fd);
  ```
6. Call **fs.readSync** to read the data in the file based on the FD. After the data is read, close the FD.
  ```
  let buffer = new ArrayBuffer(4096);
  let readLen = fileIo.readSync(file.fd, buffer);
  console.info('readSync data to file succeed and buffer size is:' + readLen);
  fileIo.closeSync(file);
  ```
