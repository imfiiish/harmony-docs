---
title: "ipc_cparcel.h"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-cparcel-h
fileName: capi-ipc-cparcel-h
lang: en
section: "Guides and API references > API references > Application Framework > IPC Kit > C APIs > Header Files"
updated: "2026-12-02 11:56:21"
---
# ipc_cparcel.h

#### Overview

Provides C APIs for IPC activation serialization and deserialization, used for activation encoding and decoding operations during communication.

For the corresponding development guide and samples, please refer to [IPC and RPC Development (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/ipc-capi-development-guideline)

**File to include**: <IPCKit/ipc_cparcel.h>

**Library**: libipc_capi.so

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Related module**: [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel)

#### Summary

#### Structs

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcparcel) | OHIPCParcel | Defines an IPC serialized object. |
| [OHIPCRemoteProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcremoteproxy) | OHIPCRemoteProxy | Defines an IPC remote proxy object. |
| [OHIPCRemoteStub](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcremotestub) | OHIPCRemoteStub | Defines an IPC remote service object. |

#### Function

| Name | typedef Keyword | Description |
| --- | --- | --- |
| [typedef void* (*OH_IPC_MemAllocator)(int32_t len)](#oh_ipc_memallocator) | [OH_IPC_MemAllocator()](#oh_ipc_memallocator) | Defines the memory allocation function type, used to customize the memory allocation strategy in IPC communication. Commonly used when needing special memory management, for example, shared memory transfer, memory pool management, and limiting the upper bound of memory usage. |
| [OHIPCParcel* OH_IPCParcel_Create(void)](#oh_ipcparcel_create) | - | Creates an OHIPCParcel object for data serialization in IPC communication. |
| [void OH_IPCParcel_Destroy(OHIPCParcel *parcel)](#oh_ipcparcel_destroy) | - | Destroys an **OHIPCParcel** object. |
| [int OH_IPCParcel_GetDataSize(const OHIPCParcel *parcel)](#oh_ipcparcel_getdatasize) | - | Obtains the data size of the **OHIPCParcel** object. It is commonly used for monitoring data transfer progress, checking whether the IPC serialization size limit is exceeded, and debugging the data read/write process. |
| [int OH_IPCParcel_GetWritableBytes(const OHIPCParcel *parcel)](#oh_ipcparcel_getwritablebytes) | - | Obtains the number of bytes that can be written to the **OHIPCParcel** object. It is commonly used for checking whether there is still space to write more data, preventing write overflow, and pre-checking before batch writing. |
| [int OH_IPCParcel_GetReadableBytes(const OHIPCParcel *parcel)](#oh_ipcparcel_getreadablebytes) | - | Obtains the number of bytes that can still be read from the **OHIPCParcel** object. It is commonly used for checking how much data remains to be read, reading data in a loop, and debugging the data read process. |
| [int OH_IPCParcel_GetReadPosition(const OHIPCParcel *parcel)](#oh_ipcparcel_getreadposition) | - | Obtains the current read position of the OHIPCParcel object. Commonly used for recording the read position for later restoration, implementing repeated reads together with OH_IPCParcel_RewindReadPosition(), and debugging the data read progress. |
| [int OH_IPCParcel_GetWritePosition(const OHIPCParcel *parcel)](#oh_ipcparcel_getwriteposition) | - | Obtains the current write position of the OHIPCParcel object. Commonly used for recording the write position, correcting write errors together with OH_IPCParcel_RewindWritePosition(), and debugging the data write progress. |
| [int OH_IPCParcel_RewindReadPosition(OHIPCParcel *parcel, uint32_t newReadPos)](#oh_ipcparcel_rewindreadposition) | - | Resets the read position of the **OHIPCParcel** object to the specified position. It is commonly used when needing to parse data repeatedly. |
| [int OH_IPCParcel_RewindWritePosition(OHIPCParcel *parcel, uint32_t newWritePos)](#oh_ipcparcel_rewindwriteposition) | - | Resets the write position of the **OHIPCParcel** object to the specified position. It is commonly used for correcting preceding data errors discovered after writing, implementing segmented rewriting of data, and undoing part of the write operations. |
| [int OH_IPCParcel_WriteInt8(OHIPCParcel *parcel, int8_t value)](#oh_ipcparcel_writeint8) | - | Writes an int8_t value to the **OHIPCParcel** object. |
| [int OH_IPCParcel_ReadInt8(const OHIPCParcel *parcel, int8_t *value)](#oh_ipcparcel_readint8) | - | Reads an int8_t value from the **OHIPCParcel** object. |
| [int OH_IPCParcel_WriteInt16(OHIPCParcel *parcel, int16_t value)](#oh_ipcparcel_writeint16) | - | Writes an int16_t value to the **OHIPCParcel** object. |
| [int OH_IPCParcel_ReadInt16(const OHIPCParcel *parcel, int16_t *value)](#oh_ipcparcel_readint16) | - | Reads an int16_t value from the OHIPCParcel object. |
| [int OH_IPCParcel_WriteInt32(OHIPCParcel *parcel, int32_t value)](#oh_ipcparcel_writeint32) | - | Writes an int32_t value to the **OHIPCParcel** object. |
| [int OH_IPCParcel_ReadInt32(const OHIPCParcel *parcel, int32_t *value)](#oh_ipcparcel_readint32) | - | Reads an int32_t value from the **OHIPCParcel** object. |
| [int OH_IPCParcel_WriteInt64(OHIPCParcel *parcel, int64_t value)](#oh_ipcparcel_writeint64) | - | Writes an int64_t value to the **OHIPCParcel** object. |
| [int OH_IPCParcel_ReadInt64(const OHIPCParcel *parcel, int64_t *value)](#oh_ipcparcel_readint64) | - | Reads an int64_t value from the OHIPCParcel object. |
| [int OH_IPCParcel_WriteUint8(OHIPCParcel *parcel, uint8_t value)](#oh_ipcparcel_writeuint8) | - | Writes a uint8_t value to the **OHIPCParcel** object. |
| [int OH_IPCParcel_ReadUint8(const OHIPCParcel *parcel, uint8_t *value)](#oh_ipcparcel_readuint8) | - | Reads a uint8_t value from the OHIPCParcel object. |
| [int OH_IPCParcel_WriteUint16(OHIPCParcel *parcel, uint16_t value)](#oh_ipcparcel_writeuint16) | - | Writes a uint16_t value to the **OHIPCParcel** object. |
| [int OH_IPCParcel_ReadUint16(const OHIPCParcel *parcel, uint16_t *value)](#oh_ipcparcel_readuint16) | - | Reads a uint16_t value from the OHIPCParcel object. |
| [int OH_IPCParcel_WriteUint32(OHIPCParcel *parcel, uint32_t value)](#oh_ipcparcel_writeuint32) | - | Writes a uint32_t value to the **OHIPCParcel** object. |
| [int OH_IPCParcel_ReadUint32(const OHIPCParcel *parcel, uint32_t *value)](#oh_ipcparcel_readuint32) | - | Reads a uint32_t value from the OHIPCParcel object. |
| [int OH_IPCParcel_WriteUint64(OHIPCParcel *parcel, uint64_t value)](#oh_ipcparcel_writeuint64) | - | Writes a uint64_t value to the **OHIPCParcel** object. |
| [int OH_IPCParcel_ReadUint64(const OHIPCParcel *parcel, uint64_t *value)](#oh_ipcparcel_readuint64) | - | Reads a uint64_t value from the OHIPCParcel object. |
| [int OH_IPCParcel_WriteFloat(OHIPCParcel *parcel, float value)](#oh_ipcparcel_writefloat) | - | Writes a float value to the **OHIPCParcel** object. |
| [int OH_IPCParcel_ReadFloat(const OHIPCParcel *parcel, float *value)](#oh_ipcparcel_readfloat) | - | Reads a float value from the OHIPCParcel object. |
| [int OH_IPCParcel_WriteDouble(OHIPCParcel *parcel, double value)](#oh_ipcparcel_writedouble) | - | Writes a double value to the **OHIPCParcel** object. |
| [int OH_IPCParcel_ReadDouble(const OHIPCParcel *parcel, double *value)](#oh_ipcparcel_readdouble) | - | Reads a double value from the OHIPCParcel object. |
| [int OH_IPCParcel_WriteString(OHIPCParcel *parcel, const char *str)](#oh_ipcparcel_writestring) | - | Writes a string to the **OHIPCParcel** object, including the string terminator. |
| [const char* OH_IPCParcel_ReadString(const OHIPCParcel *parcel)](#oh_ipcparcel_readstring) | - | Reads a string from an **OHIPCParcel** object. You can obtain the length of the string from **strlen**. |
| [int OH_IPCParcel_WriteBuffer(OHIPCParcel *parcel, const uint8_t *buffer, int32_t len)](#oh_ipcparcel_writebuffer) | - | Writes memory data of the specified length to the OHIPCParcel object. It is commonly used for writing binary data, image data, custom structures, and shared memory content. |
| [const uint8_t* OH_IPCParcel_ReadBuffer(const OHIPCParcel *parcel, int32_t len)](#oh_ipcparcel_readbuffer) | - | Reads memory data of the specified length from the **OHIPCParcel** object. It is commonly used for reading binary data, image data, custom structures, and shared memory content. |
| [int OH_IPCParcel_WriteRemoteStub(OHIPCParcel *parcel, const OHIPCRemoteStub *stub)](#oh_ipcparcel_writeremotestub) | - | Writes an **OHIPCRemoteStub** object to the **OHIPCParcel** object. It is commonly used for passing service objects across processes, implementing remote calls on the IPC server side, and sharing service objects. |
| [OHIPCRemoteStub* OH_IPCParcel_ReadRemoteStub(const OHIPCParcel *parcel)](#oh_ipcparcel_readremotestub) | - | Reads an OHIPCRemoteStub object from the OHIPCParcel object. Commonly used for receiving service objects across processes, implementing remote calls on the IPC server side, and sharing service objects. |
| [int OH_IPCParcel_WriteRemoteProxy(OHIPCParcel *parcel, const OHIPCRemoteProxy *proxy)](#oh_ipcparcel_writeremoteproxy) | - | Writes an **OHIPCRemoteProxy** object to the **OHIPCParcel** object. It is commonly used for passing proxy objects across processes, implementing remote calls on the IPC client side, and sharing proxy objects. |
| [OHIPCRemoteProxy* OH_IPCParcel_ReadRemoteProxy(const OHIPCParcel *parcel)](#oh_ipcparcel_readremoteproxy) | - | Reads an OHIPCRemoteProxy object from the OHIPCParcel object. Commonly used for receiving proxy objects across processes, implementing remote calls on the IPC client side, and sharing proxy objects. |
| [int OH_IPCParcel_WriteFileDescriptor(OHIPCParcel *parcel, int32_t fd)](#oh_ipcparcel_writefiledescriptor) | - | Writes a file descriptor to the **OHIPCParcel** object. It is commonly used for passing file handles across processes, shared memory file descriptors, and pipe file descriptors. |
| [int OH_IPCParcel_ReadFileDescriptor(const OHIPCParcel *parcel, int32_t *fd)](#oh_ipcparcel_readfiledescriptor) | - | Reads a file descriptor from the **OHIPCParcel** object. It is commonly used for receiving file handles across processes, shared memory file descriptors, and pipe file descriptors. |
| [int OH_IPCParcel_Append(OHIPCParcel *parcel, const OHIPCParcel *data)](#oh_ipcparcel_append) | - | Concatenates the data of the **OHIPCParcel** object. It is commonly used for merging data of multiple parcels, assembling data packets, and merging data written in segments. |
| [int OH_IPCParcel_WriteInterfaceToken(OHIPCParcel *parcel, const char *token)](#oh_ipcparcel_writeinterfacetoken) | - | Writes an API descriptor to the **OHIPCParcel** object for API identity verification. It is commonly used in security verification scenarios in IPC communication, for example, preventing malicious processes from sending forged requests, ensuring that messages are sent to the correct service API, and distinguishing different API calls in multi-API services. |
| [int OH_IPCParcel_ReadInterfaceToken(const OHIPCParcel *parcel, char **token, int32_t *len, OH_IPC_MemAllocator allocator)](#oh_ipcparcel_readinterfacetoken) | - | Reads an interface token from an **OHIPCParcel** object for interface identity verification. |

#### Function Description

#### OH_IPC_MemAllocator()

```
typedef void* (*OH_IPC_MemAllocator)(int32_t len)
```

**Description**

Defines the memory allocation function type, which is used to customize the memory allocation policy for IPC communication. This function is commonly used in scenarios that require special memory management, such as shared memory transmission, memory pool management, and limiting memory usage.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| int32_t len | Length of the memory to be allocated, in bytes. The value must be greater than 0. |

**Returns**

| Type | Description |
| --- | --- |
| void* | Returns the address of the memory allocated if the operation is successful; returns NULL otherwise. |

#### OH_IPCParcel_Create()

```
OHIPCParcel* OH_IPCParcel_Create(void)
```

**Description**

Creates an [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object for data serialization in IPC communication.

- Allocate and initializes an OHIPCParcel object in memory.
- The object is initially empty, and its serializable size cannot exceed 204800 bytes.
- Multiple-thread concurrent access to the same object is not supported.
- Typical usage flow: OH_IPCParcel_Create() → data read/write operations → OH_IPCParcel_Destroy().

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Resource release:** [OH_IPCParcel_Destroy()](#oh_ipcparcel_destroy)

**Returns**

| Type | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel)* | OHIPCParcel object pointer on success; NULL on failure. |

#### OH_IPCParcel_Destroy()

```
void OH_IPCParcel_Destroy(OHIPCParcel *parcel)
```

**Description**

Destroys the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Release the memory buffer occupied by the OHIPCParcel object.
- Clear all activation inside the object and release the buffer of the object itself.
- Before using this function, ensure that no other thread is using the object to be destroyed.
- After using this function, set the pointer to NULL to avoid a dangling pointer.
- Must be used in pairs with OH_IPCParcel_Create().
- Destruction timing: Ensure that all needed activation of the current object has been read before destruction.
- Only the object created by OH_IPCParcel_Create() can be destroyed. After destruction, the object cannot be accessed again. Calling this function multiple times on the same object is prohibited.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object to be destroyed. It cannot be null. |

#### OH_IPCParcel_GetDataSize()

```
int OH_IPCParcel_GetDataSize(const OHIPCParcel *parcel)
```

**Description**

Obtains the activation size of the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. It is commonly used for monitoring activation transfer progress, checking whether the IPC serialization size limit is exceeded, and debugging the activation read/write process, and other scenarios.

- Calculates the total number of bytes of data written to the Parcel object.
- After calling this function, the read/write position or activation content in the Parcel object remains unchanged.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns the cumulative size of data written to the Parcel object, in bytes. Returns -1 if invalid parameters are found. |

#### OH_IPCParcel_GetWritableBytes()

```
int OH_IPCParcel_GetWritableBytes(const OHIPCParcel *parcel)
```

**Description**

Obtains the number of writable bytes of the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. It is commonly used for checking whether there is still space to write more activation, preventing write overflow, and pre-checking before batch writing, and other scenarios.

- Calculates the size of the remaining writable space in the Parcel object.
- After calling this function, the read/write position and data content in the Parcel object remain unchanged.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Size of the writable bytes, in bytes. If the parameter is invalid, **-1** is returned. |

#### OH_IPCParcel_GetReadableBytes()

```
int OH_IPCParcel_GetReadableBytes(const OHIPCParcel *parcel)
```

**Description**

Obtains the number of bytes that can still be read from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. It is commonly used for checking how much data remains to be read, reading data in a loop, debugging the data reading process, and other scenarios.

- Calculates the number of unread bytes in the Parcel object.
- After calling this function, the read/write position and data content in the Parcel object remain unchanged.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Size of the readable bytes, in bytes. If the parameter is invalid, **-1** is returned. |

#### OH_IPCParcel_GetReadPosition()

```
int OH_IPCParcel_GetReadPosition(const OHIPCParcel *parcel)
```

**Description**

Obtains the current read position of the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. It is commonly used for recording the read position for later restoration, implementing repeated reads in combination with [OH_IPCParcel_RewindReadPosition()](#oh_ipcparcel_rewindreadposition), and debugging the data read progress.

- Returns the current read position value of the Parcel object.
- After calling this function, the read/write position and data content in the Parcel object remain unchanged.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Current read position, in bytes. If the parameter is invalid, **-1** is returned. |

#### OH_IPCParcel_GetWritePosition()

```
int OH_IPCParcel_GetWritePosition(const OHIPCParcel *parcel)
```

**Description**

Obtains the current write position of the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. It is commonly used for recording the write position, correcting write errors in conjunction with [OH_IPCParcel_RewindWritePosition()](#oh_ipcparcel_rewindwriteposition), and tracking the progress of debug data writing.

- Returns the current write position value of the Parcel object.
- After calling this function, the read/write position and data content in the Parcel object remain unchanged.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Current write position, in bytes. If the parameter is invalid, **-1** is returned. |

#### OH_IPCParcel_RewindReadPosition()

```
int OH_IPCParcel_RewindReadPosition(OHIPCParcel *parcel, uint32_t newReadPos)
```

**Description**

Resets the read position of the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object to the specified position. It is commonly used in scenarios where data needs to be parsed repeatedly.

- The read position pointer moves to the position specified by newReadPos, which must be within the range [0, current data size].
- The read data remains unchanged.
- Subsequent read operations start reading data from the new position.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| uint32_t newReadPos | New read position, in the range [0, current data size], in bytes. If the value is out of range, OH_IPC_CHECK_PARAM_ERROR is returned. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. |

#### OH_IPCParcel_RewindWritePosition()

```
int OH_IPCParcel_RewindWritePosition(OHIPCParcel *parcel, uint32_t newWritePos)
```

**Description**

Resets the write position of the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object to the specified position. It is commonly used in scenarios such as correcting erroneous preceding data after writing, performing partial data rewriting, and undoing some write operations.

- Moves the write pointer to the position specified by newWritePos, which must be within the range [0, current data size].
- Resetting the position may cause some data to be overwritten or become invalid, so use it with caution.
- Subsequent write operations start writing data from the new position.
- Resetting the write position does not affect the read position.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| uint32_t newWritePos | New write position, in the range [0, current data size], in bytes. Returns OH_IPC_CHECK_PARAM_ERROR if the value is out of range. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. |

#### OH_IPCParcel_WriteInt8()

```
int OH_IPCParcel_WriteInt8(OHIPCParcel *parcel, int8_t value)
```

**Description**

Writes an int8_t value to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with the OH_IPCParcel_ReadInt8() method.
- Call sequence: call OH_IPCParcel_WriteInt8() to write data first, and then the receiving end calls OH_IPCParcel_ReadInt8() to read data.
- The write activation is subject to the total IPC serialization size limit (see OH_IPCParcel_Create()).

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| int8_t value | int8_t data value to write, used for data serialization in IPC communication. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadInt8()

```
int OH_IPCParcel_ReadInt8(const OHIPCParcel *parcel, int8_t *value)
```

**Description**

Reads an int8_t value from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pairs with the OH_IPCParcel_WriteInt8() method.
- If the methods are not used in pairs in the order in which the data is written to the parcel, it may cause read failure or activation errors.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| int8_t *value | Pointer to the int8_t data read, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_READ_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the read operation fails. |

#### OH_IPCParcel_WriteInt16()

```
int OH_IPCParcel_WriteInt16(OHIPCParcel *parcel, int16_t value)
```

**Description**

Writes an int16_t value to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with OH_IPCParcel_ReadInt16().
- Call sequence: call OH_IPCParcel_WriteInt16() to write the data first, and then the receiving end calls OH_IPCParcel_ReadInt16() to read the data.
- The write activation is subject to the total IPC serialization size limit (see OH_IPCParcel_Create()).

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| int16_t value | int16_t data value to write, used for IPC communication data serialization. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadInt16()

```
int OH_IPCParcel_ReadInt16(const OHIPCParcel *parcel, int16_t *value)
```

**Description**

Reads an int16_t value from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pairs with the OH_IPCParcel_WriteInt16() method.
- If the methods are not used in pairs in the order in which the data is written to the parcel, read failure or activation errors may occur.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| int16_t *value | Pointer used to store the read int16_t data, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_READ_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the read operation fails. |

#### OH_IPCParcel_WriteInt32()

```
int OH_IPCParcel_WriteInt32(OHIPCParcel *parcel, int32_t value)
```

**Description**

Writes an int32_t value to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with OH_IPCParcel_ReadInt32().
- Call sequence: first call OH_IPCParcel_WriteInt32() to write data, and then the receiving end calls OH_IPCParcel_ReadInt32() to read data.
- The write activation is subject to the IPC total serialization size limit (see OH_IPCParcel_Create()).

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| int32_t value | int32_t data value to write, used for IPC communication data serialization. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadInt32()

```
int OH_IPCParcel_ReadInt32(const OHIPCParcel *parcel, int32_t *value)
```

**Description**

Reads an int32_t value from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with OH_IPCParcel_WriteInt32().
- If the methods are not used in pairs in the order in which the data is written to the parcel, read failure or activation errors may occur.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| int32_t *value | Pointer used to store the read int32_t data, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_READ_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the read operation fails. |

#### OH_IPCParcel_WriteInt64()

```
int OH_IPCParcel_WriteInt64(OHIPCParcel *parcel, int64_t value)
```

**Description**

Writes an int64_t value to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with OH_IPCParcel_ReadInt64().
- Calling sequence: call OH_IPCParcel_WriteInt64() to write data first, and then the receiving end calls OH_IPCParcel_ReadInt64() to read data.
- The write activation is subject to the IPC total serialization size limit (see OH_IPCParcel_Create()).

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| int64_t value | int64_t data value to write, used for IPC communication data serialization. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadInt64()

```
int OH_IPCParcel_ReadInt64(const OHIPCParcel *parcel, int64_t *value)
```

**Description**

Reads an int64_t value from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with OH_IPCParcel_WriteInt64().
- If the methods are not used in pairs in the order in which the data is written to the parcel, read failure or activation errors may occur.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| int64_t *value | Pointer used to store the read int64_t data, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_READ_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the read operation fails. |

#### OH_IPCParcel_WriteUint8()

```
int OH_IPCParcel_WriteUint8(OHIPCParcel *parcel, uint8_t value)
```

**Description**

Writes a uint8_t value to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with the OH_IPCParcel_ReadUint8() method.
- Calling sequence: first call OH_IPCParcel_WriteUint8() to write data, and then the receiving end calls OH_IPCParcel_ReadUint8() to read data.
- Write activation is subject to the IPC total serialization size limit (see OH_IPCParcel_Create()).

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| uint8_t value | uint8_t data value to write, used for IPC communication data serialization. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadUint8()

```
int OH_IPCParcel_ReadUint8(const OHIPCParcel *parcel, uint8_t *value)
```

**Description**

Reads a uint8_t value from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with the OH_IPCParcel_WriteUint8() method.
- If not used in pairs in the order in which they were written to the parcel, may cause read failure or activation errors.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| uint8_t *value | Pointer to the uint8_t data read, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_READ_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the read operation fails. |

#### OH_IPCParcel_WriteUint16()

```
int OH_IPCParcel_WriteUint16(OHIPCParcel *parcel, uint16_t value)
```

**Description**

Writes a uint16_t value to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with the OH_IPCParcel_ReadUint16() method.
- Calling sequence: first call OH_IPCParcel_WriteUint16() to write data, and then the receiving end calls OH_IPCParcel_ReadUint16() to read data.
- Write activation is subject to the IPC total serialization size limit (see OH_IPCParcel_Create()).

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| uint16_t value | uint16_t data value to write, used for IPC communication data serialization. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadUint16()

```
int OH_IPCParcel_ReadUint16(const OHIPCParcel *parcel, uint16_t *value)
```

**Description**

Reads a uint16_t value from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with the OH_IPCParcel_WriteUint16() method.
- If not used in pairs in the order in which they were written to the parcel, may cause read failure or activation errors.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| uint16_t *value | Pointer used to store the read uint16_t data, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_READ_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the read operation fails. |

#### OH_IPCParcel_WriteUint32()

```
int OH_IPCParcel_WriteUint32(OHIPCParcel *parcel, uint32_t value)
```

**Description**

Writes a uint32_t value to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with the OH_IPCParcel_ReadUint32() method.
- Calling order: first call OH_IPCParcel_WriteUint32() to write data, then the receiving end calls OH_IPCParcel_ReadUint32() to read data.
- Write activation is subject to the IPC total serialization size limit (see OH_IPCParcel_Create()).

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| uint32_t value | uint32_t data value to write, used for IPC communication data serialization. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadUint32()

```
int OH_IPCParcel_ReadUint32(const OHIPCParcel *parcel, uint32_t *value)
```

**Description**

Reads a uint32_t value from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with the OH_IPCParcel_WriteUint32() method.
- If the methods are not used in pairs in the order in which the data is written to the parcel, read failure or activation errors may occur.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| uint32_t *value | Pointer used to store the read uint32_t data, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_READ_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the read operation fails. |

#### OH_IPCParcel_WriteUint64()

```
int OH_IPCParcel_WriteUint64(OHIPCParcel *parcel, uint64_t value)
```

**Description**

Writes a uint64_t value to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with the OH_IPCParcel_ReadUint64() method.
- Call sequence: first call OH_IPCParcel_WriteUint64() to write data, and then the receiving end calls OH_IPCParcel_ReadUint64() to read data.
- The write activation is subject to the total serialization size limit of IPC (see OH_IPCParcel_Create()).

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| uint64_t value | uint64_t data value to write, used for IPC communication data serialization. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadUint64()

```
int OH_IPCParcel_ReadUint64(const OHIPCParcel *parcel, uint64_t *value)
```

**Description**

Reads a uint64_t value from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with the OH_IPCParcel_WriteUint64() method.
- If the methods are not used in pairs in the order in which the data is written to the parcel, read failure or activation errors may occur.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 26.0.0

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| uint64_t *value | Pointer used to store the read uint64_t data, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_READ_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the read operation fails. |

#### OH_IPCParcel_WriteFloat()

```
int OH_IPCParcel_WriteFloat(OHIPCParcel *parcel, float value)
```

**Description**

Writes a float value to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with OH_IPCParcel_ReadFloat().
- Calling sequence: call OH_IPCParcel_WriteFloat() first to write data, and then the receiving end calls OH_IPCParcel_ReadFloat() to read data.
- The write activation is subject to the total serialization size limit of IPC (see OH_IPCParcel_Create()).

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| float value | Float data value to write, used for data serialization in IPC communication. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadFloat()

```
int OH_IPCParcel_ReadFloat(const OHIPCParcel *parcel, float *value)
```

**Description**

Reads a float value from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with the OH_IPCParcel_WriteFloat() method.
- If the methods are not used in pairs in the order in which the data is written to the parcel, read failure or activation errors may occur.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| float *value | Pointer to the float data read, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_READ_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the read operation fails. |

#### OH_IPCParcel_WriteDouble()

```
int OH_IPCParcel_WriteDouble(OHIPCParcel *parcel, double value)
```

**Description**

Writes a double value to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with OH_IPCParcel_ReadDouble().
- Call order: call OH_IPCParcel_WriteDouble() first to write the data, and then the receiving end calls OH_IPCParcel_ReadDouble() to read the data.
- The total size of the concatenated data must not exceed the IPC serialization limit (see OH_IPCParcel_Create()).

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| double value | Double data value to write, used for IPC communication data serialization. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadDouble()

```
int OH_IPCParcel_ReadDouble(const OHIPCParcel *parcel, double *value)
```

**Description**

Reads a double value from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with the OH_IPCParcel_WriteDouble() method.
- If the methods are not used in pairs in the order in which they are written to the parcel, it may cause read failure or data errors.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| double *value | Pointer to the activation for storing the read double data. It must not be empty. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_READ_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the read operation fails. |

#### OH_IPCParcel_WriteString()

```
int OH_IPCParcel_WriteString(OHIPCParcel *parcel, const char *str)
```

**Description**

Writes a string, including the string terminator, to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object.

- Must be used in pair with the OH_IPCParcel_ReadString() method.
- Call order: call OH_IPCParcel_WriteString() first to write the data, and then the receiving end calls OH_IPCParcel_ReadString() to read the data.
- The total size of the concatenated data must not exceed the IPC serialization limit (see OH_IPCParcel_Create()).
- The string data is serialized and stored in the Parcel object, and the caller does not need to manage it.
- Encoding note: the string must be valid UTF-8 or ASCII encoding.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| const char *str | String to be written, which is used for string activation transfer in IPC communication. It must not be empty. The length range is [0, 204800], in bytes (excluding the terminator; the actual number of bytes written is length + 1). |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadString()

```
const char* OH_IPCParcel_ReadString(const OHIPCParcel *parcel)
```

**Description**

Reads a string from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. The user can obtain the string length by using strlen.

- It must be used in pair with the OH_IPCParcel_WriteString() method.
- If the methods are not used in pairs in the order in which they are written to the parcel, it may cause read failure or data errors.
- The memory of the returned string is managed by the Parcel object and does not need to be released by the caller.
- The validity of the string is bound to the parcel object. The string becomes invalid after the parcel is destroyed.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| const char* | Returns the address of the string read if the operation is successful; returns NULL if the operation fails or invalid parameters are found. |

#### OH_IPCParcel_WriteBuffer()

```
int OH_IPCParcel_WriteBuffer(OHIPCParcel *parcel, const uint8_t *buffer, int32_t len)
```

**Description**

Writes memory data of the specified length to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. This is often used to write binary data, image data, custom structs, and shared memory contents.

- Must be used in pair with OH_IPCParcel_ReadBuffer().
- Call order: call OH_IPCParcel_WriteBuffer() first to write the data, and then the receiving end calls OH_IPCParcel_ReadBuffer() to read the data.
- The written data is subject to the total IPC serialization size limit (see OH_IPCParcel_Create()).
- The memory data is serialized and stored in the Parcel object.
- The buffer must be allocated with sufficient memory space in advance and be valid. If it is null, a parameter error is returned.
- After the write is complete, the buffer memory is managed by the caller. The Parcel stores a copy of the data internally, so the caller can release the buffer.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| const uint8_t *buffer | Start address of the buffer of the activation to be written. The buffer must not be empty and must have sufficient buffer space allocated in advance. |
| int32_t len | Length of the activation to be written, in bytes. Value range: [1, number of writable bytes of the parcel]. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadBuffer()

```
const uint8_t* OH_IPCParcel_ReadBuffer(const OHIPCParcel *parcel, int32_t len)
```

**Description**

Reads memory data of the specified length from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. This is often used to read binary data, image data, custom structs, and shared memory contents.

- Must be used in pair with OH_IPCParcel_WriteBuffer().
- If the methods are not used in pairs in the order in which the data was written to the Parcel, read failure or data errors may occur.
- Returns a pointer to the data stored inside the Parcel object.
- The returned memory is managed by the Parcel object and does not need to be released by the caller.
- Lifecycle: The validity of the data is bound to the Parcel object; the data becomes invalid after the Parcel is destroyed.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| int32_t len | Length of the activation to read, in bytes. The value range is [0, the remaining readable bytes of the parcel]. |

**Returns**

| Type | Description |
| --- | --- |
| const uint8_t* | Returns the memory address read if the operation is successful; returns NULL if invalid parameters are found or **len** exceeds the remaining readable bytes of **parcel**. |

#### OH_IPCParcel_WriteRemoteStub()

```
int OH_IPCParcel_WriteRemoteStub(OHIPCParcel *parcel, const OHIPCRemoteStub *stub)
```

**Description**

Writes an [OHIPCRemoteStub](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcremotestub) object to an [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. It is commonly used for cross-process passing of service objects, implementing server-side remote calls in IPC, and sharing service objects.

- Must be used in pair with OH_IPCParcel_ReadRemoteStub().
- Call sequence: first call OH_IPCParcel_WriteRemoteStub() to write the Stub object, and then the receiving side calls OH_IPCParcel_ReadRemoteStub() to read it.
- The write activation is subject to the IPC total serialization size limit (see OH_IPCParcel_Create()).
- Writes the reference information of the OHIPCRemoteStub object into the OHIPCParcel object, and the write position automatically advances.
- The reference information of the Stub object is serialized and stored.
- Object validity: stub cannot be null and must be a valid OHIPCRemoteStub object pointer; otherwise, a parameter error is returned.
- Reference management: after writing, the reference count of the Stub object increases, so ensure that the lifecycle of the Stub object is sufficient.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| const [OHIPCRemoteStub](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcremotestub) *stub | Pointer to the OHIPCRemoteStub object to be written, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadRemoteStub()

```
OHIPCRemoteStub* OH_IPCParcel_ReadRemoteStub(const OHIPCParcel *parcel)
```

**Description**

Reads an [OHIPCRemoteStub](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcremotestub) object from an [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. Commonly used for cross-process receiving of service objects, implementing server-side remote calls in IPC, and sharing service objects.

- Must be used in pair with OH_IPCParcel_WriteRemoteStub().
- If the functions are not used in pairs in the order in which they are written to the parcel, the receiving end cannot correctly obtain the Stub object reference, which affects the establishment of IPC communication.
- Reads the reference information of the Stub object from the current read position, and the read position automatically advances.
- Returns the pointer to the OHIPCRemoteStub object.
- The lifecycle of the returned Stub object pointer is managed by the IPC framework, and the caller does not need to destroy it manually. During use, ensure that the corresponding Parcel object is valid.
- The receiving end obtains the Stub object passed by the server through this API to establish IPC communication.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OHIPCRemoteStub](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcremotestub)* | Return on success: pointer to the OHIPCRemoteStub object; return on failure: NULL. |

#### OH_IPCParcel_WriteRemoteProxy()

```
int OH_IPCParcel_WriteRemoteProxy(OHIPCParcel *parcel, const OHIPCRemoteProxy *proxy)
```

**Description**

Writes an [OHIPCRemoteProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcremoteproxy) object into the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. It is commonly used for passing proxy objects across processes, implementing remote calls of IPC clients, sharing proxy objects, and other scenarios.

- This function must be used in pair with OH_IPCParcel_ReadRemoteProxy().
- Call sequence: first call OH_IPCParcel_WriteRemoteProxy() to write the Proxy object, and then the receiving side calls OH_IPCParcel_ReadRemoteProxy() to read it.
- The write activation is subject to the IPC total serialization size limit (see OH_IPCParcel_Create()).
- Writes the reference information of the OHIPCRemoteProxy object into the OHIPCParcel object.
- The reference information of the Proxy object is serialized and stored.
- Object validity: proxy cannot be null and must be a valid pointer to an OHIPCRemoteProxy object; otherwise, a parameter error is returned.
- Reference management: after writing, the reference count of the Proxy object increases, so ensure that the lifecycle of the Proxy object is sufficient.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| const [OHIPCRemoteProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcremoteproxy) *proxy | Pointer to the OHIPCRemoteProxy object to be written, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadRemoteProxy()

```
OHIPCRemoteProxy* OH_IPCParcel_ReadRemoteProxy(const OHIPCParcel *parcel)
```

**Description**

Reads an [OHIPCRemoteProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcremoteproxy) object from an [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. Commonly used for receiving proxy objects across processes, implementing remote calls of IPC clients, sharing proxy objects, and other scenarios.

- This function must be used in pair with OH_IPCParcel_WriteRemoteProxy().
- If the functions are not called in sequence or the calls are not properly paired, the receiving end cannot correctly obtain the reference to the Proxy object, which affects the establishment of IPC communication.
- Reads the reference information of the Proxy object from the current read position.
- Returns the pointer to the OHIPCRemoteProxy object.
- The lifecycle of the returned Proxy object pointer is managed by the IPC framework, and the caller does not need to destroy it manually. During use, ensure that the corresponding Parcel object remains valid.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| [OHIPCRemoteProxy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel-ohipcremoteproxy)* | Return on success: pointer to the OHIPCRemoteProxy object; return on failure: NULL. |

#### OH_IPCParcel_WriteFileDescriptor()

```
int OH_IPCParcel_WriteFileDescriptor(OHIPCParcel *parcel, int32_t fd)
```

**Description**

Writes a file descriptor to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. It is commonly used for cross-process passing of file handles, shared buffer file descriptors, pipe file descriptors, and other scenarios.

- It must be used in pair with OH_IPCParcel_ReadFileDescriptor().
- Call sequence: First call OH_IPCParcel_WriteFileDescriptor() to write the file descriptor, and then the receiving side calls OH_IPCParcel_ReadFileDescriptor() to read it.
- The write activation is subject to the total serialization size limit of IPC (see OH_IPCParcel_Create()).
- Writes a copy of the file descriptor to the OHIPCParcel object.
- The file descriptor information is serialized and stored.
- File descriptor validity: fd must be a valid non-negative integer file descriptor.
- Resource management: After writing, the original file descriptor is still managed by the caller and must be closed by the caller.
- Permission passing: The file descriptor obtained by the receiving end inherits the access permission of the original file descriptor.
- System limitation: File descriptor transfer is subject to system limitations, and some special file descriptors may not be transferable.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| int32_t fd | File descriptor to be written. Value range: a valid file descriptor, which is a non-negative integer. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadFileDescriptor()

```
int OH_IPCParcel_ReadFileDescriptor(const OHIPCParcel *parcel, int32_t *fd)
```

**Description**

Reads a file descriptor from an [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object. It is commonly used for cross-process receiving of file handles, shared buffer file descriptors, pipe file descriptors, and other scenarios.

- It must be used in pair with OH_IPCParcel_WriteFileDescriptor().
- If the functions are not called in sequence or the calls are not properly paired, the receiving end cannot obtain the correct file descriptor, which affects cross-process file sharing and access.
- Returns a new valid file descriptor.
- The new file descriptor points to the same resource as the original file and inherits the access permissions of the original file descriptor.
- The file descriptor read must be managed by the receiver and should be closed after use.
- The returned file descriptor should be checked for validity (a non-negative value).
- The lifecycle of the file descriptor is independent of the Parcel object.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| int32_t *fd | Pointer to the storage for the read file descriptor, which cannot be null. Before reading, ensure that valid file descriptor data has been written to the parcel. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_READ_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the read operation fails. |

#### OH_IPCParcel_Append()

```
int OH_IPCParcel_Append(OHIPCParcel *parcel, const OHIPCParcel *data)
```

**Description**

Concatenates the data of [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) objects. It is commonly used in scenarios such as merging data of multiple Parcels, assembling data packets, and merging segmented write data.

- Copies the data in the source OHIPCParcel object (data) and appends it to the current write position of the target OHIPCParcel object (parcel).
- The read position and content of the source OHIPCParcel object remain unchanged.
- The concatenated data is subject to the IPC serialization size limit (see OH_IPCParcel_Create()).
- The buffer of the appended data is managed by the target OHIPCParcel object.
- Neither the parcel nor the data parameter can be null; otherwise, a parameter error is returned.
- Both parameters must be valid objects created by OH_IPCParcel_Create().

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *data | Pointer to the source OHIPCParcel object, which cannot be null. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the concatenation fails. |

#### OH_IPCParcel_WriteInterfaceToken()

```
int OH_IPCParcel_WriteInterfaceToken(OHIPCParcel *parcel, const char *token)
```

**Description**

Writes an API descriptor to the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object for API identity verification. It is commonly used in security verification scenarios in IPC communication, for example, preventing malicious processes from sending forged requests, ensuring that messages are sent to the correct service API, and distinguishing different API calls in a multi-API service.

- It must be used in pairs with OH_IPCParcel_ReadInterfaceToken().
- Calling sequence: first call OH_IPCParcel_WriteInterfaceToken() to write the interface descriptor, and then the receiving end calls OH_IPCParcel_ReadInterfaceToken() to read and verify it.
- The written data is subject to the IPC serialization size limit (see OH_IPCParcel_Create()).
- The interface descriptor data is serialized and stored in the Parcel object.
- It is recommended to write the interface descriptor before writing other request data.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| const char *token | API descriptor information to be written, which must not be empty. An API descriptor is usually the fully qualified name or a unique identifier string of an API, used for API identity verification. The string length ranges from (0, the remaining writable space of the parcel], in bytes. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_WRITE_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the write operation fails. |

#### OH_IPCParcel_ReadInterfaceToken()

```
int OH_IPCParcel_ReadInterfaceToken(const OHIPCParcel *parcel, char **token, int32_t *len, OH_IPC_MemAllocator allocator)
```

**Description**

Reads the interface descriptor information from the [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) object, which is used for interface identity verification.

- It must be used in pairs with OH_IPCParcel_WriteInterfaceToken().
- If the functions are not called in sequence or not used in pairs, API identity verification fails, and the request may be rejected or sent to the wrong API.
- It is recommended to verify the interface descriptor before processing the request.
- The token memory is allocated by the user-provided allocator and must be released after use.
- Even if the function returns a failure, check whether token is non-null and release it proactively; otherwise, a memory leak may occur.
- Returns the descriptor address and length.

**System capability**: SystemCapability.Communication.IPC.Core

**Since**: 12

**Parameters**

| Name | Description |
| --- | --- |
| const [OHIPCParcel](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ohipcparcel) *parcel | Pointer to the OHIPCParcel object, which cannot be null. |
| char **token | Address of the buffer used to store the API descriptor information. The buffer is allocated by the allocator provided by the user and must be released after use. It must not be empty. |
| int32_t *len | Length of the read interface descriptor (including the terminator), in bytes. It cannot be null. |
| [OH_IPC_MemAllocator()](#oh_ipc_memallocator) allocator | Buffer allocator specified by the user, used to allocate the buffer for the token. It must not be empty. |

**Returns**

| Type | Description |
| --- | --- |
| int | Returns [OH_IPC_ErrorCode#OH_IPC_SUCCESS](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the operation is successful. Returns [OH_IPC_ErrorCode#OH_IPC_CHECK_PARAM_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if invalid parameters are found. Returns [OH_IPC_ErrorCode#OH_IPC_PARCEL_READ_ERROR](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-ipc-error-code-h#oh_ipc_errorcode) if the read operation fails. |
