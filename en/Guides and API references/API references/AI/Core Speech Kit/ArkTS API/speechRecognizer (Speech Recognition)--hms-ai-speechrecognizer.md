---
title: "speechRecognizer (Speech Recognition)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-speechrecognizer
fileName: hms-ai-speechrecognizer
lang: en
section: "Guides and API references > API references > AI > Core Speech Kit > ArkTS API"
updated: "2026-12-02 11:53:36"
---
# speechRecognizer (Speech Recognition)

This module converts speech into text so that users can interact with their devices in real time through speech.

Currently, this service is available only in Chinese and supports only the offline model.

**Since:** 4.1.0(11)

#### Modules to Import

```
import { speechRecognizer } from '@kit.CoreSpeechKit';
```

#### speechRecognizer.createEngine

createEngine(createEngineParams: CreateEngineParams, callback: AsyncCallback<SpeechRecognitionEngine>): void

Creates a **SpeechRecognitionEngine** instance and initializes the engine. This API returns the result asynchronously through a callback.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| createEngineParams | [CreateEngineParams](#createengineparams) | Yes | Parameters for creating an engine instance. |
| callback | [AsyncCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#asynccallback)<[SpeechRecognitionEngine](#speechrecognitionengine)> | Yes | Callback function that returns the **engine** instance created. |

**Error codes:**

For details about the error codes, please refer to [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 1002200001 | Create engine failed. |
| 1002200006 | The engine of SpeechRecognition is busy. |
| 1002200008 | The engine of SpeechRecognition is being destroyed. |
| 1002200009 | Internal Service Error. Applicable versions: 5.1.0(18)+ |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;

// Set the parameters for creating an engine.
let extraParams: Record<string, Object> = { 'locate': 'CN', 'recognizerMode': 'short' };
let initParamsInfo: speechRecognizer.CreateEngineParams = {
  language: 'zh-CN',
  online: 1,
  extraParams: extraParams
};

// Call the createEngine method.
speechRecognizer.createEngine(initParamsInfo, (err: BusinessError, speechRecognitionEngine:
speechRecognizer.SpeechRecognitionEngine) => {
  if (!err) {
    // Receive the instance for engine creation.
    asrEngine = speechRecognitionEngine;
  } else {
      // Error code 1002200001: Engine creation fails due to reasons like unsupported language or mode, initialization timeout, or non-existent resources.
      // Error code 1002200006: Engine creation fails because the engine is busy. This error is usually triggered when multiple apps are calling the speech recognition engine simultaneously.
      // Error code 1002200008 will be returned when the engine cannot be created. Cause: The engine has been destroyed.
      console.error(`Failed to create engine. Code: ${err.code}, message: ${err.message}.`);
  }
});

@Entry
@Component
struct Page {

  build() {
    // ...
  }
}
```

#### speechRecognizer.createEngine

createEngine(createEngineParams: CreateEngineParams): Promise<SpeechRecognitionEngine>

Creates a **SpeechRecognitionEngine** instance and initializes the engine. This API returns the result asynchronously through a promise.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| createEngineParams | [CreateEngineParams](#createengineparams) | Yes | Parameters for creating an engine instance. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[SpeechRecognitionEngine](#speechrecognitionengine)> | Promise that returns the **engine** instance created. |

**Error codes:**

For details about the error codes, please refer to [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 1002200001 | Create engine failed. |
| 1002200006 | The engine of SpeechRecognition is busy. |
| 1002200008 | The engine of SpeechRecognition is being destroyed. |
| 1002200009 | Internal Service Error. Applicable versions: 5.1.0(18)+ |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;

// Set the parameters for creating an engine.
let extraParams: Record<string, Object> = { 'locate': 'CN', 'recognizerMode': 'short' };
let initParamsInfo: speechRecognizer.CreateEngineParams = {
  language: 'zh-CN',
  online: 1,
  extraParams: extraParams
};

// Call the createEngine method.
speechRecognizer.createEngine(initParamsInfo).then((speechRecognitionEngine: speechRecognizer.SpeechRecognitionEngine) => {
  // Receive the engine instance.
  asrEngine = speechRecognitionEngine;
  console.info(`Succeeded in creating engine.`);
}).catch((err: BusinessError) => {
  console.error(`Failed to create engine. Code: ${err.code}, message: ${err.message}.`);
});

@Entry
@Component
struct Page {

  build() {
    // ...
  }
}
```

#### SpeechRecognitionEngine

Speech recognition class, which is used to perform operations related to speech recognition. Before calling any API of **SpeechRecognitionEngine**, you need to create a [SpeechRecognitionEngine](#speechrecognitionengine) instance by using the [createEngine](#speechrecognizercreateengine) API.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

#### listLanguages

listLanguages(params: LanguageQuery, callback: AsyncCallback<Array<string>>): void

Queries the supported languages and returns the result asynchronously through a callback.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [LanguageQuery](#languagequery) | Yes | Request parameters for querying languages. |
| callback | [AsyncCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#asynccallback)<Array<string>> | Yes | Callback function that returns the query result. Currently, only Chinese is supported. The returned result is **['zh-CN']**. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1002200007 | The engine is not initialized. |
| 1002200009 | Internal Service Error. Applicable versions: 5.1.0(18)+ |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;

@Entry
@Component
struct Page {
  // Query language information. The result is returned through a callback.
  private queryLanguagesCallback() {
    // Set query parameters.
    let languageQuery: speechRecognizer.LanguageQuery = {
      sessionId: '123456'
    };
    // Call the **listLanguages** method.
    asrEngine?.listLanguages(languageQuery, (err: BusinessError, languages: Array<string>) => {
      if (!err) {
        // Receive information about the supported languages.
        console.info(`Succeeded in listing languages, result: ${JSON.stringify(languages)}.`);
      } else {
        console.error(`Failed to list languages. Code: ${err.code}, message: ${err.message}.`);
      }
    });
  }

  build() {
    // ...
  }
}
```

#### listLanguages

listLanguages(params: LanguageQuery): Promise<Array<string>>

Queries the supported languages and returns the result asynchronously through a promise.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [LanguageQuery](#languagequery) | Yes | Request parameters for querying languages. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<Array<string>> | Promise that returns the query result. Currently, only Chinese is supported. The returned result is **['zh-CN']**. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1002200007 | The engine is not initialized. |
| 1002200009 | Internal Service Error. Applicable versions: 5.1.0(18)+ |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Set query parameters.
let languageQuery: speechRecognizer.LanguageQuery = {
  sessionId: '123456'
};

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .fontSize(20)
      .onClick( () => {
        // Call the listLanguages method to query the languages supported by the engine. The result is returned through a promise.
        asrEngine?.listLanguages(languageQuery).then((res: Array<string>) => {
          console.info(`Succeeded in listing languages, result: ${JSON.stringify(res)}.`);
        }).catch((err: BusinessError) => {
          console.error(`Failed to list languages. Code: ${err.code}, message: ${err.message}.`);
        });
      })
  }
}
```

#### setListener

setListener(listener: RecognitionListener): void

Sets the speech recognition callback. Before using other capabilities, you need to call **setListener** to set the callback.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [RecognitionListener](#recognitionlistener) | Yes | Callback object. All callback information during recognition is returned through this object. |

**Example**

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Create a callback object.
let setListener: speechRecognizer.RecognitionListener = {
  // Callback when the recognition is successful.
  onStart(sessionId: string, eventMessage: string) {
    console.info(`onStart, sessionId: ${sessionId} eventMessage: ${eventMessage}`);
  },
  // Event callback.
  onEvent(sessionId: string, eventCode: number, eventMessage: string) {
    console.info(`onEvent, sessionId: ${sessionId} eventCode: ${eventCode} eventMessage: ${eventMessage}`);
  },
  // Callback triggered when the recognition result is generated, including the intermediate and final results.
  onResult(sessionId: string, result: speechRecognizer.SpeechRecognitionResult) {
    console.info(`onResult, sessionId: ${sessionId} result: ${JSON.stringify(result)}`);
  },
  // Callback upon recognition completion.
  onComplete(sessionId: string, eventMessage: string) {
    console.info(`onComplete, sessionId: ${sessionId} eventMessage: ${eventMessage}`);
  },
  // Callback triggered when an error occurs. The error code is returned through this method.
  onError(sessionId: string, errorCode: number, errorMessage: string) {
    console.error(`onError, sessionId: ${sessionId} errorCode: ${errorCode} errorMessage: ${errorMessage}`);
  }
};

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Set callback methods.
        asrEngine?.setListener(setListener);
      })
  }
}
```

#### startListening

startListening(params: StartParams): void

Starts speech recognition.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [StartParams](#startparams) | Yes | Parameters for starting speech recognition, including the session ID and audio configuration. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1002200002 | Start listening failed. |
| 1002200007 | The engine is not initialized. |

**Example**

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Set parameters for starting recognition.
let recognizerParams: speechRecognizer.StartParams = {
  sessionId: '123456',
  audioInfo: { audioType: 'pcm', sampleRate: 16000, soundChannel: 1, sampleBit: 16 }
};

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Call the method for starting recognition.
        asrEngine?.startListening(recognizerParams);
      })
  }
}
```

#### writeAudio

writeAudio(sessionId: string, audio: Uint8Array): void

Writes an audio stream. The maximum audio length is 60,000 ms. To ensure that the recognition result is received, call this API after [speechRecognizer.createEngine](#speechrecognizercreateengine), [speechRecognizer.createEngine](#speechrecognizercreateengine-1), [setListener](#setlistener), and [startListening](#startlistening) are called. Otherwise, the **writeAudio** method will fail to write data, or the callback after recognition cannot be received. If you are recording audio, you do not need to explicitly call **writeAudio**. If you are writing an audio stream file, you need to use Core File Kit APIs to cyclically read the file. For details, see [Development Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/speechrecognizer-guide#development-procedure).

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sessionId | string | Yes | Unique ID of a session. The value contains letters, digits, underscores (_), and hyphens (-) without any length limit. |
| audio | Uint8Array | Yes | Audio data to be recognized. Currently, the audio length can only be 640 bytes or 1280 bytes. The interval for sending each request must be 20 ms (when the length of the audio to be transmitted is 640 bytes) or 40 ms (when the length of the audio to be transmitted is 1280 bytes). |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1002200003 | Exceeded the maximum audio length supported. |
| 1002200007 | The engine is not initialized. |
| 1002200010 | Write audio failed because the start listening is failed. |

**Example**

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Set an independent session ID.
let sessionId: string = '123456';
let uint8Array: Uint8Array = new Uint8Array();
// Audio streams can be obtained in either of the following ways: 1. Obtain audio streams through recording. 2. Read audio streams from audio files.

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Write an audio stream. The audio stream length can only be 640 bytes or 1280 bytes.
        asrEngine?.writeAudio(sessionId, uint8Array);
      })
  }
}
```

#### finish

finish(sessionId: string): void

Ends recognition. To ensure that the callback can be triggered upon an event, call [setListener](#setlistener) first.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sessionId | string | Yes | Unique ID of a session. The value contains letters, digits, underscores (_), and hyphens (-) without any length limit. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1002200004 | Finish recognition failed. |
| 1002200007 | The engine is not initialized. |

**Example**

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Set an independent session ID.
let sessionId: string = '123456';
let uint8Array: Uint8Array = new Uint8Array();
// Audio streams can be obtained in either of the following ways: 1. Obtain audio streams through recording. 2. Read audio streams from audio files.

@Entry
@Component
struct Page {
  build() {
    Column(){
      Button()
        .id('Button')
        .onClick( () => {
          // Write an audio stream. The audio stream length can only be 640 bytes or 1280 bytes.
          asrEngine?.writeAudio(sessionId, uint8Array);
        })

      Button() {
        Text('finish')
          .fontColor(Color.White)
          .fontSize(20)
      }
      .type(ButtonType.Capsule)
      .backgroundColor('#0x317AE7')
      .width('80%')
      .height(50)
      .margin(10)
      .onClick(() => {
        // End recognition.
        asrEngine?.finish(sessionId);
      })
    }
  }
}
```

#### cancel

cancel(sessionId: string): void

Cancels recognition. To ensure that the callback can be triggered upon an event, call [setListener](#setlistener) first.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sessionId | string | Yes | Unique ID of a session. The value contains letters, digits, underscores (_), and hyphens (-) without any length limit. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 401 | The parameter check failed. |
| 1002200005 | Cancel recognition failed. |
| 1002200007 | The engine is not initialized. |

**Example**

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Set an independent session ID.
let sessionId: string = '123456';
let uint8Array: Uint8Array = new Uint8Array();
// Audio streams can be obtained in either of the following ways: 1. Obtain audio streams through recording. 2. Read audio streams from audio files.

@Entry
@Component
struct Page {
  build() {
    Column(){
      Button()
        .id('Button')
        .onClick( () => {
          // Write an audio stream. The audio stream length can only be 640 bytes or 1280 bytes.
          asrEngine?.writeAudio(sessionId, uint8Array);
        })

      Button() {
        Text('cancel')
          .fontColor(Color.White)
          .fontSize(20)
      }
      .type(ButtonType.Capsule)
      .backgroundColor('#0x317AE7')
      .width('80%')
      .height(50)
      .margin(10)
      .onClick(() => {
        // Call the cancel method.
        asrEngine?.cancel('123456');
      })
    }
  }
}
```

#### isBusy

isBusy(): boolean

Checks whether the engine is busy.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Whether the service is busy. - **true**: The engine is busy. - **false**: The engine is not busy. |

**Error codes:**

For details about the error codes, please refer to [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 1002200007 | The engine is not initialized. |

**Example**

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Set an independent session ID.
let sessionId: string = '123456';
let uint8Array: Uint8Array = new Uint8Array();
// Audio streams can be obtained in either of the following ways: 1. Obtain audio streams through recording. 2. Read audio streams from audio files.

@Entry
@Component
struct Page {
  build() {
    Column() {
      Button()
        .id('Button')
        .onClick(() => {
          // Write an audio stream. The audio stream length can only be 640 bytes or 1280 bytes.
          asrEngine?.writeAudio(sessionId, uint8Array);
        })

      Button() {
        Text('isBusy')
          .fontColor(Color.White)
          .fontSize(20)
      }
      .type(ButtonType.Capsule)
      .backgroundColor('#0x317AE7')
      .width('80%')
      .height(50)
      .margin(10)
      .onClick(() => {
        // Call **isBusy**.
        let isBusy = asrEngine?.isBusy();
        console.info(`isBusy: ${isBusy}`);
      })
    }
  }
}
```

#### shutdown

shutdown(): void

Disables the engine to free up engine resources.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Example**

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Set an independent session ID.
let sessionId: string = '123456';
let uint8Array: Uint8Array = new Uint8Array();
// Audio streams can be obtained in either of the following ways: 1. Obtain audio streams through recording. 2. Read audio streams from audio files.

@Entry
@Component
struct Page {
  build() {
    Column() {
      Button()
        .id('Button')
        .onClick(() => {
          // Write an audio stream. The audio stream length can only be 640 bytes or 1280 bytes.
          asrEngine?.writeAudio(sessionId, uint8Array);
        })

      Button() {
        Text('shutdown')
          .fontColor(Color.White)
          .fontSize(20)
      }
      .type(ButtonType.Capsule)
      .backgroundColor('#0x317AE7')
      .width('80%')
      .height(50)
      .margin(10)
      .onClick(() => {
        // Call **shutdown**.
        asrEngine?.shutdown();
      })
    }
  }
}
```

#### RecognitionListener

Speech recognition callback object, which returns the status of the recognition process, such as the initiation and completion of recognition, and the beginning or end of the speech-to-text process.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

#### onStart

onStart(sessionId: string, eventMessage: string): void

Called when recognition starts.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sessionId | string | Yes | Unique ID of a session. The value contains letters, digits, underscores (_), and hyphens (-) without any length limit. |
| eventMessage | string | Yes | Message when recognition starts. The return value is a sentence that indicates the result of starting recognition, for example, "startListening success". |

**Example**

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Create a callback object.
let setListener: speechRecognizer.RecognitionListener = {
  // Callback when the recognition is successful.
  onStart(sessionId: string, eventMessage: string) {
    console.info(`onStart, sessionId: ${sessionId} eventMessage: ${eventMessage}`);
  },
  // Event callback.
  onEvent(sessionId: string, eventCode: number, eventMessage: string) {
    console.info(`onEvent, sessionId: ${sessionId} eventCode: ${eventCode} eventMessage: ${eventMessage}`);
  },
  // Callback triggered when the recognition result is generated, including the intermediate and final results.
  onResult(sessionId: string, result: speechRecognizer.SpeechRecognitionResult) {
    console.info(`onResult, sessionId: ${sessionId} result: ${JSON.stringify(result)}`);
  },
  // Callback upon recognition completion.
  onComplete(sessionId: string, eventMessage: string) {
    console.info(`onComplete, sessionId: ${sessionId} eventMessage: ${eventMessage}`);
  },
  // Callback triggered when an error occurs. The error code is returned through this method.
  onError(sessionId: string, errorCode: number, errorMessage: string) {
    console.error(`onError, sessionId: ${sessionId} errorCode: ${errorCode} errorMessage: ${errorMessage}`);
  },
}

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Set callback methods.
        asrEngine?.setListener(setListener);
      })
  }
}
```

#### onEvent

onEvent(sessionId: string, eventCode: number, eventMessage: string): void

Triggered when any event occurs during recognition, for example, when the speech-to-text process starts or ends. This method will be triggered when **vadBegin** or **vadEnd** occurs.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sessionId | string | Yes | Unique ID of a session. The value contains letters, digits, underscores (_), and hyphens (-) without any length limit. |
| eventCode | number | Yes | Event code. **1**: The speech-to-text process starts. **3**: The speech-to-text process ends. |
| eventMessage | string | Yes | Event message. The return value is a sentence that describes an event in the recognition process. - **speech started**: The speech-to-text process starts. - **speech stopped**: The speech-to-text process ends. |

**Example**

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Create a callback object.
let setListener: speechRecognizer.RecognitionListener = {
  // Callback when the recognition is successful.
  onStart(sessionId: string, eventMessage: string) {
    console.info(`onStart, sessionId: ${sessionId} eventMessage: ${eventMessage}`);
  },
  // Event callback.
  onEvent(sessionId: string, eventCode: number, eventMessage: string) {
    console.info(`onEvent, sessionId: ${sessionId} eventCode: ${eventCode} eventMessage: ${eventMessage}`);
  },
  // Callback triggered when the recognition result is generated, including the intermediate and final results.
  onResult(sessionId: string, result: speechRecognizer.SpeechRecognitionResult) {
    console.info(`onResult, sessionId: ${sessionId} result: ${JSON.stringify(result)}`);
  },
  // Callback upon recognition completion.
  onComplete(sessionId: string, eventMessage: string) {
    console.info(`onComplete, sessionId: ${sessionId} eventMessage: ${eventMessage}`);
  },
  // Callback triggered when an error occurs. The error code is returned through this method.
  onError(sessionId: string, errorCode: number, errorMessage: string) {
    console.error(`onError, sessionId: ${sessionId} errorCode: ${errorCode} errorMessage: ${errorMessage}`);
  },
}

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Set callback methods.
        asrEngine?.setListener(setListener);
      })
  }
}
```

#### onResult

onResult(sessionId: string, result: SpeechRecognitionResult): void

Called to return the intermediate result and final result of recognition.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sessionId | string | Yes | Unique ID of a session. The value contains letters, digits, underscores (_), and hyphens (-) without any length limit. |
| result | [SpeechRecognitionResult](#speechrecognitionresult) | Yes | Recognition result. |

**Example**

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Create a callback object.
let setListener: speechRecognizer.RecognitionListener = {
  // Callback when the recognition is successful.
  onStart(sessionId: string, eventMessage: string) {
    console.info(`onStart, sessionId: ${sessionId} eventMessage: ${eventMessage}`);
  },
  // Event callback.
  onEvent(sessionId: string, eventCode: number, eventMessage: string) {
    console.info(`onEvent, sessionId: ${sessionId} eventCode: ${eventCode} eventMessage: ${eventMessage}`);
  },
  // Callback triggered when the recognition result is generated, including the intermediate and final results.
  onResult(sessionId: string, result: speechRecognizer.SpeechRecognitionResult) {
    console.info(`onResult, sessionId: ${sessionId} result: ${JSON.stringify(result)}`);
  },
  // Callback upon recognition completion.
  onComplete(sessionId: string, eventMessage: string) {
    console.info(`onComplete, sessionId: ${sessionId} eventMessage: ${eventMessage}`);
  },
  // Callback triggered when an error occurs. The error code is returned through this method.
  onError(sessionId: string, errorCode: number, errorMessage: string) {
    console.error(`onError, sessionId: ${sessionId} errorCode: ${errorCode} errorMessage: ${errorMessage}`);
  }
}

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Set callback methods.
        asrEngine?.setListener(setListener);
      })
  }
}
```

#### onComplete

onComplete(sessionId: string, eventMessage: string): void

Called when recognition has been complete or the [finish](#finish) method is called to end recognition, to return the session ID and recognition completion message.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sessionId | string | Yes | Unique ID of a session. The value contains letters, digits, underscores (_), and hyphens (-) without any length limit. |
| eventMessage | string | Yes | Recognition completion message. The return value is a sentence that indicates the result of completing recognition, for example, "recognition complete". |

**Example**

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Create a callback object.
let setListener: speechRecognizer.RecognitionListener = {
  // Callback when the recognition is successful.
  onStart(sessionId: string, eventMessage: string) {
    console.info(`onStart, sessionId: ${sessionId} eventMessage: ${eventMessage}`);
  },
  // Event callback.
  onEvent(sessionId: string, eventCode: number, eventMessage: string) {
    console.info(`onEvent, sessionId: ${sessionId} eventCode: ${eventCode} eventMessage: ${eventMessage}`);
  },
  // Callback triggered when the recognition result is generated, including the intermediate and final results.
  onResult(sessionId: string, result: speechRecognizer.SpeechRecognitionResult) {
    console.info(`onResult, sessionId: ${sessionId} result: ${JSON.stringify(result)}`);
  },
  // Callback upon recognition completion.
  onComplete(sessionId: string, eventMessage: string) {
    console.info(`onComplete, sessionId: ${sessionId} eventMessage: ${eventMessage}`);
  },
  // Callback triggered when an error occurs. The error code is returned through this method.
  onError(sessionId: string, errorCode: number, errorMessage: string) {
    console.error(`onError, sessionId: ${sessionId} errorCode: ${errorCode} errorMessage: ${errorMessage}`);
  }
}

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Set callback methods.
        asrEngine?.setListener(setListener);
      })
  }
}
```

#### onError

onError(sessionId: string, errorCode: number, errorMessage: string): void

Called when an error occurs during recognition, to return the session ID, error code, and error message.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| sessionId | string | Yes | Unique ID of a session. The value contains letters, digits, underscores (_), and hyphens (-) without any length limit. |
| errorCode | number | Yes | Returned error codes: 401 Parameter Check Failed 1002200002 Failed to Start Recognition 1002200003 Audio Too Long 1002200004 Failed to End Recognition 1002200005 Failed to Cancel Recognition 1002200006 Service Busy 1002200007 Engine Not Initialized 1002200010 Speech Recognition Not Started 1002200011 Speech Recognition Exception 1002200012 No Microphone Permission For details about the error codes, please refer to [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech). |
| errorMessage | string | Yes | Error message. |

**Example**

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
// Create a callback object.
let setListener: speechRecognizer.RecognitionListener = {
  // Callback when the recognition is successful.
  onStart(sessionId: string, eventMessage: string) {
    console.info(`onStart, sessionId: ${sessionId} eventMessage: ${eventMessage}`);
  },
  // Event callback.
  onEvent(sessionId: string, eventCode: number, eventMessage: string) {
    console.info(`onEvent, sessionId: ${sessionId} eventCode: ${eventCode} eventMessage: ${eventMessage}`);
  },
  // Callback triggered when the recognition result is generated, including the intermediate and final results.
  onResult(sessionId: string, result: speechRecognizer.SpeechRecognitionResult) {
    console.info(`onResult, sessionId: ${sessionId} result: ${JSON.stringify(result)}`);
  },
  // Callback upon recognition completion.
  onComplete(sessionId: string, eventMessage: string) {
    console.info(`onComplete, sessionId: ${sessionId} eventMessage: ${eventMessage}`);
  },
  // Callback triggered when an error occurs. The error code is returned through this method.
  onError(sessionId: string, errorCode: number, errorMessage: string) {
    console.error(`onError, sessionId: ${sessionId} errorCode: ${errorCode} errorMessage: ${errorMessage}`);
  }
}

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Set callback methods.
        asrEngine?.setListener(setListener);
      })
  }
}
```

#### CreateEngineParams

Parameters for creating an engine instance, including the language, mode, and region.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| language | string | No | No | Language. Currently, only **zh-CN** is supported. |
| online | number | No | No | Mode. **1**: offline. Currently, only the offline mode is supported. |
| extraParams | Record<string, Object> | No | Yes | - **<'locate', string>**: region information. Optional. If this parameter is not set, the default value **CN** will be used. Currently, only **CN** is supported. - **<'recognizerMode', string>**: language mode. Optional. If this parameter is not set, the default value **short** will be used. Currently, **short** and **long** are supported. - **<'sysGeneralLexicon, string[]>**: system hotwords. You can configure hotwords to improve the recognition rate. The configured hotwords are valid for the entire recognition process. Optional. This parameter is empty by default when it is not set. You can configure up to 200 hotwords, each of which contains 2 to 20 characters. |

#### LanguageQuery

Parameters for querying languages. For example, to query the languages supported by the service in offline mode, set **online** to **1**.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| sessionId | string | No | No | Unique ID of a session. The value contains letters, digits, underscores (_), and hyphens (-) without any length limit. |
| extraParams | Record<string, Object> | No | Yes | - **<'online', number>**: mode. Optional. **1**: offline. Currently, only the offline mode is supported. |

#### StartParams

Parameters for starting speech recognition, including the session ID and audio configuration.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| sessionId | string | No | No | Unique ID of a session. The value contains letters, digits, underscores (_), and hyphens (-) without any length limit. |
| audioInfo | [AudioInfo](#audioinfo) | No | No | Audio configuration. |
| extraParams | Record<string, Object> | No | Yes | **<'recognitionMode', number>**: mode of real-time speech recognition. **0**: real-time recognition from recording. The recording permission **ohos.permission.MICROPHONE** must be enabled for the app. To end recognition, call the [finish](#finish) or [cancel](#cancel) method. **1**: real-time audio-to-text recognition. In this mode, you need to call the [writeAudio](#writeaudio) method to pass the audio stream to be recognized. Optional. If this parameter is left empty, **1** will be used by default. - <'vadBegin', number> Start point of Voice Activity Detection (VAD). This parameter is not supported in long speech mode in which voice input is regarded as present by default. In short voice mode, this parameter is used to detect the voice start time. If the voice start time exceeds the parameter value range, it is considered that there is no voice input. The value range is [500, 10000]. Optional. If this parameter is left empty, **10000** will be used by default, indicating 10,000 ms. - <'vadEnd', number> End point of Voice Activity Detection (VAD). In long voice mode, this parameter is used to detect whether a sentence ends. If the voice interruption time exceeds the parameter value range, it is considered that the sentence ends. The long voice recognition can only be ended manually. In short speech mode, this parameter is used to detect the end of speech. If the speech interruption time exceeds the parameter value range, the speech is considered as ended. The value range is [500, 10000]. Optional. If this parameter is not passed, the default value is 800 ms for short speech and 500 ms for long speech. It is configurable for short speech but not configurable for long speech. **<'maxAudioDuration', number>**: Maximum audio duration. If this parameter is left empty, 20000 ms is used by default. In short speech mode, the value ranges from 20000 to 60000, in ms. Long speech mode supports a range of [20000 - 8 * 60 * 60 * 1000] in ms. - <'recognizerOption', <'enablePartialResult', boolean>> Indicates whether text is displayed in real time. Optional. If this parameter is left empty, this mode is enabled by default. To enable real-time text display: 'recognizerOption': recognizerOption = { 'enablePartialResult': true } To disable real-time text display: 'recognizerOption': recognizerOption = { 'enablePartialResult': false } - <'sessionGeneralLexicon': string[]> Session hotwords. You can configure hotwords to improve the recognition rate. Session hotwords have a higher priority than system hotwords and will be cleared when a session ends. Optional. This parameter is empty by default when it is not set. You can configure up to 200 hotwords, each of which contains 2 to 20 characters. |

Example:

```
import { speechRecognizer } from '@kit.CoreSpeechKit';

let asrEngine: speechRecognizer.SpeechRecognitionEngine | undefined = undefined;
interface RecognizerOption {
  enablePartialResult: boolean
}
let recognizerOption: RecognizerOption = {'enablePartialResult': false};
let extraParam: Record<string, Object> = {
  'recognitionMode': 0,
  'vadBegin': 2000,
  'vadEnd': 3000,
  'maxAudioDuration': 20000,
  'recognizerOption': recognizerOption
};
// Set parameters for starting recognition.
let recognizerParams: speechRecognizer.StartParams = {
  sessionId: '123456',
  audioInfo: { audioType: 'pcm', sampleRate: 16000, soundChannel: 1, sampleBit: 16 },
  extraParams: extraParam
};

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Call the method for starting recognition.
        asrEngine?.startListening(recognizerParams);
      })
  }
}
```

#### AudioInfo

Audio configuration.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| audioType | string | No | No | Audio type. Only **pcm** is supported currently. |
| sampleRate | number | No | No | Audio sampling rate. Currently, only **16000** is supported. |
| sampleBit | number | No | No | Bit depth of the audio. Currently, only **16** is supported. |
| soundChannel | number | No | No | Channel number of the audio. Currently, only channel 1 is supported. |
| extraParams | Record<string, Object> | No | Yes | - **<'compressRate', number>**: audio compression rate. Optional. The default value is **0** for the PCM format. This parameter is reserved for future use. |

#### SpeechRecognitionResult

Speech recognition result.

**System capability**: SystemCapability.AI.SpeechRecognizer

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| isFinal | boolean | No | No | Indicates whether this is the final result for the current sentence. - **true**: yes - **false**: no |
| isLast | boolean | No | No | Indicates whether a sentence is the last one. - **true**: yes - **false**: no |
| result | string | No | No | Optimal recognition result. |
