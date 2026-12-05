---
title: "@ohos.fileio (File Management)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-fileio
fileName: js-apis-fileio
lang: en
section: "Guides and API references > API references > Application Framework > Core File Kit > ArkTS APIs > APIs No Longer Maintained"
updated: "2026-12-02 11:56:39"
---
# @ohos.fileio (File Management)

The **FileIO** module provides APIs for file storage and management, including basic file management, directory management, file information statistics, and stream read and write.

- The initial APIs of this module are supported since API version 6. Newly added APIs will be marked with a superscript to indicate their earliest API version.
- The APIs provided by this module are deprecated since API version 9. You are advised to use @ohos.file.fs.

#### Modules to Import

```
import fileio from '@ohos.fileio';
```

#### How to Use

Before using this functional module to operate on files/directories, you need to obtain the application sandbox path pathDir. For details about how to obtain the sandbox path and the usage of the related APIs, see [Application Context - Obtaining the Application File Path](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/application-context-stage#obtaining-application-file-paths).

#### fileio.stat

stat(path: string): Promise<Stat>

Obtains file information. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.stat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiostat) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Stat](#stat)> | Promise that returns the file information obtained. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "test.txt";
fileio.stat(filePath).then((stat: fileio.Stat) => {
  console.info("getFileInfo succeed, the size of file is " + stat.size);
}).catch((err: BusinessError) => {
  console.error("getFileInfo failed with error:" + err);
});
```

#### fileio.stat

stat(path: string, callback: AsyncCallback<Stat>): void

Obtains file information. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.stat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiostat-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| callback | AsyncCallback<[Stat](#stat)> | Yes | Callback used to return the file information obtained. |

**Example**

```
import { BusinessError } from '@ohos.base';
fileio.stat(pathDir, (err: BusinessError, stat: fileio.Stat) => {
  // Example code in Stat
});
```

#### fileio.statSync

statSync(path: string): Stat

Obtains file information. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.statSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiostatsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |

**Return value**

| Type | Description |
| --- | --- |
| [Stat](#stat) | File information obtained. |

**Example**

```
let stat = fileio.statSync(pathDir);
// Example code in Stat
```

#### fileio.opendir

opendir(path: string): Promise<Dir>

Opens a directory. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.listFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfile) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the directory to open. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Dir](#dir)> | Promise that returns the **Dir** object opened. |

**Example**

```
import { BusinessError } from '@ohos.base';
let dirPath = pathDir + "/testDir";
fileio.opendir(dirPath).then((dir: fileio.Dir) => {
  console.info("opendir succeed");
}).catch((err: BusinessError) => {
  console.error("opendir failed with error:" + err);
});
```

#### fileio.opendir

opendir(path: string, callback: AsyncCallback<Dir>): void

Opens a file directory. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.listFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfile-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the directory to open. |
| callback | AsyncCallback<[Dir](#dir)> | Yes | Callback invoked when the directory is opened asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
fileio.opendir(pathDir, (err: BusinessError, dir: fileio.Dir) => {
  // Example code in Dir struct
  // Use read/readSync/close.
});
```

#### fileio.opendirSync

opendirSync(path: string): Dir

Opens a directory. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.listFileSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfilesync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the directory to open. |

**Return value**

| Type | Description |
| --- | --- |
| [Dir](#dir) | **Dir** object opened. |

**Example**

```
let dir = fileio.opendirSync(pathDir);
// Example code in Dir struct
// Use read/readSync/close.
```

#### fileio.access

access(path: string, mode?: number): Promise<void>

Checks whether this process can access a file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.access](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioaccess) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| mode | number | No | Options for accessing the file. You can specify multiple options, separated with a bitwise OR operator (\|). The default value is **0**. The options are as follows: - **0**: Check whether the file exists. - **1**: Check whether the process has the execute permission on the file. - **2**: Check whether the process has the write permission on the file. - **4**: Check whether the process has the read permission on the file. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.access(filePath).then(() => {
  console.info("access succeed");
}).catch((err: BusinessError) => {
  console.error("access failed with error:" + err);
});
```

#### fileio.access

access(path: string, mode?: number, callback: AsyncCallback<void>): void

Checks whether this process can access a file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.access](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioaccess-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| mode | number | No | Options for accessing the file. You can specify multiple options, separated with a bitwise OR operator (\|). The default value is **0**. The options are as follows: - **0**: Check whether the file exists. - **1**: Check whether the process has the execute permission on the file. - **2**: Check whether the process has the write permission on the file. - **4**: Check whether the process has the read permission on the file. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file is asynchronously checked. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.access(filePath, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.accessSync

accessSync(path: string, mode?: number): void

Checks whether this process can access a file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.accessSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioaccesssync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| mode | number | No | Options for accessing the file. You can specify multiple options, separated with a bitwise OR operator (\|). The default value is **0**. The options are as follows: - **0**: Check whether the file exists. - **1**: Check whether the process has the execute permission on the file. - **2**: Check whether the process has the write permission on the file. - **4**: Check whether the process has the read permission on the file. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
try {
  fileio.accessSync(filePath);
} catch(error) {
  let err: BusinessError = error as BusinessError;
  console.error("accessSync failed with error:" + err);
}
```

#### fileio.close7+

close(fd: number): Promise<void>

Closes a file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.close](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioclose) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to close. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.close(fd).then(() => {
  console.info("close file succeed");
}).catch((err: BusinessError) => {
  console.error("close file failed with error:" + err);
});
```

#### fileio.close7+

close(fd: number, callback: AsyncCallback<void>): void

Closes a file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.close](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioclose-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to close. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file is closed asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.close(fd, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.closeSync

closeSync(fd: number): void

Closes a file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.closeSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioclosesync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to close. |

**Example**

```
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.closeSync(fd);
```

#### fileio.copyFile

copyFile(src: string|number, dest: string|number, mode?: number): Promise<void>

Copies a file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.copyFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiocopyfile) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| src | string\|number | Yes | Path or file descriptor of the source file to copy. |
| dest | string\|number | Yes | Path or file descriptor of the destination file. |
| mode | number | No | Option for overwriting the destination file. The default value is **0**, which is the only value supported. **0**: Overwrite the file with the same name completely and truncate the part that is not overwritten. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let srcPath = pathDir + "srcDir/test.txt";
let dstPath = pathDir + "dstDir/test.txt";
fileio.copyFile(srcPath, dstPath).then(() => {
  console.info("copyFile succeed");
}).catch((err: BusinessError) => {
  console.error("copyFile failed with error:" + err);
});
```

#### fileio.copyFile

copyFile(src: string|number, dest: string|number, mode: number, callback: AsyncCallback<void>): void

Copies a file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.copyFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiocopyfile-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| src | string\|number | Yes | Path or file descriptor of the source file to copy. |
| dest | string\|number | Yes | Path or file descriptor of the destination file. |
| mode | number | No | Option for overwriting the destination file. The default value is **0**, which is the only value supported. **0**: Overwrite the file with the same name completely and truncate the part that is not overwritten. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file is copied asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let srcPath = pathDir + "srcDir/test.txt";
let dstPath = pathDir + "dstDir/test.txt";
fileio.copyFile(srcPath, dstPath, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.copyFileSync

copyFileSync(src: string|number, dest: string|number, mode?: number): void

Copies a file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.copyFileSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiocopyfilesync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| src | string\|number | Yes | Path or file descriptor of the source file to copy. |
| dest | string\|number | Yes | Path or file descriptor of the destination file. |
| mode | number | No | Option for overwriting the destination file. The default value is **0**, which is the only value supported. **0**: Overwrite the file with the same name completely and truncate the part that is not overwritten. |

**Example**

```
let srcPath = pathDir + "srcDir/test.txt";
let dstPath = pathDir + "dstDir/test.txt";
fileio.copyFileSync(srcPath, dstPath);
```

#### fileio.mkdir

mkdir(path: string, mode?: number): Promise<void>

Creates a directory. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.mkdir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiomkdir) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the directory. |
| mode | number | No | Permission on the directory to create. You can specify multiple permissions, separated using a bitwise OR operator (\|). The default value is **0o775**. - **0o775**: The owner has the read, write, and execute permissions, and other users have the read and execute permissions. - **0o700**: The owner has the read, write, and execute permissions. - **0o400**: The owner has the read permission. - **0o200**: The owner has the write permission. - **0o100**: The owner has the execute permission. - **0o070**: The user group has the read, write, and execute permissions. - **0o040**: The user group has the read permission. - **0o020**: The user group has the write permission. - **0o010**: The user group has the execute permission. - **0o007**: Other users have the read, write, and execute permissions. - **0o004**: Other users have the read permission. - **0o002**: Other users have the write permission. - **0o001**: Other users have the execute permission. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let dirPath = pathDir + '/testDir';
fileio.mkdir(dirPath).then(() => {
  console.info("mkdir succeed");
}).catch((error: BusinessError) => {
  console.error("mkdir failed with error:" + error);
});
```

#### fileio.mkdir

mkdir(path: string, mode: number, callback: AsyncCallback<void>): void

Creates a directory. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.mkdir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiomkdir-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the directory. |
| mode | number | No | Permission on the directory to create. You can specify multiple permissions, separated using a bitwise OR operator (\|). The default value is **0o775**. - **0o775**: The owner has the read, write, and execute permissions, and other users have the read and execute permissions. - **0o700**: The owner has the read, write, and execute permissions. - **0o400**: The owner has the read permission. - **0o200**: The owner has the write permission. - **0o100**: The owner has the execute permission. - **0o070**: The user group has the read, write, and execute permissions. - **0o040**: The user group has the read permission. - **0o020**: The user group has the write permission. - **0o010**: The user group has the execute permission. - **0o007**: Other users have the read, write, and execute permissions. - **0o004**: Other users have the read permission. - **0o002**: Other users have the write permission. - **0o001**: Other users have the execute permission. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the directory is created asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let dirPath = pathDir + '/testDir';
fileio.mkdir(dirPath, (err: BusinessError) => {
  console.info("mkdir succeed");
});
```

#### fileio.mkdirSync

mkdirSync(path: string, mode?: number): void

Creates a directory. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.mkdirSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiomkdirsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the directory. |
| mode | number | No | Permission on the directory to create. You can specify multiple permissions, separated using a bitwise OR operator (\|). The default value is **0o775**. - **0o775**: The owner has the read, write, and execute permissions, and other users have the read and execute permissions. - **0o700**: The owner has the read, write, and execute permissions. - **0o400**: The owner has the read permission. - **0o200**: The owner has the write permission. - **0o100**: The owner has the execute permission. - **0o070**: The user group has the read, write, and execute permissions. - **0o040**: The user group has the read permission. - **0o020**: The user group has the write permission. - **0o010**: The user group has the execute permission. - **0o007**: Other users have the read, write, and execute permissions. - **0o004**: Other users have the read permission. - **0o002**: Other users have the write permission. - **0o001**: Other users have the execute permission. |

**Example**

```
let dirPath = pathDir + '/testDir';
fileio.mkdirSync(dirPath);
```

#### fileio.open7+

open(path: string, flags?: number, mode?: number): Promise<number>

Opens a file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.open](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioopen) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| flags | number | No | Option for opening the file. You must specify one of the following options. By default, the file is opened in read-only mode. - **0o0**: Open the file in read-only mode. - **0o1**: Open the file in write-only mode. - **0o2**: Open the file in read/write mode. In addition, you can specify the following options, separated using a bitwise OR operator (\|). By default, no additional option is specified. - **0o100**: If the file does not exist, create it. If you use this option, you must also specify **mode**. - **0o200**: If **0o100** is added and the file already exists, throw an exception. - **0o1000**: If the file exists and is opened in write mode, truncate the file length to 0. - **0o2000**: Open the file in append mode. New data will be appended to the file (added to the end of the file). - **0o4000**: If **path** points to a named pipe (also known as a FIFO), block special file, or character special file, perform non-blocking operations on the open file and in subsequent I/Os. - **0o200000**: If **path** does not point to a directory, throw an exception. - **0o400000**: If **path** points to a symbolic link, throw an exception. - **0o4010000**: Open the file in synchronous I/O mode. |
| mode | number | No | Permissions on the file. You can specify multiple permissions, separated using a bitwise OR operator (\|). The default value is **0o660**. - **0o660**: The owner and user group have the read and write permissions. - **0o700**: The owner has the read, write, and execute permissions. - **0o400**: The owner has the read permission. - **0o200**: The owner has the write permission. - **0o100**: The owner has the execute permission. - **0o070**: The user group has the read, write, and execute permissions. - **0o040**: The user group has the read permission. - **0o020**: The user group has the write permission. - **0o010**: The user group has the execute permission. - **0o007**: Other users have the read, write, and execute permissions. - **0o004**: Other users have the read permission. - **0o002**: Other users have the write permission. - **0o001**: Other users have the execute permission. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<number> | Promise that returns the file descriptor of the file opened. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.open(filePath, 0o1, 0o0200).then((number: number) => {
  console.info("open file succeed");
}).catch((err: BusinessError) => {
  console.error("open file failed with error:" + err);
});
```

#### fileio.open7+

open(path: string, flags: number, mode: number, callback: AsyncCallback<number>): void

Opens a file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.open](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioopen-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| flags | number | No | Option for opening the file. You must specify one of the following options. By default, the file is opened in read-only mode. - **0o0**: Open the file in read-only mode. - **0o1**: Open the file in write-only mode. - **0o2**: Open the file in read/write mode. In addition, you can specify the following options, separated using a bitwise OR operator (\|). By default, no additional option is specified. - **0o100**: If the file does not exist, create it. If you use this option, you must also specify **mode**. - **0o200**: If **0o100** is added and the file already exists, throw an exception. - **0o1000**: If the file exists and is opened in write mode, truncate the file length to 0. - **0o2000**: Open the file in append mode. New data will be appended to the file (added to the end of the file). - **0o4000**: If **path** points to a named pipe (also known as a FIFO), block special file, or character special file, perform non-blocking operations on the open file and in subsequent I/Os. - **0o200000**: If **path** does not point to a directory, throw an exception. - **0o400000**: If **path** points to a symbolic link, throw an exception. - **0o4010000**: Open the file in synchronous I/O mode. |
| mode | number | No | Permissions on the file. You can specify multiple permissions, separated using a bitwise OR operator (\|). The default value is **0o660**. - **0o660**: The owner and user group have the read and write permissions. - **0o700**: The owner has the read, write, and execute permissions. - **0o400**: The owner has the read permission. - **0o200**: The owner has the write permission. - **0o100**: The owner has the execute permission. - **0o070**: The user group has the read, write, and execute permissions. - **0o040**: The user group has the read permission. - **0o020**: The user group has the write permission. - **0o010**: The user group has the execute permission. - **0o007**: Other users have the read, write, and execute permissions. - **0o004**: Other users have the read permission. - **0o002**: Other users have the write permission. - **0o001**: Other users have the execute permission. |
| callback | AsyncCallback<number> | Yes | Callback invoked when the file is opened asynchronously, which is used to return the file descriptor. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.open(filePath, 0, (err: BusinessError, fd: number) => {
  // Do something.
});
```

#### fileio.openSync

openSync(path: string, flags?: number, mode?: number): number

Opens a file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.openSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioopensync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| flags | number | No | Option for opening the file. You must specify one of the following options. By default, the file is opened in read-only mode. - **0o0**: Open the file in read-only mode. - **0o1**: Open the file in write-only mode. - **0o2**: Open the file in read/write mode. In addition, you can specify the following options, separated using a bitwise OR operator (\|). By default, no additional option is specified. - **0o100**: If the file does not exist, create it. If you use this option, you must also specify **mode**. - **0o200**: If **0o100** is added and the file already exists, throw an exception. - **0o1000**: If the file exists and is opened in write mode, truncate the file length to 0. - **0o2000**: Open the file in append mode. New data will be appended to the file (added to the end of the file). - **0o4000**: If **path** points to a named pipe (also known as a FIFO), block special file, or character special file, perform non-blocking operations on the open file and in subsequent I/Os. - **0o200000**: If **path** does not point to a directory, throw an exception. - **0o400000**: If **path** points to a symbolic link, throw an exception. - **0o4010000**: Open the file in synchronous I/O mode. |
| mode | number | No | Permissions on the file. You can specify multiple permissions, separated using a bitwise OR operator (\|). The default value is **0o660**. - **0o660**: The owner and user group have the read and write permissions. - **0o640**: The owner has the read and write permissions, and the user group has the read permission. - **0o700**: The owner has the read, write, and execute permissions. - **0o400**: The owner has the read permission. - **0o200**: The owner has the write permission. - **0o100**: The owner has the execute permission. - **0o070**: The user group has the read, write, and execute permissions. - **0o040**: The user group has the read permission. - **0o020**: The user group has the write permission. - **0o010**: The user group has the execute permission. - **0o007**: Other users have the read, write, and execute permissions. - **0o004**: Other users have the read permission. - **0o002**: Other users have the write permission. - **0o001**: Other users have the execute permission. The file permissions on newly created files are affected by umask, which is set as the process starts. Currently, the modification of umask is not open. |

**Return value**

| Type | Description |
| --- | --- |
| number | File descriptor of the file opened. |

#### fileio.read

read(fd: number, buffer: ArrayBuffer, options?: { offset?: number; length?: number; position?: number; }): Promise<ReadOut>

Reads data from a file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.read](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioread) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to read. |
| buffer | ArrayBuffer | Yes | Buffer used to store the file data read. |
| options | Object | No | The options are as follows: - **offset** (number): position to store the data read in the buffer relative to the start address of the buffer, in bytes. This parameter is optional. The default value is **0**. - **length** (number): length of the data to read. This parameter is optional. The default value is the buffer length minus the offset, in bytes. - **position** (number): position of the data to read in the file. This parameter is optional. By default, data is read from the current position, in bytes. Constraints: offset + length <= Buffer size |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[ReadOut](#readout)> | Promise that returns the data read. |

#### fileio.read

read(fd: number, buffer: ArrayBuffer, options: { offset?: number; length?: number; position?: number; }, callback: AsyncCallback<ReadOut>): void

Reads data from a file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.read](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioread-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to read. |
| buffer | ArrayBuffer | Yes | Buffer used to store the file data read. |
| options | Object | No | The options are as follows: - **offset** (number): byte offset from the start of the buffer where the read data is stored. This parameter is optional. The default value is **0**. - **length** (number): length of the data to read, in bytes. This parameter is optional. The default value is the buffer length minus the offset. - **position** (number): position in the file to read from, in bytes. This parameter is optional. By default, data is read from the current position. Constraints: offset + length <= Buffer size |
| callback | AsyncCallback<[ReadOut](#readout)> | Yes | Callback invoked when the data is read asynchronously. |

#### fileio.readSync

readSync(fd: number, buffer: ArrayBuffer, options?: { offset?: number; length?: number; position?: number; }): number

Reads data from a file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.readSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioreadsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to read. |
| buffer | ArrayBuffer | Yes | Buffer used to store the file data read. |
| options | Object | No | The options are as follows: - **offset** (number): position to store the data read in the buffer relative to the start address of the buffer, in bytes. This parameter is optional. The default value is **0**. - **length** (number): length of the data to read. This parameter is optional. The default value is the buffer length minus the offset, in bytes. - **position** (number): position of the data to read in the file. This parameter is optional. By default, data is read from the current position, in bytes. Constraints: offset + length <= Buffer size |

**Return value**

| Type | Description |
| --- | --- |
| number | Length of the data read, in bytes. |

**Example**

```
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath, 0o2);
let buf = new ArrayBuffer(4096);
let num = fileio.readSync(fd, buf);
```

#### fileio.rmdir7+

rmdir(path: string): Promise<void>

Removes a directory. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.rmdir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiormdir) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the directory. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let dirPath = pathDir + '/testDir';
fileio.rmdir(dirPath).then(() => {
  console.info("rmdir succeed");
}).catch((err: BusinessError) => {
  console.error("rmdir failed with error:" + err);
});
```

#### fileio.rmdir7+

rmdir(path: string, callback: AsyncCallback<void>): void

Removes a directory. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.rmdir](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiormdir-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the directory. |
| callback | AsyncCallback<void> | Yes | Callback invoked when a directory is removed asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let dirPath = pathDir + '/testDir';
fileio.rmdir(dirPath, (err: BusinessError) => {
  // Do something.
  console.info("rmdir succeed");
});
```

#### fileio.rmdirSync7+

rmdirSync(path: string): void

Removes a directory. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.rmdirSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiormdirsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the directory. |

**Example**

```
let dirPath = pathDir + '/testDir';
fileio.rmdirSync(dirPath);
```

#### fileio.unlink

unlink(path: string): Promise<void>

Removes a file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.unlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiounlink) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.unlink(filePath).then(() => {
  console.info("remove file succeed");
}).catch((error: BusinessError) => {
  console.error("remove file failed with error:" + error);
});
```

#### fileio.unlink

unlink(path: string, callback: AsyncCallback<void>): void

Removes a file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.unlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiounlink-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file is removed asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.unlink(filePath, (err: BusinessError) => {
  console.info("remove file succeed");
});
```

#### fileio.unlinkSync

unlinkSync(path: string): void

Removes a file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.unlinkSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiounlinksync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |

**Example**

```
let filePath = pathDir + "/test.txt";
fileio.unlinkSync(filePath);
```

#### fileio.write

write(fd: number, buffer: ArrayBuffer|string, options?: { offset?: number; length?: number; position?: number; encoding?: string; }): Promise<number>

Writes data into a file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.write](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiowrite) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to write. |
| buffer | ArrayBuffer\|string | Yes | Data to write. It can be a string or data from a buffer. |
| options | Object | No | The options are as follows: - **offset** (number): offset of the write position relative to the start address of the data, in bytes. This parameter is optional. The default value is **0**. - **length** (number): length of the data to write, in bytes. This parameter is optional. The default value is the buffer length minus the offset. - **position** (number): start position to write the data into the file, in bytes. This parameter is optional. By default, data is written from the current position. - **encoding** (string): format of the data to be encoded when the data is a string. The default value is **'utf-8'**, which is the only value supported. Constraints: offset + length <= Buffer size |

**Return value**

| Type | Description |
| --- | --- |
| Promise<number> | Promise that returns the length of the data written, in bytes. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath, 0o100 | 0o2, 0o666);
fileio.write(fd, "hello, world").then((number: number) => {
  console.info("write data to file succeed and size is:" + number);
}).catch((err: BusinessError) => {
  console.error("write data to file failed with error:" + err);
});
```

#### fileio.write

write(fd: number, buffer: ArrayBuffer|string, options: { offset?: number; length?: number; position?: number; encoding?: string; }, callback: AsyncCallback<number>): void

Writes data to a file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.write](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiowrite-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to write. |
| buffer | ArrayBuffer\|string | Yes | Data to write. It can be a string or data from a buffer. |
| options | Object | No | The options are as follows: - **offset** (number): offset of the write position relative to the start address of the data, in bytes. This parameter is optional. The default value is **0**. - **length** (number): length of the data to write, in bytes. This parameter is optional. The default value is the buffer length minus the offset. - **position** (number): start position to write the data into the file, in bytes. This parameter is optional. By default, data is written from the current position. - **encoding** (string): format of the data to be encoded when the data is a string. The default value is **'utf-8'**, which is the only value supported. Constraints: offset + length <= Buffer size |
| callback | AsyncCallback<number> | Yes | Callback invoked when the data is written asynchronously. return the length of the data written, in bytes. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath, 0o100 | 0o2, 0o666);
fileio.write(fd, "hello, world", (err: BusinessError, bytesWritten: number) => {
  if (bytesWritten) {
    console.info("write data to file succeed and size is:" + bytesWritten);
  }
});
```

#### fileio.writeSync

writeSync(fd: number, buffer: ArrayBuffer|string, options?: { offset?: number; length?: number; position?: number; encoding?: string; }): number

Writes data to a file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.writeSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiowritesync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to write. |
| buffer | ArrayBuffer\|string | Yes | Data to write. It can be a string or data from a buffer. |
| options | Object | No | The options are as follows: - **offset** (number): offset of the write position relative to the start address of the data, in bytes. This parameter is optional. The default value is **0**. - **length** (number): length of the data to write, in bytes. This parameter is optional. The default value is the buffer length minus the offset. - **position** (number): start position to write the data into the file, in bytes. This parameter is optional. By default, data is written from the current position. - **encoding** (string): format of the data to be encoded when the data is a string. The default value is **'utf-8'**, which is the only value supported. Constraints: offset + length <= Buffer size |

**Return value**

| Type | Description |
| --- | --- |
| number | Length of the data written in the file, in bytes. |

**Example**

```
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath, 0o100 | 0o2, 0o666);
let num = fileio.writeSync(fd, "hello, world");
```

#### fileio.hash

hash(path: string, algorithm: string): Promise<string>

Calculates the hash value of a file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [hash.hash](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-hash#hashhash) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| algorithm | string | Yes | Algorithm used to calculate the hash value. The value can be **md5**, **sha1**, or **sha256**. **sha256** is recommended for security purposes. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<string> | Promise that returns the hash value. The hash value is a hexadecimal string consisting of digits and uppercase letters. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.hash(filePath, "sha256").then((str: string) => {
  console.info("calculate file hash succeed:" + str);
}).catch((err: BusinessError) => {
  console.error("calculate file hash failed with error:" + err);
});
```

#### fileio.hash

hash(path: string, algorithm: string, callback: AsyncCallback<string>): void

Calculates the hash value of a file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [hash.hash](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-hash#hashhash-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| algorithm | string | Yes | Algorithm used to calculate the hash value. The value can be **md5**, **sha1**, or **sha256**. **sha256** is recommended for security purposes. |
| callback | AsyncCallback<string> | Yes | Callback used to return the hash value obtained. The hash value is a hexadecimal string consisting of digits and uppercase letters. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.hash(filePath, "sha256", (err: BusinessError, hashStr: string) => {
  if (hashStr) {
    console.info("calculate file hash succeed:" + hashStr);
  }
});
```

#### fileio.chmod7+

chmod(path: string, mode: number): Promise<void>

Changes file permissions. This API uses a promise to return the result.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| mode | number | Yes | Permissions on the file. You can specify multiple permissions, separated using a bitwise OR operator (\|). - **0o700**: The owner has the read, write, and execute permissions. - **0o400**: The owner has the read permission. - **0o200**: The owner has the write permission. - **0o100**: The owner has the execute permission. - **0o070**: The user group has the read, write, and execute permissions. - **0o040**: The user group has the read permission. - **0o020**: The user group has the write permission. - **0o010**: The user group has the execute permission. - **0o007**: Other users have the read, write, and execute permissions. - **0o004**: Other users have the read permission. - **0o002**: Other users have the write permission. - **0o001**: Other users have the execute permission. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.chmod(filePath, 0o700).then(() => {
  console.info("chmod succeed");
}).catch((err: BusinessError) => {
  console.error("chmod failed with error:" + err);
});
```

#### fileio.chmod7+

chmod(path: string, mode: number, callback: AsyncCallback<void>): void

Changes file permissions. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| mode | number | Yes | Permissions on the file. You can specify multiple permissions, separated using a bitwise OR operator (\|). - **0o700**: The owner has the read, write, and execute permissions. - **0o400**: The owner has the read permission. - **0o200**: The owner has the write permission. - **0o100**: The owner has the execute permission. - **0o070**: The user group has the read, write, and execute permissions. - **0o040**: The user group has the read permission. - **0o020**: The user group has the write permission. - **0o010**: The user group has the execute permission. - **0o007**: Other users have the read, write, and execute permissions. - **0o004**: Other users have the read permission. - **0o002**: Other users have the write permission. - **0o001**: Other users have the execute permission. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file permissions are changed asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.chmod(filePath, 0o700, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.chmodSync7+

chmodSync(path: string, mode: number): void

Changes file permissions. This API returns the result synchronously.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| mode | number | Yes | Permissions on the file. You can specify multiple permissions, separated using a bitwise OR operator (\|). - **0o700**: The owner has the read, write, and execute permissions. - **0o400**: The owner has the read permission. - **0o200**: The owner has the write permission. - **0o100**: The owner has the execute permission. - **0o070**: The user group has the read, write, and execute permissions. - **0o040**: The user group has the read permission. - **0o020**: The user group has the write permission. - **0o010**: The user group has the execute permission. - **0o007**: Other users have the read, write, and execute permissions. - **0o004**: Other users have the read permission. - **0o002**: Other users have the write permission. - **0o001**: Other users have the execute permission. |

**Example**

```
let filePath = pathDir + "/test.txt";
fileio.chmodSync(filePath, 0o700);
```

#### fileio.fstat7+

fstat(fd: number): Promise<Stat>

Obtains file status based on the file descriptor. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.stat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiostat) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file whose status is to be obtained. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Stat](#stat)> | Promise that returns the detailed file status obtained. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.fstat(fd).then((stat: fileio.Stat) => {
  console.info("fstat succeed, the size of file is " + stat.size);
}).catch((err: BusinessError) => {
  console.error("fstat failed with error:" + err);
});
```

#### fileio.fstat7+

fstat(fd: number, callback: AsyncCallback<Stat>): void

Obtains file status based on the file descriptor. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.stat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiostat-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file whose status is to be obtained. |
| callback | AsyncCallback<[Stat](#stat)> | Yes | Callback used to return the file status obtained. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.fstat(fd, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.fstatSync7+

fstatSync(fd: number): Stat

Obtains file status based on the file descriptor. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.statSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiostatsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file whose status is to be obtained. |

**Return value**

| Type | Description |
| --- | --- |
| [Stat](#stat) | Detailed file status obtained. |

**Example**

```
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
let stat = fileio.fstatSync(fd);
```

#### fileio.ftruncate7+

ftruncate(fd: number, len?: number): Promise<void>

Truncates a file based on the file descriptor. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.truncate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiotruncate) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to truncate. |
| len | number | No | File length after truncation, in bytes. The default value is **0**. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.ftruncate(fd, 5).then(() => {
  console.info("truncate file succeed");
}).catch((err: BusinessError) => {
  console.error("truncate file failed with error:" + err);
});
```

#### fileio.ftruncate7+

ftruncate(fd: number, len?: number, callback: AsyncCallback<void>): void

Truncates a file based on the file descriptor. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.truncate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiotruncate-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to truncate. |
| len | number | No | File length after truncation, in bytes. The default value is **0**. |
| callback | AsyncCallback<void> | Yes | Callback that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
let len = 5;
fileio.ftruncate(fd, 5, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.ftruncateSync7+

ftruncateSync(fd: number, len?: number): void

Truncates a file based on the file descriptor. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.truncateSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiotruncatesync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to truncate. |
| len | number | No | File length after truncation, in bytes. The default value is **0**. |

**Example**

```
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
let len = 5;
fileio.ftruncateSync(fd, len);
```

#### fileio.truncate7+

truncate(path: string, len?: number): Promise<void>

Truncates a file based on the file path. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.truncate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiotruncate) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file to truncate. |
| len | number | No | File length after truncation, in bytes. The default value is **0**. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let len = 5;
fileio.truncate(filePath, len).then(() => {
  console.info("truncate file succeed");
}).catch((err: BusinessError) => {
  console.error("truncate file failed with error:" + err);
});
```

#### fileio.truncate7+

truncate(path: string, len?: number, callback: AsyncCallback<void>): void

Truncates a file based on the file path. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.truncate](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiotruncate-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file to truncate. |
| len | number | No | File length after truncation, in bytes. The default value is **0**. |
| callback | AsyncCallback<void> | Yes | Callback that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let len = 5;
fileio.truncate(filePath, len, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.truncateSync7+

truncateSync(path: string, len?: number): void

Truncates a file based on the file path. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.truncateSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiotruncatesync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file to truncate. |
| len | number | No | File length after truncation, in bytes. The default value is **0**. |

**Example**

```
let filePath = pathDir + "/test.txt";
let len = 5;
fileio.truncateSync(filePath, len);
```

#### fileio.readText7+

readText(filePath: string, options?: { position?: number; length?: number; encoding?: string; }): Promise<string>

Reads the text content of a file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.readText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioreadtext) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filePath | string | Yes | Application sandbox path of the file to read. |
| options | Object | No | The options are as follows: - **position** (number): position of the data to read in the file, in bytes. This parameter is optional. By default, data is read from the current position. - **length** (number): length of the data to read, in bytes. This parameter is optional. The default value is the buffer length minus the offset. - **encoding** (string): format of the data to be encoded. It is valid only when the data is of the string type. The default value is **'utf-8'**, which is the only value supported. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<string> | Promise that returns the file content read. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.readText(filePath).then((str: string) => {
  console.info("readText succeed:" + str);
}).catch((err: BusinessError) => {
  console.error("readText failed with error:" + err);
});
```

#### fileio.readText7+

readText(filePath: string, options: { position?: number; length?: number; encoding?: string; }, callback: AsyncCallback<string>): void

Reads the text content of a file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.readText](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioreadtext-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filePath | string | Yes | Application sandbox path of the file to read. |
| options | Object | No | The options are as follows: - **position** (number): position of the data to read in the file, in bytes. This parameter is optional. By default, data is read from the current position. - **length** (number): length of the data to read, in bytes. This parameter is optional. The default value is the buffer length minus the offset. - **encoding**: format of the data to be encoded. The default value is **'utf-8'**, which is the only value supported. |
| callback | AsyncCallback<string> | Yes | Callback used to return the file content read. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
class Option {
  length: number = 4096;
  position: number = 0;
  encoding: string = 'utf-8';
}
let option = new Option();
option.position = 1;
option.encoding = 'utf-8';
fileio.readText(filePath, option, (err: BusinessError, str: string) => {
  // Do something.
});
```

#### fileio.readTextSync7+

readTextSync(filePath: string, options?: { position?: number; length?: number; encoding?: string; }): string

Reads the text content of a file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.readTextSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileioreadtextsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filePath | string | Yes | Application sandbox path of the file to read. |
| options | Object | No | The options are as follows: - **position** (number): position of the data to read in the file, in bytes. This parameter is optional. By default, data is read from the current position. - **length** (number): length of the data to read, in bytes. This parameter is optional. The default value is the buffer length minus the offset. - **encoding** (string): format of the data to be encoded. It is valid only when the data is of the string type. The default value is **'utf-8'**, which is the only value supported. |

**Return value**

| Type | Description |
| --- | --- |
| string | File content read. |

**Example**

```
let filePath = pathDir + "/test.txt";
class Option {
  length: number = 4096;
  position: number = 0;
  encoding: string = 'utf-8';
}
let option = new Option();
option.position = 1;
option.length = 3;
let str = fileio.readTextSync(filePath, option);
```

#### fileio.lstat7+

lstat(path: string): Promise<Stat>

Obtains information about a symbolic link that is used to refer to a file or directory. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.lstat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolstat) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the target file. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Stat](#stat)> | Promise object, which returns the file object, indicating the detailed information about the file. For details, see stat. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.lstat(filePath).then((stat: fileio.Stat) => {
  console.info("get link status succeed, the size of file is" + stat.size);
}).catch((err: BusinessError) => {
  console.error("get link status failed with error:" + err);
});
```

#### fileio.lstat7+

lstat(path: string, callback: AsyncCallback<Stat>): void

Obtains information about a symbolic link that is used to refer to a file or directory. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.lstat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolstat-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the target file. |
| callback | AsyncCallback<[Stat](#stat)> | Yes | Callback used to return the symbolic link information obtained. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.lstat(filePath, (err: BusinessError, stat: fileio.Stat) => {
  // Do something.
});
```

#### fileio.lstatSync7+

lstatSync(path: string): Stat

Obtains information about a symbolic link that is used to refer to a file or directory. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.lstatSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolstatsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the target file. |

**Return value**

| Type | Description |
| --- | --- |
| [Stat](#stat) | File information obtained. |

**Example**

```
let filePath = pathDir + "/test.txt";
let stat = fileio.lstatSync(filePath);
```

#### fileio.rename7+

rename(oldPath: string, newPath: string): Promise<void>

Renames a file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.rename](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiorename) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| oldPath | string | Yes | Application sandbox path of the file to rename. |
| newPath | string | Yes | Application sandbox path of the file renamed. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let srcFile = pathDir + "/test.txt";
let dstFile = pathDir + '/new.txt';
fileio.rename(srcFile, dstFile).then(() => {
  console.info("rename succeed");
}).catch((err: BusinessError) => {
  console.error("rename failed with error:" + err);
});
```

#### fileio.rename7+

rename(oldPath: string, newPath: string, callback: AsyncCallback<void>): void

Renames a file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.rename](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiorename-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| oldPath | string | Yes | Application sandbox path of the file to rename. |
| newPath | string | Yes | Application sandbox path of the file renamed. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file is asynchronously renamed. |

**Example**

```
import { BusinessError } from '@ohos.base';
let srcFile = pathDir + "/test.txt";
let dstFile = pathDir + '/new.txt';
fileio.rename(srcFile, dstFile, (err: BusinessError) => {
});
```

#### fileio.renameSync7+

renameSync(oldPath: string, newPath: string): void

Renames a file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.renameSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiorenamesync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| oldPath | string | Yes | Application sandbox path of the file to rename. |
| newPath | string | Yes | Application sandbox path of the file renamed. |

**Example**

```
let srcFile = pathDir + "/test.txt";
let dstFile = pathDir + '/new.txt';
fileio.renameSync(srcFile, dstFile);
```

#### fileio.fsync7+

fsync(fd: number): Promise<void>

Synchronizes a file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.fsync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiofsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to synchronize. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.fsync(fd).then(() => {
  console.info("sync data succeed");
}).catch((err: BusinessError) => {
  console.error("sync data failed with error:" + err);
});
```

#### fileio.fsync7+

fsync(fd: number, callback: AsyncCallback<void>): void

Synchronizes a file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.fsync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiofsync-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to synchronize. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file is synchronized in asynchronous mode. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.fsync(fd, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.fsyncSync7+

fsyncSync(fd: number): void

Synchronizes a file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.fsyncSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiofsyncsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to synchronize. |

**Example**

```
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.fsyncSync(fd);
```

#### fileio.fdatasync7+

fdatasync(fd: number): Promise<void>

Synchronizes the data of a file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.fdatasync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiofdatasync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to synchronize. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.fdatasync(fd).then(() => {
  console.info("sync data succeed");
}).catch((err: BusinessError) => {
  console.error("sync data failed with error:" + err);
});
```

#### fileio.fdatasync7+

fdatasync(fd: number, callback: AsyncCallback<void>): void

Synchronizes the data of a file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.fdatasync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiofdatasync-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to synchronize. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file data is synchronized in asynchronous mode. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.fdatasync (fd, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.fdatasyncSync7+

fdatasyncSync(fd: number): void

Synchronizes the data of a file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.fdatasyncSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiofdatasyncsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the file to synchronize. |

**Example**

```
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
let stat = fileio.fdatasyncSync(fd);
```

#### fileio.symlink7+

symlink(target: string, srcPath: string): Promise<void>

Creates a symbolic link based on the file path. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.symlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiosymlink) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| target | string | Yes | Application sandbox path of the target file. |
| srcPath | string | Yes | Application sandbox path of the symbolic link. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let srcFile = pathDir + "/test.txt";
let dstFile = pathDir + '/test';
fileio.symlink(srcFile, dstFile).then(() => {
  console.info("symlink succeed");
}).catch((err: BusinessError) => {
  console.error("symlink failed with error:" + err);
});
```

#### fileio.symlink7+

symlink(target: string, srcPath: string, callback: AsyncCallback<void>): void

Creates a symbolic link based on the file path. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.symlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiosymlink-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| target | string | Yes | Application sandbox path of the target file. |
| srcPath | string | Yes | Application sandbox path of the symbolic link. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the symbolic link is created asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let srcFile = pathDir + "/test.txt";
let dstFile = pathDir + '/test';
fileio.symlink(srcFile, dstFile, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.symlinkSync7+

symlinkSync(target: string, srcPath: string): void

Creates a symbolic link based on the file path. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.symlinkSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiosymlinksync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| target | string | Yes | Application sandbox path of the target file. |
| srcPath | string | Yes | Application sandbox path of the symbolic link. |

**Example**

```
let srcFile = pathDir + "/test.txt";
let dstFile = pathDir + '/test';
fileio.symlinkSync(srcFile, dstFile);
```

#### fileio.chown7+

chown(path: string, uid: number, gid: number): Promise<void>

Changes the file owner based on the file path. This API uses a promise to return the result.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| uid | number | Yes | New user ID (UID). |
| gid | number | Yes | New group ID (GID). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let stat = fileio.statSync(filePath);
fileio.chown(filePath, stat.uid, stat.gid).then(() => {
  console.info("chown succeed");
}).catch((err: BusinessError) => {
  console.error("chown failed with error:" + err);
});
```

#### fileio.chown7+

chown(path: string, uid: number, gid: number, callback: AsyncCallback<void>): void

Changes the file owner based on the file path. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| uid | number | Yes | New UID. |
| gid | number | Yes | New GID. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file owner is changed asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let stat = fileio.statSync(filePath)
fileio.chown(filePath, stat.uid, stat.gid, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.chownSync7+

chownSync(path: string, uid: number, gid: number): void

Changes the file owner based on its path. This API returns the result synchronously.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| uid | number | Yes | New UID. |
| gid | number | Yes | New GID. |

**Example**

```
let filePath = pathDir + "/test.txt";
let stat = fileio.statSync(filePath)
fileio.chownSync(filePath, stat.uid, stat.gid);
```

#### fileio.mkdtemp7+

mkdtemp(prefix: string): Promise<string>

Creates a temporary directory. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.mkdtemp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiomkdtemp) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| prefix | string | Yes | String to be replaced with six randomly generated characters to create a unique temporary directory. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<string> | Promise that returns the directory created. |

**Example**

```
import { BusinessError } from '@ohos.base';
fileio.mkdtemp(pathDir + "/XXXXXX").then((pathDir: string) => {
  console.info("mkdtemp succeed:" + pathDir);
}).catch((err: BusinessError) => {
  console.error("mkdtemp failed with error:" + err);
});
```

#### fileio.mkdtemp7+

mkdtemp(prefix: string, callback: AsyncCallback<string>): void

Creates a temporary directory. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.mkdtemp](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiomkdtemp-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| prefix | string | Yes | String to be replaced with six randomly generated characters to create a unique temporary directory. |
| callback | AsyncCallback<string> | Yes | Callback invoked when a temporary directory is created asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
fileio.mkdtemp(pathDir + "/XXXXXX", (err: BusinessError, res: string) => {
  // Do something.
});
```

#### fileio.mkdtempSync7+

mkdtempSync(prefix: string): string

Creates a temporary directory. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.mkdtempSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiomkdtempsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| prefix | string | Yes | String to be replaced with six randomly generated characters to create a unique temporary directory. |

**Return value**

| Type | Description |
| --- | --- |
| string | Unique directory generated. |

**Example**

```
let res = fileio.mkdtempSync(pathDir + "/XXXXXX");
```

#### fileio.fchmod7+

fchmod(fd: number, mode: number): Promise<void>

Changes file permissions based on the file descriptor. This API uses a promise to return the result.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the target file. |
| mode | number | Yes | Permissions on the file. You can specify multiple permissions, separated using a bitwise OR operator (\|). - **0o700**: The owner has the read, write, and execute permissions. - **0o400**: The owner has the read permission. - **0o200**: The owner has the write permission. - **0o100**: The owner has the execute permission. - **0o070**: The user group has the read, write, and execute permissions. - **0o040**: The user group has the read permission. - **0o020**: The user group has the write permission. - **0o010**: The user group has the execute permission. - **0o007**: Other users have the read, write, and execute permissions. - **0o004**: Other users have the read permission. - **0o002**: Other users have the write permission. - **0o001**: Other users have the execute permission. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
let mode: number = 0o700;
fileio.fchmod(fd, mode).then(() => {
  console.info("chmod succeed");
}).catch((err: BusinessError) => {
  console.error("chmod failed with error:" + err);
});
```

#### fileio.fchmod7+

fchmod(fd: number, mode: number, callback: AsyncCallback<void>): void

Changes file permissions based on the file descriptor. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the target file. |
| mode | number | Yes | Permissions on the file. You can specify multiple permissions, separated using a bitwise OR operator (\|). - **0o700**: The owner has the read, write, and execute permissions. - **0o400**: The owner has the read permission. - **0o200**: The owner has the write permission. - **0o100**: The owner has the execute permission. - **0o070**: The user group has the read, write, and execute permissions. - **0o040**: The user group has the read permission. - **0o020**: The user group has the write permission. - **0o010**: The user group has the execute permission. - **0o007**: Other users have the read, write, and execute permissions. - **0o004**: Other users have the read permission. - **0o002**: Other users have the write permission. - **0o001**: Other users have the execute permission. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file permissions are changed asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
let mode: number = 0o700;
fileio.fchmod(fd, mode, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.fchmodSync7+

fchmodSync(fd: number, mode: number): void

Changes the file permissions based on the file descriptor. This API returns the result synchronously.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the target file. |
| mode | number | Yes | Permissions on the file. You can specify multiple permissions, separated using a bitwise OR operator (\|). - **0o700**: The owner has the read, write, and execute permissions. - **0o400**: The owner has the read permission. - **0o200**: The owner has the write permission. - **0o100**: The owner has the execute permission. - **0o070**: The user group has the read, write, and execute permissions. - **0o040**: The user group has the read permission. - **0o020**: The user group has the write permission. - **0o010**: The user group has the execute permission. - **0o007**: Other users have the read, write, and execute permissions. - **0o004**: Other users have the read permission. - **0o002**: Other users have the write permission. - **0o001**: Other users have the execute permission. |

**Example**

```
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
let mode: number = 0o700;
fileio.fchmodSync(fd, mode);
```

#### fileio.createStream7+

createStream(path: string, mode: string): Promise<Stream>

Creates a stream based on the file path. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.createStream](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiocreatestream) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| mode | string | Yes | - **r**: Open a file for reading. The file must exist. - **r+**: Open a file for both reading and writing. The file must exist. - **w**: Open a file for writing. If the file exists, clear its content. If the file does not exist, create a file. - **w+**: Open a file for both reading and writing. If the file exists, clear its content. If the file does not exist, create a file. - **a**: Open a file in append mode for writing at the end of the file. If the file does not exist, create a file. If the file exists, write data to the end of the file (the original content of the file is reserved). - **a+**: Open a file in append mode for reading or updating at the end of the file. If the file does not exist, create a file. If the file exists, write data to the end of the file (the original content of the file is reserved). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Stream](#stream)> | Promise that returns the file stream. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.createStream(filePath, "r+").then((stream: fileio.Stream) => {
  console.info("createStream succeed");
}).catch((err: BusinessError) => {
  console.error("createStream failed with error:" + err);
});
```

#### fileio.createStream7+

createStream(path: string, mode: string, callback: AsyncCallback<Stream>): void

Creates a stream based on the file path. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.createStream](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiocreatestream-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| mode | string | Yes | - **r**: Open a file for reading. The file must exist. - **r+**: Open a file for both reading and writing. The file must exist. - **w**: Open a file for writing. If the file exists, clear its content. If the file does not exist, create a file. - **w+**: Open a file for both reading and writing. If the file exists, clear its content. If the file does not exist, create a file. - **a**: Open a file in append mode for writing at the end of the file. If the file does not exist, create a file. If the file exists, write data to the end of the file (the original content of the file is reserved). - **a+**: Open a file in append mode for reading or updating at the end of the file. If the file does not exist, create a file. If the file exists, write data to the end of the file (the original content of the file is reserved). |
| callback | AsyncCallback<[Stream](#stream)> | Yes | Callback invoked when the stream is opened asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
fileio.createStream(filePath, "r+", (err: BusinessError, stream: fileio.Stream) => {
  // Do something.
});
```

#### fileio.createStreamSync7+

createStreamSync(path: string, mode: string): Stream

Creates a stream based on the file path. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.createStreamSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiocreatestreamsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| mode | string | Yes | - **r**: Open a file for reading. The file must exist. - **r+**: Open a file for both reading and writing. The file must exist. - **w**: Open a file for writing. If the file exists, clear its content. If the file does not exist, create a file. - **w+**: Open a file for both reading and writing. If the file exists, clear its content. If the file does not exist, create a file. - **a**: Open a file in append mode for writing at the end of the file. If the file does not exist, create a file. If the file exists, write data to the end of the file (the original content of the file is reserved). - **a+**: Open a file in append mode for reading or updating at the end of the file. If the file does not exist, create a file. If the file exists, write data to the end of the file (the original content of the file is reserved). |

**Return value**

| Type | Description |
| --- | --- |
| [Stream](#stream) | File stream. |

**Example**

```
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath, "r+");
```

#### fileio.fdopenStream7+

fdopenStream(fd: number, mode: string): Promise<Stream>

Opens a stream based on the file descriptor. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.fdopenStream](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiofdopenstream) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the target file. |
| mode | string | Yes | - **r**: Open a file for reading. The file must exist. - **r+**: Open a file for both reading and writing. The file must exist. - **w**: Open a file for writing. If the file exists, clear its content. If the file does not exist, create a file. - **w+**: Open a file for both reading and writing. If the file exists, clear its content. If the file does not exist, create a file. - **a**: Open a file in append mode for writing at the end of the file. If the file does not exist, create a file. If the file exists, write data to the end of the file (the original content of the file is reserved). - **a+**: Open a file in append mode for reading or updating at the end of the file. If the file does not exist, create a file. If the file exists, write data to the end of the file (the original content of the file is reserved). |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Stream](#stream)> | Promise that returns the file stream. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.fdopenStream(fd, "r+").then((stream: fileio.Stream) => {
  console.info("openStream succeed");
}).catch((err: BusinessError) => {
  console.error("openStream failed with error:" + err);
});
```

#### fileio.fdopenStream7+

fdopenStream(fd: number, mode: string, callback: AsyncCallback<Stream>): void

Opens a stream based on the file descriptor. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.fdopenStream](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiofdopenstream-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the target file. |
| mode | string | Yes | - **r**: Open a file for reading. The file must exist. - **r+**: Open a file for both reading and writing. The file must exist. - **w**: Open a file for writing. If the file exists, clear its content. If the file does not exist, create a file. - **w+**: Open a file for both reading and writing. If the file exists, clear its content. If the file does not exist, create a file. - **a**: Open a file in append mode for writing at the end of the file. If the file does not exist, create a file. If the file exists, write data to the end of the file (the original content of the file is reserved). - **a+**: Open a file in append mode for reading or updating at the end of the file. If the file does not exist, create a file. If the file exists, write data to the end of the file (the original content of the file is reserved). |
| callback | AsyncCallback<[Stream](#stream)> | Yes | Callback invoked when the stream is opened asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
fileio.fdopenStream(fd, "r+", (err: BusinessError, stream: fileio.Stream) => {
  // Do something.
});
```

#### fileio.fdopenStreamSync7+

fdopenStreamSync(fd: number, mode: string): Stream

Opens a stream based on the file descriptor. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.fdopenStreamSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiofdopenstreamsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the target file. |
| mode | string | Yes | - **r**: Open a file for reading. The file must exist. - **r+**: Open a file for both reading and writing. The file must exist. - **w**: Open a file for writing. If the file exists, clear its content. If the file does not exist, create a file. - **w+**: Open a file for both reading and writing. If the file exists, clear its content. If the file does not exist, create a file. - **a**: Open a file in append mode for writing at the end of the file. If the file does not exist, create a file. If the file exists, write data to the end of the file (the original content of the file is reserved). - **a+**: Open a file in append mode for reading or updating at the end of the file. If the file does not exist, create a file. If the file exists, write data to the end of the file (the original content of the file is reserved). |

**Return value**

| Type | Description |
| --- | --- |
| [Stream](#stream) | File stream. |

**Example**

```
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
let ss = fileio.fdopenStreamSync(fd, "r+");
```

#### fileio.fchown7+

fchown(fd: number, uid: number, gid: number): Promise<void>

Changes the file owner based on the file descriptor. This API uses a promise to return the result.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the target file. |
| uid | number | Yes | New UID. |
| gid | number | Yes | New GID. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
let stat = fileio.statSync(filePath);
fileio.fchown(fd, stat.uid, stat.gid).then(() => {
  console.info("chown succeed");
}).catch((err: BusinessError) => {
  console.error("chown failed with error:" + err);
});
```

#### fileio.fchown7+

fchown(fd: number, uid: number, gid: number, callback: AsyncCallback<void>): void

Changes the file owner based on the file descriptor. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the target file. |
| uid | number | Yes | New UID. |
| gid | number | Yes | New GID. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file owner is changed asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
let stat = fileio.statSync(filePath);
fileio.fchown(fd, stat.uid, stat.gid, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.fchownSync7+

fchownSync(fd: number, uid: number, gid: number): void

Changes the file owner based on the file descriptor. This API returns the result synchronously.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| fd | number | Yes | File descriptor of the target file. |
| uid | number | Yes | New UID. |
| gid | number | Yes | New GID. |

**Example**

```
let filePath = pathDir + "/test.txt";
let fd = fileio.openSync(filePath);
let stat = fileio.statSync(filePath);
fileio.fchownSync(fd, stat.uid, stat.gid);
```

#### fileio.lchown7+

lchown(path: string, uid: number, gid: number): Promise<void>

Changes the file owner (owner of the symbolic link, not the file referred to by the symbolic link) based on the file path. This API uses a promise to return the result.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| uid | number | Yes | New UID. |
| gid | number | Yes | New GID. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns no value. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let stat = fileio.statSync(filePath);
fileio.lchown(filePath, stat.uid, stat.gid).then(() => {
  console.info("chown succeed");
}).catch((err: BusinessError) => {
  console.error("chown failed with error:" + err);
});
```

#### fileio.lchown7+

lchown(path: string, uid: number, gid: number, callback: AsyncCallback<void>): void

Changes the file owner (owner of the symbolic link, not the file referred to by the symbolic link) based on a file path. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| uid | number | Yes | New UID. |
| gid | number | Yes | New GID. |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file owner is changed asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let stat = fileio.statSync(filePath);
fileio.lchown(filePath, stat.uid, stat.gid, (err: BusinessError) => {
  // Do something.
});
```

#### fileio.lchownSync7+

lchownSync(path: string, uid: number, gid: number): void

Changes the file owner based on a file path and changes the owner of the symbolic link (not the referenced file). This API returns the result synchronously.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| path | string | Yes | Application sandbox path of the file. |
| uid | number | Yes | New UID. |
| gid | number | Yes | New GID. |

**Example**

```
let filePath = pathDir + "/test.txt";
let stat = fileio.statSync(filePath);
fileio.lchownSync(filePath, stat.uid, stat.gid);
```

#### fileio.createWatcher7+

createWatcher(filename: string, events: number, callback: AsyncCallback<number>): Watcher

Listens for file or directory changes. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 10.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| filename | string | Yes | Application sandbox path of the file. |
| events | number | Yes | - 1: Listen for whether the file or directory is renamed. - 2: Listen for whether the content of the file or directory is modified. - 3: Both. |
| callback | AsyncCallback<number> | Yes | Called each time a change is detected. |

**Return value**

| Type | Description |
| --- | --- |
| [Watcher](#watcher7) | Promise that returns the file change. |

**Example**

```
let filePath = pathDir + "/test.txt";
fileio.createWatcher(filePath, 1, (err: BusinessError, event: number) => {
  console.info("event: " + event + "errmsg: " + JSON.stringify(err));
});
```

#### Readout

Obtains the file read result. This class applies only to the **read()** method.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

| Name | Type | Read-Only | Writable | Description |
| --- | --- | --- | --- | --- |
| bytesRead | number | Yes | Yes | Length of the data read, in bytes. |
| offset | number | Yes | Yes | Position of the buffer to which the data will be read relative to the start address of the buffer, in bytes. |
| buffer | ArrayBuffer | Yes | Yes | Buffer for storing the data read. |

#### Stat

Provides detailed file information. Before calling a method of the **Stat** class, use the [stat()](#fileiostat) method synchronously or asynchronously to create a **Stat** instance.

This API is deprecated since API version 9. Use [fileIo.Stat](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#stat) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

#### Properties

| Name | Type | Read-Only | Writable | Description |
| --- | --- | --- | --- | --- |
| dev | number | Yes | No | Major device number. |
| ino | number | Yes | No | File identifier, which varies with files on the same device. |
| mode | number | Yes | No | File type and permissions. The first four bits indicate the file type, and the last 12 bits indicate the permissions. The bit fields are described as follows: - **0o170000**: mask used to obtain the file type. - **0o140000**: The file is a socket. - **0o120000**: The file is a symbolic link. - **0o100000**: The file is a regular file. - **0o060000**: The file is a block device. - **0o040000**: The file is a directory. - **0o020000**: The file is a character device. - **0o010000**: The file is a named pipe (FIFO). - **0o0700**: mask used to obtain the owner permissions. - **0o0400**: The owner has the permission to read a regular file or a directory entry. - **0o0200**: The owner has the permission to write a regular file or create and delete a directory entry. - **0o0100**: The owner has the permission to execute a regular file or search for the specified path in a directory. - **0o0070**: mask used to obtain the user group permissions. - **0o0040**: The user group has the permission to read a regular file or a directory entry. - **0o0020**: The user group has the permission to write a regular file or create and delete a directory entry. - **0o0010**: The user group has the permission to execute a regular file or search for the specified path in a directory. - **0o0007**: mask used to obtain the permissions of other users. - **0o0004**: Other users have the permission to read a regular file or a directory entry. - **0o0002**: Other users have the permission to write a regular file or create and delete a directory entry. - **0o0001**: Other users have the permission to execute a regular file or search for the specified path in a directory. |
| nlink | number | Yes | No | Number of hard links in the file. |
| uid | number | Yes | No | ID of the file owner. |
| gid | number | Yes | No | ID of the user group of the file. |
| rdev | number | Yes | No | Minor device number. |
| size | number | Yes | No | File size, in bytes. This parameter is valid only for regular files. |
| blocks | number | Yes | No | Number of blocks occupied by a file. Each block is 512 bytes. |
| atime | number | Yes | No | Time when the file was last accessed. The value is the number of seconds elapsed since 00:00:00 on January 1, 1970. |
| mtime | number | Yes | No | Time when the file content was last modified. The value is the number of seconds elapsed since 00:00:00 on January 1, 1970. |
| ctime | number | Yes | No | Time of the last status change of the file. The value is the number of seconds elapsed since 00:00:00 on January 1, 1970. |

#### isBlockDevice

isBlockDevice(): boolean

Checks whether this file is a block special file. A block special file supports access by block only, and it is cached when accessed.

This API is deprecated since API version 9. Use [fileIo.Stat.isBlockDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#isblockdevice) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a block special file; returns **false** otherwise. |

**Example**

```
let filePath = pathDir + "/test.txt";
let isBLockDevice = fileio.statSync(filePath).isBlockDevice();
```

#### isCharacterDevice

isCharacterDevice(): boolean

Checks whether this file is a character special file. A character special file supports random access, and it is not cached when accessed.

This API is deprecated since API version 9. Use [fileIo.Stat.isCharacterDevice](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#ischaracterdevice) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a character special file; returns **false** otherwise. |

**Example**

```
let filePath = pathDir + "/test.txt";
let isCharacterDevice = fileio.statSync(filePath).isCharacterDevice();
```

#### isDirectory

isDirectory(): boolean

Checks whether this file is a directory.

This API is deprecated since API version 9. Use [fileIo.Stat.isDirectory](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#isdirectory) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a directory; returns **false** otherwise. |

**Example**

```
let dirPath = pathDir + "/test";
let isDirectory = fileio.statSync(dirPath).isDirectory();
```

#### isFIFO

isFIFO(): boolean

Checks whether this file is a named pipe (or FIFO). Named pipes are used for inter-process communication.

This API is deprecated since API version 9. Use [fileIo.Stat.isFIFO](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#isfifo) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a named pipe; returns **false** otherwise. |

**Example**

```
let filePath = pathDir + "/test.txt";
let isFIFO = fileio.statSync(filePath).isFIFO();
```

#### isFile

isFile(): boolean

Checks whether this file is a regular file.

This API is deprecated since API version 9. Use [fileIo.Stat.isFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#isfile) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a regular file; returns **false** otherwise. |

**Example**

```
let filePath = pathDir + "/test.txt";
let isFile = fileio.statSync(filePath).isFile();
```

#### isSocket

isSocket(): boolean

Checks whether this file is a socket.

This API is deprecated since API version 9. Use [fileIo.Stat.isSocket](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#issocket) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a socket; returns **false** otherwise. |

**Example**

```
let filePath = pathDir + "/test.txt";
let isSocket = fileio.statSync(filePath).isSocket();
```

#### isSymbolicLink

isSymbolicLink(): boolean

Checks whether this file is a symbolic link.

This API is deprecated since API version 9. Use [fileIo.Stat.isSymbolicLink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#issymboliclink) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a symbolic link; returns **false** otherwise. |

**Example**

```
let filePath = pathDir + "/test";
let isSymbolicLink = fileio.statSync(filePath).isSymbolicLink();
```

#### Watcher7+

Listens for file change. You can call the **Watcher.stop()** method synchronously or asynchronously to stop the listening.

This API is deprecated since API version 10.

#### stop7+

stop(): Promise<void>

Stops the **watcher** instance. This API uses a promise to return the result.

This API is deprecated since API version 10.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Example**

```
let filePath = pathDir + "/test.txt";
let watcher = fileio.createWatcher(filePath, 1, (err: BusinessError, event: number) => {
  console.info("event: " + event + "errmsg: " + JSON.stringify(err));
});
watcher.stop().then(() => {
  console.info("close watcher succeed");
});
```

#### stop7+

stop(callback: AsyncCallback<void>): void

Stops the **watcher** instance. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 10.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback invoked when **watcher** is stopped asynchronously. |

**Example**

```
let filePath = pathDir + "/test.txt";
let watcher = fileio.createWatcher(filePath, 1, (err: BusinessError, event: number) => {
  console.info("event: " + event + "errmsg: " + JSON.stringify(err));
});
watcher.stop(() => {
  console.info("close watcher succeed");
})
```

#### Stream

Provides a stream for file operations. Before calling any API of the **Stream** class, use **createStream()** to create a **Stream** instance synchronously or asynchronously.

This API is deprecated since API version 9. Use [fileIo.Stream](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#stream) instead.

#### close7+

close(): Promise<void>

Closes the file stream. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.Stream.close](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#close) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns the file stream closed. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath, "r+");
ss.close().then(() => {
  console.info("close fileStream succeed");
}).catch((err: BusinessError) => {
  console.error("close fileStream  failed with error:" + err);
});
```

#### close7+

close(callback: AsyncCallback<void>): void

Closes the file stream. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.Stream.close](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#close-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file stream is closed asynchronously. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath, "r+");
ss.close((err: BusinessError) => {
  // Do something.
});
```

#### closeSync

closeSync(): void

Closes the file stream. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.Stream.closeSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#closesync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Example**

```
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath, "r+");
ss.closeSync();
```

#### flush7+

flush(): Promise<void>

Flushes the file stream. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.Stream.flush](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#flush) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| Promise<void> | Promise that returns the file stream flushed. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath, "r+");
ss.flush().then(() => {
  console.info("flush succeed");
}).catch((err: BusinessError) => {
  console.error("flush failed with error:" + err);
});
```

#### flush7+

flush(callback: AsyncCallback<void>): void

Flushes the file stream. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.Stream.flush](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#flush-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<void> | Yes | Callback invoked when the file stream is asynchronously flushed. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath, "r+");
ss.flush((err: BusinessError) => {
  // Do something.
});
```

#### flushSync7+

flushSync(): void

Flushes the file stream. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.Stream.flushSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#flushsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Example**

```
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath, "r+");
ss.flushSync();
```

#### write7+

write(buffer: ArrayBuffer|string, options?: { offset?: number; length?: number; position?: number; encoding?: string; }): Promise<number>

Writes data to a stream file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.Stream.write](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#write) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| buffer | ArrayBuffer\|string | Yes | Data to write. It can be a string or data from a buffer. |
| options | Object | No | The options are as follows: - **offset** (number): offset of the write position relative to the start address of the data, in bytes. This parameter is optional. The default value is **0**. - **length** (number): length of the data to write, in bytes. This parameter is optional. The default value is the buffer length minus the offset. - **position** (number): start position to write the data into the file, in bytes. This parameter is optional. By default, data is written from the current position. - **encoding** (string): format of the data to be encoded when the data is a string. The default value is **'utf-8'**, which is the only value supported. Constraints: offset + length <= Buffer size |

**Return value**

| Type | Description |
| --- | --- |
| Promise<number> | Promise that returns the length of the data written, in bytes. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath, "r+");
class Option {
  offset: number = 0;
  length: number = 4096;
  position: number = 0;
  encoding: string = 'utf-8';
}
let option = new Option();
option.offset = 1;
option.length = 5;
option.position = 5;
ss.write("hello, world", option).then((number: number) => {
  console.info("write succeed and size is:" + number);
}).catch((err: BusinessError) => {
  console.error("write failed with error:" + err);
});
```

#### write7+

write(buffer: ArrayBuffer|string, options: { offset?: number; length?: number; position?: number; encoding?: string; }, callback: AsyncCallback<number>): void

Writes data to a stream file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.Stream.write](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#write-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| buffer | ArrayBuffer\|string | Yes | Data to write. It can be a string or data from a buffer. |
| options | Object | No | The options are as follows: - **offset** (number): offset of the write position relative to the start address of the data, in bytes. This parameter is optional. The default value is **0**. - **length** (number): length of the data to write, in bytes. This parameter is optional. The default value is the buffer length minus the offset. - **position** (number): start position to write the data into the file, in bytes. This parameter is optional. By default, data is written from the current position. - **encoding** (string): format of the data to be encoded when the data is a string. The default value is **'utf-8'**, which is the only value supported. Constraints: offset + length <= Buffer size |
| callback | AsyncCallback<number> | Yes | Callback invoked when the data is written asynchronously, which is used to return the length of the data written, in bytes. |

**Example**

```
import { BusinessError } from '@ohos.base';
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath, "r+");
class Option {
  offset: number = 0;
  length: number = 4096;
  position: number = 0;
  encoding: string = 'utf-8';
}
let option = new Option();
option.offset = 1;
option.length = 5;
option.position = 5;
ss.write("hello, world", option, (err: BusinessError, bytesWritten: number) => {
  if (bytesWritten) {
    // Do something.
    console.info("write succeed and size is:" + bytesWritten);
  }
});
```

#### writeSync7+

writeSync(buffer: ArrayBuffer|string, options?: { offset?: number; length?: number; position?: number; encoding?: string; }): number

Writes data to a stream file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.Stream.writeSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#writesync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| buffer | ArrayBuffer\|string | Yes | Data to write. It can be a string or data from a buffer. |
| options | Object | No | The options are as follows: - **offset** (number): offset of the write position relative to the start address of the data, in bytes. This parameter is optional. The default value is **0**. - **length** (number): length of the data to write. This parameter is optional. The default value is the buffer length minus the offset. - **position** (number): start position to write the data into the file, in bytes. This parameter is optional. By default, data is written from the current position. - **encoding** (string): format of the data to be encoded when the data is a string. The default value is **'utf-8'**, which is the only value supported. Constraints: offset + length <= Buffer size |

**Return value**

| Type | Description |
| --- | --- |
| number | Length of the data written in the file, in bytes. |

**Example**

```
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath,"r+");
class Option {
  offset: number = 0;
  length: number = 4096;
  position: number = 0;
  encoding: string = 'utf-8';
}
let option = new Option();
option.offset = 1;
option.length = 5;
option.position = 5;
let num = ss.writeSync("hello, world", option);
```

#### read7+

read(buffer: ArrayBuffer, options?: { position?: number; offset?: number; length?: number; }): Promise<ReadOut>

Reads data from a stream file. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.Stream.read](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#read) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| buffer | ArrayBuffer | Yes | Buffer used to store the file read. |
| options | Object | No | The options are as follows: - **offset** (number): position to store the data read in the buffer relative to the start address of the buffer, in bytes. This parameter is optional. The default value is **0**. - **length** (number): length of the data to read. This parameter is optional. The default value is the buffer length minus the offset, in bytes. - **position** (number): position of the data to read in the file. This parameter is optional. By default, data is read from the current position, in bytes. Constraints: offset + length <= Buffer size |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[ReadOut](#readout)> | Promise that returns the data read. |

**Example**

```
import { BusinessError } from '@ohos.base';
import buffer from '@ohos.buffer';
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath, "r+");
let arrayBuffer = new ArrayBuffer(4096);
class Option {
  offset: number = 0;
  length: number = 4096;
  position: number = 0;
}
let option = new Option();
option.offset = 1;
option.length = 5;
option.position = 5;
ss.read(arrayBuffer, option).then((readResult: fileio.ReadOut) => {
  console.info("read data succeed");
  let buf = buffer.from(arrayBuffer, 0, readResult.bytesRead);
  console.info(`The content of file: ${buf.toString()}`);
}).catch((err: BusinessError) => {
  console.error("read data failed with error:" + err);
});
```

#### read7+

read(buffer: ArrayBuffer, options: { position?: number; offset?: number; length?: number; }, callback: AsyncCallback<ReadOut>): void

Reads data from a stream file. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.Stream.read](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#read-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| buffer | ArrayBuffer | Yes | Buffer used to store the file read. |
| options | Object | No | The options are as follows: - **offset** (number): position to store the data read in the buffer relative to the start address of the buffer, in bytes. This parameter is optional. The default value is **0**. - **length** (number): length of the data to read, in bytes. This parameter is optional. The default value is the buffer length minus the offset. - **position** (number): position of the data to read in the file, in bytes. This parameter is optional. By default, data is read from the current position. Constraints: offset + length <= Buffer size |
| callback | AsyncCallback<[ReadOut](#readout)> | Yes | Callback invoked when data is read asynchronously from the stream file. |

**Example**

```
import { BusinessError } from '@ohos.base';
import buffer from '@ohos.buffer';
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath, "r+");
let arrayBuffer = new ArrayBuffer(4096);
class Option {
  offset: number = 0;
  length: number = 4096;
  position: number = 0;
}
let option = new Option();
option.offset = 1;
option.length = 5;
option.position = 5;
ss.read(arrayBuffer, option, (err: BusinessError, readResult: fileio.ReadOut) => {
  if (readResult.bytesRead) {
    console.info("read data succeed");
    let buf = buffer.from(arrayBuffer, 0, readResult.bytesRead);
    console.info(`The content of file: ${buf.toString()}`);
  }
});
```

#### readSync7+

readSync(buffer: ArrayBuffer, options?: { position?: number; offset?: number; length?: number; }): number

Reads data from a stream file. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.Stream.readSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#readsync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| buffer | ArrayBuffer | Yes | Buffer used to store the file read. |
| options | Object | No | The options are as follows: - **offset** (number): position to store the data read in the buffer relative to the start address of the buffer, in bytes. This parameter is optional. The default value is **0**. - **length** (number): length of the data to read. This parameter is optional. The default value is the buffer length minus the offset, in bytes. - **position** (number): position of the data to read in the file, in bytes. This parameter is optional. By default, data is read from the current position. Constraints: offset + length <= Buffer size |

**Return value**

| Type | Description |
| --- | --- |
| number | Length of the data read, in bytes. |

**Example**

```
let filePath = pathDir + "/test.txt";
let ss = fileio.createStreamSync(filePath, "r+");
class Option {
  offset: number = 0;
  length: number = 4096;
  position: number = 0;
}
let option = new Option();
option.offset = 1;
option.length = 5;
option.position = 5;
let buf = new ArrayBuffer(4096)
let num = ss.readSync(buf, option);
```

#### Dir

Manages directories. Before calling a method of the **Dir** class, use the **opendir()** method synchronously or asynchronously to create a **Dir** instance.

This API is deprecated since API version 9. Use [fileIo.listFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfile) instead.

#### read

read(): Promise<Dirent>

Reads the next directory entry. This API uses a promise to return the result.

This API is deprecated since API version 9. Use [fileIo.listFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfile) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| Promise<[Dirent](#dirent)> | Promise that returns the next directory entry. |

**Example**

```
import { BusinessError } from '@ohos.base';
dir.read().then((dirent: fileio.Dirent) => {
  console.info("read succeed, the name of dirent is " + dirent.name);
}).catch((err: BusinessError) => {
  console.error("read failed with error:" + err);
});
```

#### read

read(callback: AsyncCallback<Dirent>): void

Reads the next directory entry. This API uses an asynchronous callback to return the result.

This API is deprecated since API version 9. Use [fileIo.listFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfile-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| callback | AsyncCallback<[Dirent](#dirent)> | Yes | Callback invoked when the next directory entry is asynchronously read. |

**Example**

```
import { BusinessError } from '@ohos.base';
dir.read((err: BusinessError, dirent: fileio.Dirent) => {
  if (dirent) {
    // Do something.
    console.info("read succeed, the name of file is " + dirent.name);
  }
});
```

#### readSync

readSync(): Dirent

Reads the next directory entry. This API returns the result synchronously.

This API is deprecated since API version 9. Use [fileIo.listFileSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfilesync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| [Dirent](#dirent) | Directory entry read. |

**Example**

```
let dirent = dir.readSync();
```

#### close7+

close(): Promise<void>

Closes the directory asynchronously. This API uses a promise to return the result. After the directory is closed, the file descriptor held in Dir is released, and directory entries can no longer be read from Dir.

This API is deprecated since API version 9. Use [fileIo.listFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfile) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Example**

```
import { BusinessError } from '@ohos.base';
dir.close().then(() => {
  console.info("close dir successfully");
});
```

#### close7+

close(callback: AsyncCallback<void>): void

Closes the directory asynchronously. This API uses an asynchronous callback to return the result. After the directory is closed, the file descriptor held in Dir is released, and directory entries can no longer be read from Dir.

This API is deprecated since API version 9. Use [fileIo.listFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfile-1) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Example**

```
import { BusinessError } from '@ohos.base';
dir.close((err: BusinessError) => {
  console.info("close dir successfully");
});
```

#### closeSync

closeSync(): void

Closes the directory. After the directory is closed, the file descriptor held in Dir is released, and directory entries can no longer be read from Dir.

This API is deprecated since API version 9. Use [fileIo.listFileSync](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfilesync) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Example**

```
dir.closeSync();
```

#### Dirent

Provides information about files and directories. Before calling an API of the **Dirent** class, use [dir.read()](#read) synchronously or asynchronously to create a **Dirent** instance.

This API is deprecated since API version 9. Use [fileIo.listFile](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiolistfile) instead.

**System capability**: SystemCapability.FileManagement.File.FileIO

#### Properties

| Name | Type | Read-Only | Writable | Description |
| --- | --- | --- | --- | --- |
| name | string | Yes | No | Directory entry name. |

#### isBlockDevice

isBlockDevice(): boolean

Checks whether this directory entry is a block special file. A block special file supports access by block only, and it is cached when accessed.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a block special file; returns **false** otherwise. |

**Example**

```
let dir = fileio.opendirSync(pathDir);
let isBLockDevice = dir.readSync().isBlockDevice();
```

#### isCharacterDevice

isCharacterDevice(): boolean

Checks whether this directory entry is a character special file. A character special file supports random access, and it is not cached when accessed.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a character special file; returns **false** otherwise. |

**Example**

```
let dir = fileio.opendirSync(pathDir);
let isCharacterDevice = dir.readSync().isCharacterDevice();
```

#### isDirectory

isDirectory(): boolean

Checks whether this directory entry is a directory.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a directory; returns **false** otherwise. |

**Example**

```
let dir = fileio.opendirSync(pathDir);
let isDirectory = dir.readSync().isDirectory();
```

#### isFIFO

isFIFO(): boolean

Checks whether this directory entry is a named pipe (also called FIFO). Named pipes are used for inter-process communication.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a named pipe; returns **false** otherwise. |

**Example**

```
let dir = fileio.opendirSync(pathDir);
let isFIFO = dir.readSync().isFIFO();
```

#### isFile

isFile(): boolean

Checks whether this directory entry is a regular file.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a regular file; returns **false** otherwise. |

**Example**

```
let dir = fileio.opendirSync(pathDir);
let isFile = dir.readSync().isFile();
```

#### isSocket

isSocket(): boolean

Checks whether this directory entry is a socket.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a socket; returns **false** otherwise. |

**Example**

```
let dir = fileio.opendirSync(pathDir);
let isSocket = dir.readSync().isSocket();
```

#### isSymbolicLink

isSymbolicLink(): boolean

Checks whether this directory entry is a symbolic link.

This API is deprecated since API version 9.

**System capability**: SystemCapability.FileManagement.File.FileIO

**Return value**

| Type | Description |
| --- | --- |
| boolean | Returns **true** if it is a symbolic link; returns **false** otherwise. |

**Example**

```
let dir = fileio.opendirSync(pathDir);
let isSymbolicLink = dir.readSync().isSymbolicLink();
```
