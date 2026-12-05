---
title: "What should I do if the image path passed from ArkTS to C++ cannot be read by the C++ code?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-media-library-4
fileName: faqs-media-library-4
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Media File Management (Media Library)"
updated: "2026-05-15 01:46:49"
---
# What should I do if the image path passed from ArkTS to C++ cannot be read by the C++ code?

**Symptom**

After an image is imported and the image path is passed from ArkTS to C++, the image fails to be read in C++.

**Solution**

Currently, the user paths cannot be opened at the C++ layer. You can only open the file in ArkTS, pass the FD to C, and use **dopen** to open it.

**Sample Code**

Save the image file to the sandbox directory and pass the FD to C. Then, the file can be operated based on the FD in C.

```
import { BusinessError } from '@kit.BasicServicesKit';
import { fileIo } from '@kit.CoreFileKit';
import { common } from '@kit.AbilityKit';
import { photoAccessHelper } from '@kit.MediaLibraryKit';

let context = AppStorage.get("context") as UIContext;
let filesDir = context.getHostContext()?.filesDir;
function savePictureToContext(){
  const photoSelectOptions = new photoAccessHelper.PhotoSelectOptions();
  photoSelectOptions.MIMEType = photoAccessHelper.PhotoViewMIMETypes.IMAGE_TYPE; // Filter and select media file type as IMAGE
  photoSelectOptions.maxSelectNumber = 5; // Select the maximum number of media files
  let uris: Array<string> = [];
  const photoViewPicker = new photoAccessHelper.PhotoViewPicker();
  photoViewPicker.select(photoSelectOptions).then((photoSelectResult: photoAccessHelper.PhotoSelectResult) => {
    uris = photoSelectResult.photoUris;
    console.info('photoViewPicker.select to file succeed and uris are:' + uris);
  }).catch((err: BusinessError) => {
    console.error('Invoke photoViewPicker.select failed, code is'+ err.code+', message is '+err.message);
  })
  let uri: string = uris[0];
  let file = fileIo.openSync(uri, fileIo.OpenMode.READ_ONLY);
  console.info('file fd: ' + file.fd);
  let fd =file.fd;
  fileIo.copyFileSync(fd, filesDir + '/test2.jpg')
  let file2 = fileIo.openSync(filesDir + '/test2.jpg', fileIo.OpenMode.READ_ONLY );
  let file3 = fileIo.openSync(filesDir + '/test3.jpg', fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
  // After passing fd in, the C end can call it
  // ReadFile(file2.fd,file3.fd)
}
```
