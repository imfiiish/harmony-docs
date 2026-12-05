---
title: "@system.file (File Storage)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-system-file
fileName: js-apis-system-file
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > ArkTS APIs > APIs No Longer Maintained"
updated: "2026-12-02 11:57:10"
---
# @system.file (File Storage)

- Module maintenance policy:
  - For lite wearables, this module is constantly maintained and available.
  - For other device types, this module is no longer maintained since API version 10, and you are advised to use @ohos.file.fs instead.
- The initial APIs of this module are supported since API version 3. Newly added APIs will be marked with a superscript to indicate their earliest API version.

In the following ArkTS example, URI is described as follows:

1. The URI must be in the format of internal://app/xxx.
2. internal://app/ is a fixed prefix, indicating the app root directory. xxx indicates the directory or file name created by the developer.

#### Modules to Import

```
import file from '@system.file';
```

#### File

#### move

static move(options: FileMoveOption): void

Moves a specified file to another specified position.

This API is deprecated since API version 10 for all device types except lite wearables. Use [fileIo.moveFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiomovefile) instead.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FileMoveOption](#filemoveoption) | Yes | Options for moving the files. |

**Example**

ArkTS example:

```
import file from '@system.file';

export default {
  move() {
    file.move({
      srcUri: 'internal://app/myfiles1',
      dstUri: 'internal://app/myfiles2',
      success: function(uri) {
        console.info('call success callback success');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

JS example:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title" style="font-size: 30px;">test</text>
  <input type="button" value="move" class="button" onclick="move"></input>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: column;
  align-items: center;
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}

.title {
  font-size: 100px;
  text-align: center;
  width: 200px;
  height: 100px;
}

.button {
  font-size: 30px;
  text-align: center;
  width: 250px;
  height: 60px;
  background-color: #0078D7;
  color: white;
  border-radius: 5px;
}
```

```
// xxx.js
import file from '@system.file';

export default {
  move() {
    file.move({
      srcUri: 'internal://app/myfiles1',
      dstUri: 'internal://app/myfiles2',
      success: function(uri) {
        console.info('call success callback success');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

#### copy

static copy(options: FileCopyOption): void

Copies a specified file and stores it at a specified position.

Except for Lite Wearable, this API is deprecated since API version 10. Use [fileIo.copyFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiocopyfile) instead.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FileCopyOption](#filecopyoption) | Yes | Options for copying the files. |

**Example**

ArkTS example:

```
import file from '@system.file';

export default {
  copy() {
    file.copy({
      srcUri: 'internal://app/file.txt',
      dstUri: 'internal://app/file_copy.txt',
      success: function(uri) {
        console.info('call success callback success');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

JS example:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title" style="font-size: 30px;">test</text>
  <input type="button" value="copy" class="button" onclick="copy"></input>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: column;
  align-items: center;
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}

.title {
  font-size: 100px;
  text-align: center;
  width: 200px;
  height: 100px;
}

.button {
  font-size: 30px;
  text-align: center;
  width: 250px;
  height: 60px;
  background-color: #0078D7;
  color: white;
  border-radius: 5px;
}
```

```
// xxx.js
import file from '@system.file';

export default {
  copy() {
    file.copy({
      srcUri: 'internal://app/file.txt',
      dstUri: 'internal://app/file_copy.txt',
      success: function(uri) {
        console.info('call success callback success');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

#### list

static list(options: FileListOption): void

Obtains the list of all files in the specified path.

This API is deprecated since API version 10 for all device types except lite wearables. Use [fileIo.listFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfile) instead.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FileListOption](#filelistoption) | Yes | Options for obtaining all files in the specified directory. |

**Example**

ArkTS example:

```
import file from '@system.file';

export default {
  list() {
    file.list({
      uri: 'internal://app/pic',
      success: function(data) {
        console.info(JSON.stringify(data.fileList));
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

JS example:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title" style="font-size: 30px;">test</text>
  <input type="button" value="list" class="button" onclick="list"></input>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: column;
  align-items: center;
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}

.title {
  font-size: 100px;
  text-align: center;
  width: 200px;
  height: 100px;
}

.button {
  font-size: 30px;
  text-align: center;
  width: 250px;
  height: 60px;
  background-color: #0078D7;
  color: white;
  border-radius: 5px;
}
```

```
// xxx.js
import file from '@system.file';

export default {
  list() {
    file.list({
      uri: 'internal://app/pic',
      success: function(data) {
        console.info(JSON.stringify(data.fileList));
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

#### get

static get(options: FileGetOption): void

Obtains information about the specified local file.

This API is deprecated since API version 10 for all device types except lite wearables. Use [fileIo.stat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiostat) instead.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FileGetOption](#filegetoption) | Yes | Options for obtaining information about a local file. |

**Example**

ArkTS example:

```
import file from '@system.file';

export default {
  get() {
    file.get({
      uri: 'internal://app/file',
      success: function(data) {
        console.info(data.uri);
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

JS example:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title" style="font-size: 30px;">test</text>
  <input type="button" value="get" class="button" onclick="get"></input>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: column;
  align-items: center;
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}

.title {
  font-size: 100px;
  text-align: center;
  width: 200px;
  height: 100px;
}

.button {
  font-size: 30px;
  text-align: center;
  width: 250px;
  height: 60px;
  background-color: #0078D7;
  color: white;
  border-radius: 5px;
}
```

```
// xxx.js
import file from '@system.file';

export default {
  get() {
    file.get({
      uri: 'internal://app/file',
      success: function(data) {
        console.info(data.uri);
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

#### delete

static delete(options: FileDeleteOption): void

Deletes a local file.

This API is deprecated since API version 10 for all device types except lite wearables. Use [fileIo.unlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiounlink) instead.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FileDeleteOption](#filedeleteoption) | Yes | Options for deleting a local file. |

**Example**

ArkTS example:

```
import file from '@system.file';

export default {
  delete() {
    file.delete({
      uri: 'internal://app/my_file',
      success: function() {
        console.info('call delete success.');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

JS example:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title" style="font-size: 30px;">test</text>
  <input type="button" value="delete" class="button" onclick="delete"></input>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: column;
  align-items: center;
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}

.title {
  font-size: 100px;
  text-align: center;
  width: 200px;
  height: 100px;
}

.button {
  font-size: 30px;
  text-align: center;
  width: 250px;
  height: 60px;
  background-color: #0078D7;
  color: white;
  border-radius: 5px;
}
```

```
// xxx.js
import file from '@system.file';

export default {
  delete() {
    file.delete({
      uri: 'internal://app/my_file',
      success: function() {
        console.info('call delete success.');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

#### writeText

static writeText(options: FileWriteTextOption): void

Writes text content to a specified file. Only supports text file read and write.

This API is deprecated since API version 10 for all device types except lite wearables. Use [fileIo.write](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiowrite) instead.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FileWriteTextOption](#filewritetextoption) | Yes | Options for writing text into a file. |

**Example**

ArkTS example:

```
import file from '@system.file';

export default {
  writeText() {
    file.writeText({
      uri: 'internal://app/test.txt',
      text: 'Text that just for test.',
      success: function() {
        console.info('call writeText success.');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

JS example:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title" style="font-size: 30px;">test</text>
  <input type="button" value="writeText" class="button" onclick="writeText"></input>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: column;
  align-items: center;
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}

.title {
  font-size: 100px;
  text-align: center;
  width: 200px;
  height: 100px;
}

.button {
  font-size: 30px;
  text-align: center;
  width: 250px;
  height: 60px;
  background-color: #0078D7;
  color: white;
  border-radius: 5px;
}
```

```
// xxx.js
import file from '@system.file';

export default {
  writeText() {
    file.writeText({
      uri: 'internal://app/test.txt',
      text: 'Text that just for test.',
      success: function() {
        console.info('call writeText success.');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

#### writeArrayBuffer

static writeArrayBuffer(options: FileWriteArrayBufferOption): void

Writes buffer content to the specified file. Only supports text document read and write.

This API is deprecated since API version 10 for all device types except lite wearables. Use [fileIo.write](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiowrite) instead.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FileWriteArrayBufferOption](#filewritearraybufferoption) | Yes | Options for writing buffer data into a file. |

**Example**

ArkTS example:

```
import file from '@system.file';

export default {
  writeArrayBuffer() {
    file.writeArrayBuffer({
      uri: 'internal://app/test',
      buffer: new Uint8Array(8),// buffer is of the Uint8Array type.
      success: function() {
        console.info('call writeArrayBuffer success.');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

JS example:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title" style="font-size: 30px;">test</text>
  <input type="button" value="writeArrayBuffer" class="button" onclick="writeArrayBuffer"></input>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: column;
  align-items: center;
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}

.title {
  font-size: 100px;
  text-align: center;
  width: 200px;
  height: 100px;
}

.button {
  font-size: 30px;
  text-align: center;
  width: 250px;
  height: 60px;
  background-color: #0078D7;
  color: white;
  border-radius: 5px;
}
```

```
// xxx.js
import file from '@system.file';

export default {
  writeArrayBuffer() {
    file.writeArrayBuffer({
      uri: 'internal://app/test',
      buffer: new Uint8Array(8),// buffer is of the Uint8Array type.
      success: function() {
        console.info('call writeArrayBuffer success.');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

#### readText

static readText(options: FileReadTextOption): void

Reads text content from a specified file. Only supports text file read and write.

This API is deprecated since API version 10 for all device types except lite wearables. Use [fileIo.readText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioreadtext) instead.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FileReadTextOption](#filereadtextoption) | Yes | Options for reading text from a file. |

**Example**

ArkTS example:

```
import file from '@system.file';

export default {
  readText() {
    file.readText({
      uri: 'internal://app/text.txt',
      success: function(data) {
        console.info('call readText success: ' + data.text);
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

JS example:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title" style="font-size: 30px;">test</text>
  <input type="button" value="readText" class="button" onclick="readText"></input>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: column;
  align-items: center;
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}

.title {
  font-size: 100px;
  text-align: center;
  width: 200px;
  height: 100px;
}

.button {
  font-size: 30px;
  text-align: center;
  width: 250px;
  height: 60px;
  background-color: #0078D7;
  color: white;
  border-radius: 5px;
}
```

```
// xxx.js
import file from '@system.file';

export default {
  readText() {
    file.readText({
      uri: 'internal://app/text.txt',
      success: function(data) {
        console.info('call readText success: ' + data.text);
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

#### readArrayBuffer

static readArrayBuffer(options: FileReadArrayBufferOption): void

Reads the buffer content from a specified file. Only text files are supported for read and write.

This API is deprecated since API version 10 for all device types except lite wearables. Use [fileIo.read](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioread) instead.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FileReadArrayBufferOption](#filereadarraybufferoption) | Yes | Options for reading buffer data from a file. |

**Example**

ArkTS example:

```
import file from '@system.file';

export default {
  readArrayBuffer() {
    file.readArrayBuffer({
      uri: 'internal://app/test',
      position: 10,
      length: 200,
      success: function(data) {
        console.info('call readArrayBuffer success: ' + data.buffer);
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

JS example:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title" style="font-size: 30px;">test</text>
  <input type="button" value="readArrayBuffer" class="button" onclick="readArrayBuffer"></input>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: column;
  align-items: center;
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}

.title {
  font-size: 100px;
  text-align: center;
  width: 200px;
  height: 100px;
}

.button {
  font-size: 30px;
  text-align: center;
  width: 250px;
  height: 60px;
  background-color: #0078D7;
  color: white;
  border-radius: 5px;
}
```

```
// xxx.js
import file from '@system.file';

export default {
  readArrayBuffer() {
    file.readArrayBuffer({
      uri: 'internal://app/test',
      position: 10,
      length: 200,
      success: function(data) {
        console.info('call readArrayBuffer success: ' + data.buffer);
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

#### access

static access(options: FileAccessOption): void

Checks whether a specified file or directory exists.

This API is deprecated since API version 10 for all device types except lite wearables. Use [fileIo.access](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioaccess) instead.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FileAccessOption](#fileaccessoption) | Yes | Options for checking whether a file or directory exists. |

**Example**

ArkTS example:

```
import file from '@system.file';

export default {
  access() {
    file.access({
      uri: 'internal://app/test',
      success: function() {
        console.info('call access success.');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

JS example:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title" style="font-size: 30px;">test</text>
  <input type="button" value="access" class="button" onclick="access"></input>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: column;
  align-items: center;
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}

.title {
  font-size: 100px;
  text-align: center;
  width: 200px;
  height: 100px;
}

.button {
  font-size: 30px;
  text-align: center;
  width: 250px;
  height: 60px;
  background-color: #0078D7;
  color: white;
  border-radius: 5px;
}
```

```
// xxx.js
import file from '@system.file';

export default {
  access() {
    file.access({
      uri: 'internal://app/test',
      success: function() {
        console.info('call access success.');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

#### mkdir

static mkdir(options: FileMkdirOption): void

Creates a directory.

This API is deprecated since API version 10 for all device types except lite wearables. Use [fileIo.mkdir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiomkdir) instead.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FileMkdirOption](#filemkdiroption) | Yes | Options for creating a directory. |

**Example**

ArkTS example:

```
import file from '@system.file';

export default {
  mkdir() {
    file.mkdir({
      uri: 'internal://app/test_directory',
      success: function() {
        console.info('call mkdir success.');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

JS example:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title" style="font-size: 30px;">test</text>
  <input type="button" value="mkdir" class="button" onclick="mkdir"></input>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: column;
  align-items: center;
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}

.title {
  font-size: 100px;
  text-align: center;
  width: 200px;
  height: 100px;
}

.button {
  font-size: 30px;
  text-align: center;
  width: 250px;
  height: 60px;
  background-color: #0078D7;
  color: white;
  border-radius: 5px;
}
```

```
// xxx.js
import file from '@system.file';

export default {
  mkdir() {
    file.mkdir({
      uri: 'internal://app/test_directory',
      success: function() {
        console.info('call mkdir success.');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

#### rmdir

static rmdir(options: FileRmdirOption): void

Deletes a specified directory.

This API is deprecated since API version 10 for all device types except lite wearables. Use [fileIo.rmdir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiormdir) instead.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| options | [FileRmdirOption](#filermdiroption) | Yes | Options for deleting a directory. |

**Example**

ArkTS example:

```
import file from '@system.file';

export default {
  rmdir() {
    file.rmdir({
      uri: 'internal://app/test_directory',
      success: function() {
        console.info('call rmdir success.');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

JS example:

```
<!-- xxx.hml -->
<div class="container">
  <text class="title" style="font-size: 30px;">test</text>
  <input type="button" value="rmdir" class="button" onclick="rmdir"></input>
</div>
```

```
/* xxx.css */
.container {
  display: flex;
  justify-content: column;
  align-items: center;
  left: 0px;
  top: 0px;
  width: 454px;
  height: 454px;
}

.title {
  font-size: 100px;
  text-align: center;
  width: 200px;
  height: 100px;
}

.button {
  font-size: 30px;
  text-align: center;
  width: 250px;
  height: 60px;
  background-color: #0078D7;
  color: white;
  border-radius: 5px;
}
```

```
// xxx.js
import file from '@system.file';

export default {
  rmdir() {
    file.rmdir({
      uri: 'internal://app/test_directory',
      success: function() {
        console.info('call rmdir success.');
      },
      fail: function(data, code) {
        console.error('call fail callback fail, code: ' + code + ', data: ' + data);
      },
    });
  }
}
```

#### FileResponse

Returns a file, including the file information.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of the file. |
| length | number | No | No | File length, in bytes. |
| lastModifiedTime | number | No | No | Timestamp when the file is stored the last time, which is the number of milliseconds elapsed since 1970/01/01 00:00:00 GMT. |
| type | 'dir' \| 'file' | No | No | File type. Available values are as follows: -**dir**: directory; -**file**: file. |
| subFiles | Array<[FileResponse](#fileresponse)> | No | Yes | File list. |

#### FileListResponse

Returns a file list, including the file list information.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| fileList | Array<[FileResponse](#fileresponse)> | No | No | File list. The format of each file is as follows: { uri:'file1', lastModifiedTime:1589965924479, length:10240, type: 'file' } |

#### FileReadTextResponse

Returns the text read, including the text content.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| text | string | No | No | Text read from the specified file. |

#### FileReadArrayBufferResponse

Returns the file read, including the file content.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| buffer | Uint8Array | No | No | Data read. |

#### FileMoveOption

Defines the options used in **move()**.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| srcUri | string | No | No | URI of the file to move. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| dstUri | string | No | No | URI of the location to which the file is to move. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| success | (uri: string) => void | No | Yes | Callback invoked when the API call is successful. This API returns the URI of the destination location. |
| fail | (data: string, code: number) => void | No | Yes | Callback invoked when the API call fails. **data** indicates the error message. **code** indicates an error code returned: **202**: parameter error. **300**: I/O error. **301**: file or directory not found. |
| complete | () => void | No | Yes | Callback invoked when the API call is complete. |

#### FileCopyOption

Optional class that supports the copy API.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| srcUri | string | No | No | URI of the file to copy. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| dstUri | string | No | No | URI of the position to which the file is copied. The app resource path or a URI of the tmp type is not supported. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| success | (uri: string) => void | No | Yes | Callback invoked when the API call is successful. **uri** indicates the URI of the position to which the file is copied. |
| fail | (data: string, code: number) => void | No | Yes | Callback invoked when the API call fails. **data** indicates the error message. **code** indicates an error code returned: **202**: parameter error. **300**: I/O error. **301**: file or directory not found. |
| complete | () => void | No | Yes | Callback invoked when the API call is complete. |

#### FileListOption

Defines the options used in **list()**.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | Directory URI. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| success | (data: FileListResponse) => void | No | Yes | Callback invoked when the API call is successful. **data** is [FileListResponse](#filelistresponse). |
| fail | (data: string, code: number) => void | No | Yes | Callback invoked when the API call fails. **data** indicates the error message. **code** indicates an error code returned: **202**: parameter error. **300**: I/O error. **301**: file or directory not found. |
| complete | () => void | No | Yes | Callback invoked when the API call is complete. |

#### FileGetOption

Defines the options used in **get()**.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of the file. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| recursive | boolean | No | Yes | Whether to recursively obtain the subdirectory file list. The value **true** indicates recursive operation, and **false** indicates non-recursive operation. The default value is **false**. |
| success | (file: FileResponse) => void | No | Yes | Callback invoked when the API call is successful. **file** is [FileResponse](#fileresponse). |
| fail | (data: string, code: number) => void | No | Yes | Callback invoked when the API call fails. **data** indicates the error message. **code** indicates an error code returned: **202**: parameter error. **300**: I/O error. **301**: file or directory not found. |
| complete | () => void | No | Yes | Callback invoked when the API call is complete. |

#### FileDeleteOption

Defines the options used in **delete()**.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of the file to delete. It cannot be an app resource path. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| success | () => void | No | Yes | Callback invoked when the API call is successful. |
| fail | (data: string, code: number) => void | No | Yes | Callback invoked when the API call fails. **data** indicates the error message. **code** indicates an error code returned: **202**: parameter error. **300**: I/O error. **301**: file or directory not found. |
| complete | () => void | No | Yes | Callback invoked when the API call is complete. |

#### FileWriteTextOption

Defines the options used in **writeText()**.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of a local file. If it does not exist, a file will be created. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| text | string | No | No | String to write into the file. |
| encoding | string | No | Yes | Encoding format. The default value is **UTF-8**. |
| append | boolean | No | Yes | Whether to enable the append mode. The default value is **false**. The value **true** means to enable the append mode; the value **false** means the opposite. |
| success | () => void | No | Yes | Callback invoked when the API call is successful. |
| fail | (data: string, code: number) => void | No | Yes | Callback invoked when the API call fails. **data** indicates the error message. **code** indicates an error code returned: **202**: parameter error. **300**: I/O error. |
| complete | () => void | No | Yes | Callback invoked when the API call is complete. |

#### FileWriteArrayBufferOption

Defines the options used in **writeArrayBuffer()**.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of the local file. If the file does not exist, it will be created. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| buffer | Uint8Array | No | No | Buffer from which the data is derived. |
| position | number | No | Yes | Offset of the position in the file where writing starts, in bytes. The default value is **0**. |
| append | boolean | No | Yes | Whether to enable the append mode. The default value is **false**. If the value is **true**, the **position** parameter will become invalid. The value **true** means to enable the append mode; the value **false** means the opposite. |
| success | () => void | No | Yes | Callback invoked when the API call is successful. |
| fail | (data: string, code: number) => void | No | Yes | Callback invoked when the API call fails. **data** indicates the error message. **code** indicates an error code returned: **202**: parameter error. **300**: I/O error. |
| complete | () => void | No | Yes | Callback invoked when the API call is complete. |

#### FileReadTextOption

Defines the options used in **readText()**.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of a local file. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| encoding | string | No | Yes | Encoding format. The default value is **UTF-8**. |
| position | number | No | Yes | Position where the reading starts, in bytes. The default value is the start position of the file. |
| length | number | No | Yes | Length of the data to be read. The value range is [1, 4096], in bytes. If this parameter is left empty, the default value **4096** is used. |
| success | (data: FileReadTextResponse) => void | No | Yes | Callback invoked when the API call is successful. **data** is [FileReadTextResponse](#filereadtextresponse). |
| fail | (data: string, code: number) => void | No | Yes | Callback invoked when the API call fails. **data** indicates the error message. **code** indicates an error code returned: **202**: parameter error. **300**: I/O error. **301**: file or directory not found. **302**: the file content to read exceeds 4 KB. |
| complete | () => void | No | Yes | Callback invoked when the API call is complete. |

#### FileReadArrayBufferOption

Defines the options used in **readArrayBuffer()**.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of a local file. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| position | number | No | Yes | Position where the reading starts, in bytes. The default value is the start position of the file. |
| length | number | No | Yes | Length of data to read, in bytes. If this parameter is not set, the reading proceeds until the end of the file. |
| success | (data: FileReadArrayBufferResponse) => void | No | Yes | Callback invoked when the API call is successful. **data** is [FileReadArrayBufferResponse](#filereadarraybufferresponse). |
| fail | (data: string, code: number) => void | No | Yes | Callback invoked when the API call fails. **data** indicates the error message. **code** indicates an error code returned: **202**: parameter error. **300**: I/O error. **301**: file or directory not found. |
| complete | () => void | No | Yes | Callback invoked when the API call is complete. |

#### FileAccessOption

Defines the options used in **access()**.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of the directory or file. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| success | () => void | No | Yes | Callback invoked when the API call is successful. |
| fail | (data: string, code: number) => void | No | Yes | Callback invoked when the API call fails. **data** indicates the error message. **code** indicates an error code returned: **202**: parameter error. **300**: I/O error. **301**: file or directory not found. |
| complete | () => void | No | Yes | Callback invoked when the API call is complete. |

#### FileMkdirOption

Defines the options used in **mkdir()**.

**System capability:** SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of the directory. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| recursive | boolean | No | Yes | Whether to recursively create the upper-level directory of the specified directory. The default value is **false**. The value **true** means to create upper-level directory recursively; the value **false** means the opposite. |
| success | () => void | No | Yes | Callback invoked when the API call is successful. |
| fail | (data: string, code: number) => void | No | Yes | Callback invoked when the API call fails. **data** indicates the error message. **code** indicates an error code returned: **202**: parameter error. **300**: I/O error. |
| complete | () => void | No | Yes | Callback invoked when the API call is complete. |

#### FileRmdirOption

Defines the options used in **rmdir()**.

**System capability**: SystemCapability.FileManagement.File.FileIO.Lite

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| uri | string | No | No | URI of the directory. Restricted by the underlying file system of lite wearables, the value must meet the following requirements: 1. The URI cannot contain the following special characters: "*+,:;<=>?[]\|\x7F 2. The value can contain a maximum of 128 characters. |
| recursive | boolean | No | Yes | Whether to recursively delete files and subdirectories of the specified directory. The default value is **false**. The value **true** means to recursively delete files and subdirectories of the specified directory; the value **false** means the opposite. |
| success | () => void | No | Yes | Callback invoked when the API call is successful. |
| fail | (data: string, code: number) => void | No | Yes | Callback invoked when the API call fails. **data** indicates the error message. **code** indicates an error code returned: **202**: parameter error. **300**: I/O error. **301**: file or directory not found. |
| complete | () => void | No | Yes | Callback invoked when the API call is complete. |
