---
title: "Connectivity Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-connectivitykit-5111
fileName: js-apidiff-connectivitykit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Connectivity Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code deleted | Class Name: socket; API declaration: function sppWriteAsync(clientSocket: number, data: ArrayBuffer): Promise<void>; Difference: 401 | Class Name: socket; API declaration: function sppWriteAsync(clientSocket: number, data: ArrayBuffer): Promise<void>; Difference: NA | api/@ohos.bluetooth.socket.d.ts |
| Error code deleted | Class Name: socket; API declaration: function sppReadAsync(clientSocket: number): Promise<ArrayBuffer>; Difference: 401 | Class Name: socket; API declaration: function sppReadAsync(clientSocket: number): Promise<ArrayBuffer>; Difference: NA | api/@ohos.bluetooth.socket.d.ts |
| Error code deleted | Class Name: HceService; API declaration: off(type: 'hceCmd', callback?: AsyncCallback<number[]>): void; Difference: 401 | Class Name: HceService; API declaration: off(type: 'hceCmd', callback?: AsyncCallback<number[]>): void; Difference: NA | api/@ohos.nfc.cardEmulation.d.ts |
| Error code deleted | Class Name: omapi; API declaration: function on(type: 'stateChanged', callback: Callback<ServiceState>): void; Difference: 401 | Class Name: omapi; API declaration: function on(type: 'stateChanged', callback: Callback<ServiceState>): void; Difference: NA | api/@ohos.secureElement.d.ts |
| Error code deleted | Class Name: omapi; API declaration: function off(type: 'stateChanged', callback?: Callback<ServiceState>): void; Difference: 401 | Class Name: omapi; API declaration: function off(type: 'stateChanged', callback?: Callback<ServiceState>): void; Difference: NA | api/@ohos.secureElement.d.ts |
| Error code deleted | Class Name: IsoDepTag; API declaration: isExtendedApduSupported(): Promise<boolean>; Difference: 3100205 | Class Name: IsoDepTag; API declaration: isExtendedApduSupported(): Promise<boolean>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: NdefTag; API declaration: readNdef(): Promise<NdefMessage>; Difference: 3100205 | Class Name: NdefTag; API declaration: readNdef(): Promise<NdefMessage>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: NdefTag; API declaration: writeNdef(msg: NdefMessage): Promise<void>; Difference: 3100205 | Class Name: NdefTag; API declaration: writeNdef(msg: NdefMessage): Promise<void>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: NdefTag; API declaration: setReadOnly(): Promise<void>; Difference: 3100205 | Class Name: NdefTag; API declaration: setReadOnly(): Promise<void>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: MifareClassicTag; API declaration: authenticateSector(sectorIndex: number, key: number[], isKeyA: boolean): Promise<void>; Difference: 3100205 | Class Name: MifareClassicTag; API declaration: authenticateSector(sectorIndex: number, key: number[], isKeyA: boolean): Promise<void>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: MifareClassicTag; API declaration: readSingleBlock(blockIndex: number): Promise<number[]>; Difference: 3100205 | Class Name: MifareClassicTag; API declaration: readSingleBlock(blockIndex: number): Promise<number[]>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: MifareClassicTag; API declaration: writeSingleBlock(blockIndex: number, data: number[]): Promise<void>; Difference: 3100205 | Class Name: MifareClassicTag; API declaration: writeSingleBlock(blockIndex: number, data: number[]): Promise<void>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: MifareClassicTag; API declaration: incrementBlock(blockIndex: number, value: number): Promise<void>; Difference: 3100205 | Class Name: MifareClassicTag; API declaration: incrementBlock(blockIndex: number, value: number): Promise<void>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: MifareClassicTag; API declaration: decrementBlock(blockIndex: number, value: number): Promise<void>; Difference: 3100205 | Class Name: MifareClassicTag; API declaration: decrementBlock(blockIndex: number, value: number): Promise<void>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: MifareClassicTag; API declaration: transferToBlock(blockIndex: number): Promise<void>; Difference: 3100205 | Class Name: MifareClassicTag; API declaration: transferToBlock(blockIndex: number): Promise<void>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: MifareClassicTag; API declaration: restoreFromBlock(blockIndex: number): Promise<void>; Difference: 3100205 | Class Name: MifareClassicTag; API declaration: restoreFromBlock(blockIndex: number): Promise<void>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: MifareUltralightTag; API declaration: readMultiplePages(pageIndex: number): Promise<number[]>; Difference: 3100205 | Class Name: MifareUltralightTag; API declaration: readMultiplePages(pageIndex: number): Promise<number[]>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: MifareUltralightTag; API declaration: writeSinglePage(pageIndex: number, data: number[]): Promise<void>; Difference: 3100205 | Class Name: MifareUltralightTag; API declaration: writeSinglePage(pageIndex: number, data: number[]): Promise<void>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: NdefFormatableTag; API declaration: format(message: NdefMessage): Promise<void>; Difference: 3100205 | Class Name: NdefFormatableTag; API declaration: format(message: NdefMessage): Promise<void>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: NdefFormatableTag; API declaration: formatReadOnly(message: NdefMessage): Promise<void>; Difference: 3100205 | Class Name: NdefFormatableTag; API declaration: formatReadOnly(message: NdefMessage): Promise<void>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: BarcodeTag; API declaration: getBarcode(): Promise<ArrayBuffer>; Difference: 3100205 | Class Name: BarcodeTag; API declaration: getBarcode(): Promise<ArrayBuffer>; Difference: NA | api/tag/nfctech.d.ts |
| Error code deleted | Class Name: TagSession; API declaration: transmit(data: number[]): Promise<number[]>; Difference: 3100205 | Class Name: TagSession; API declaration: transmit(data: number[]): Promise<number[]>; Difference: NA | api/tag/tagSession.d.ts |
| API added | NA | Class Name: a2dp; API declaration: interface CodecInfoList Difference: interface CodecInfoList | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecInfoList; API declaration: codecType: CodecType; Difference: codecType: CodecType; | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecInfoList; API declaration: codecBitsPerSampleArray: CodecBitsPerSample[]; Difference: codecBitsPerSampleArray: CodecBitsPerSample[]; | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecInfoList; API declaration: codecChannelModeArray: CodecChannelMode[]; Difference: codecChannelModeArray: CodecChannelMode[]; | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecInfoList; API declaration: codecSampleRateArray: CodecSampleRate[]; Difference: codecSampleRateArray: CodecSampleRate[]; | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecInfoList; API declaration: codecBitRateArray: CodecBitRate[]; Difference: codecBitRateArray: CodecBitRate[]; | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecInfoList; API declaration: codecFrameLengthArray: CodecFrameLength[]; Difference: codecFrameLengthArray: CodecFrameLength[]; | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: a2dp; API declaration: enum CodecBitRate Difference: enum CodecBitRate | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecBitRate; API declaration: CODEC_BIT_RATE_96000 = 0 Difference: CODEC_BIT_RATE_96000 = 0 | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecBitRate; API declaration: CODEC_BIT_RATE_128000 = 1 Difference: CODEC_BIT_RATE_128000 = 1 | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecBitRate; API declaration: CODEC_BIT_RATE_192000 = 2 Difference: CODEC_BIT_RATE_192000 = 2 | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecBitRate; API declaration: CODEC_BIT_RATE_256000 = 3 Difference: CODEC_BIT_RATE_256000 = 3 | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecBitRate; API declaration: CODEC_BIT_RATE_320000 = 4 Difference: CODEC_BIT_RATE_320000 = 4 | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecBitRate; API declaration: CODEC_BIT_RATE_480000 = 5 Difference: CODEC_BIT_RATE_480000 = 5 | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecBitRate; API declaration: CODEC_BIT_RATE_640000 = 6 Difference: CODEC_BIT_RATE_640000 = 6 | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecBitRate; API declaration: CODEC_BIT_RATE_960000 = 7 Difference: CODEC_BIT_RATE_960000 = 7 | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecBitRate; API declaration: CODEC_BIT_RATE_ABR = 8 Difference: CODEC_BIT_RATE_ABR = 8 | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: a2dp; API declaration: enum CodecFrameLength Difference: enum CodecFrameLength | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecFrameLength; API declaration: CODEC_FRAME_LENGTH_5MS = 0 Difference: CODEC_FRAME_LENGTH_5MS = 0 | api/@ohos.bluetooth.a2dp.d.ts |
| API added | NA | Class Name: CodecFrameLength; API declaration: CODEC_FRAME_LENGTH_10MS = 1 Difference: CODEC_FRAME_LENGTH_10MS = 1 | api/@ohos.bluetooth.a2dp.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: CodecInfo; API declaration: codecBitRate?: CodecBitRate; Difference: codecBitRate?: CodecBitRate; | api/@ohos.bluetooth.a2dp.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: CodecInfo; API declaration: codecFrameLength?: CodecFrameLength; Difference: codecFrameLength?: CodecFrameLength; | api/@ohos.bluetooth.a2dp.d.ts |
