---
title: "textToSpeech (Text to Speech)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-texttospeech
fileName: hms-ai-texttospeech
lang: en
section: "Guides and API references > API references > AI > Core Speech Kit > ArkTS API"
updated: "2026-12-02 11:53:35"
---
# textToSpeech (Text to Speech)

The text-to-speech (TTS) service converts text into speech and plays the speech, facilitating real-time voice interaction and text reading between users and devices.

Currently, this service supports Chinese and English. The supported timbres include Ling Xiaoshan female voice, Laura female voice for English (US), and Ling Feizhe male voice.

**Since:** 4.1.0(11)

#### Modules to Import

```
import { textToSpeech } from '@kit.CoreSpeechKit';
```

#### textToSpeech.createEngine

createEngine(createEngineParams: CreateEngineParams, callback: AsyncCallback<TextToSpeechEngine>): void

Initializes the text-to-speech engine and returns a [TextToSpeechEngine](#texttospeechengine) instance. If the engine has been initialized, the engine instance will be returned through a callback. Otherwise, an error code and error description will be returned through a callback. This API returns the result asynchronously through a callback.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| createEngineParams | [CreateEngineParams](#createengineparams) | Yes | Parameters for creating an engine instance. |
| callback | [AsyncCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#asynccallback)<[TextToSpeechEngine](#texttospeechengine)> | Yes | Callback function that returns the engine instance. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |
| 1002300002 | The language is not supported. |
| 1002300003 | The person is not supported. |
| 1002300005 | Create engine failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { textToSpeech } from '@kit.CoreSpeechKit';

// Parameters for creating an engine instance.
let ttsEngine: textToSpeech.TextToSpeechEngine;
let extraParam: Record<string, Object> = {'style': 'interaction-broadcast', 'locate': 'CN', 'name': 'EngineName'};
let initParamsInfo: textToSpeech.CreateEngineParams = {
  language: 'zh-CN',
  person: 0,
  online: 1,
  extraParams: extraParam
};
// Call the API for creating an engine instance.
textToSpeech.createEngine(initParamsInfo, (err: BusinessError, textToSpeechEngine: textToSpeech.TextToSpeechEngine) => {
  if (!err) {
    console.info('Succeeded in creating engine.');
    // Obtain the engine instance.
    ttsEngine = textToSpeechEngine;
  } else {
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

#### textToSpeech.createEngine

createEngine(createEngineParams: CreateEngineParams): Promise<TextToSpeechEngine>

Creates a [TextToSpeechEngine](#texttospeechengine) instance and initializes the engine. This API returns the result asynchronously through a promise.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| createEngineParams | [CreateEngineParams](#createengineparams) | Yes | Parameters for creating an engine instance. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[TextToSpeechEngine](#texttospeechengine)> | Promise that returns the **engine** instance created. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |
| 1002300002 | The language is not supported. |
| 1002300003 | The person is not supported. |
| 1002300005 | Create engine failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Parameters for creating an engine instance.
let extraParam: Record<string, Object> = {'style': 'interaction-broadcast', 'locate': 'CN', 'name': 'EngineName'};
let initParamsInfo: textToSpeech.CreateEngineParams = {
  language: 'zh-CN',
  person: 0,
  online: 1,
  extraParams: extraParam
};

// Call the **createEngine** method.
textToSpeech.createEngine(initParamsInfo).then((res: textToSpeech.TextToSpeechEngine) => {
  // Obtain the engine instance.
  ttsEngine = res;
  console.info(`Succeeded in creating engine.`);
}).catch((err: BusinessError) =>{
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

#### textToSpeech.listVoices

listVoices(queryParams: VoiceQuery): Promise<VoiceInfo[]>

Queries the supported languages and timbres and returns the result asynchronously through a promise.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| queryParams | [VoiceQuery](#voicequery) | Yes | Request parameters for querying languages and timbres. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[VoiceInfo](#voiceinfo)[]> | Promise that returns the query result. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { textToSpeech } from '@kit.CoreSpeechKit';

// Set query parameters.
let voicesQuery: textToSpeech.VoiceQuery = {
  requestId: '123456', // requestId can be used only once in the same instance. Do not set it repeatedly.
  online: 1
};

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Call the listVoices method.
        textToSpeech.listVoices(voicesQuery).then((res: textToSpeech.VoiceInfo[]) => {
          // Obtain information such as the supported languages and timbres.
          console.info(`Succeeded in listing voices, result: ${JSON.stringify(res)}.`);
        }).catch((err: BusinessError) =>{
          console.error(`Failed to list voices. Code: ${err.code}, message: ${err.message}.`);
        });
      })
  }
}
```

#### textToSpeech.downloadVoice

downloadVoice(downloadParams: VoiceDownload, callback: AsyncCallback<DownloadResponse>): void

Downloads supported languages and timbres. This API returns the result asynchronously through a callback.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Device behavior differences**: This API is supported on phones, tablets, and 2-in-1 devices. On other devices, error code 1002300008 is returned when a user clicks the download button in a download dialog box.

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| downloadParams | [VoiceDownload](#voicedownload) | Yes | Parameter for requesting to download languages and timbres. |
| callback | [AsyncCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#asynccallback)<[DownloadResponse](#downloadresponse)> | Yes | Callback that returns the downloaded timbre models and related information. |

**Error codes:**

For details about the error codes, please refer to [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 1002300008 | Failed to download voice. |
| 1002300009 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3. Parameter verification failed. |
| 1002300010 | Voice has already been downloaded. |

**Example**

```
import { BusinessError, Callback, ErrorCallback } from '@kit.BasicServicesKit';
import { textToSpeech } from '@kit.CoreSpeechKit';

// Set parameters for downloading timbres.
let voicesDownload: textToSpeech.VoiceDownload = {
  requestId: '12345678-b', // Request ID, which must be unique.
  language: 'en-US',
  person: 8,
  style: 'interaction-broadcast'
};

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick(() => {
        // Call the downloadVoice method.
        textToSpeech.downloadVoice(voicesDownload,
          (error: BusinessError, downloadResponse: textToSpeech.DownloadResponse) => {
            if (error) {
              console.error(`Failed to download voice. code: ${error.code}, message: ${error.message}`);
              return;
            }
            if (!downloadResponse) {
              console.error(`Failed to download voice. downloadResponse is null`);
              return
            }
            let requestId: string = downloadResponse.requestId;

            // Define the function.
            let startCallback: Callback<string> = (info: string) => {
              // Callback triggered when the download starts.
              console.info(`download voice start, requestId: ${requestId}, info:${info}`);
            };

            // Define the function.
            let progressCallback: Callback<string> = (schedule: string) => {
              // Callback for the download progress.
              console.info(`download voice schedule, requestId: ${requestId} scheduleInfo: ${schedule}`);
            };

            // Define the function.
            let completeCallback: Callback<textToSpeech.VoiceInfo> = (voiceInfo: textToSpeech.VoiceInfo) => {
              // Callback triggered when the download is complete.
              console.info(`download voice complete, requestId: ${requestId} voiceInfo: ${JSON.stringify(voiceInfo)}`);
              // Unregister the callback for the download start event.
              downloadResponse.off('start', startCallback);
              // Unregister the callback for the download progress event.
              downloadResponse.off('progress', progressCallback);
              // Unregister the callback for the download completion event.
              downloadResponse.off('complete', completeCallback);
              // Unregister the callback for the download cancellation event.
              downloadResponse.off('cancel', cancelCallback);
              // Unregister the callback for the download error event.
              downloadResponse.off('error', errorCallback);
            };

            // Define the function.
            let cancelCallback: Callback<string> = (cancelInfo: string) => {
              // Callback triggered when the user cancels the download.
              console.error(`download voice cancel, requestId: ${requestId} cancelInfo: ${cancelInfo}`);
            };

            // Define the function.
            let errorCallback: ErrorCallback<BusinessError> = (err: BusinessError) => {
              // Callback triggered when an error occurs during download.
              console.error(`download voice error, requestId: ${requestId} errorCode: ${err.code} errorMessage: ${err.message}`);
            };

            // Register the callback for the download start event.
            downloadResponse.on('start', startCallback);
            // Register the callback for the download progress event.
            downloadResponse.on('progress', progressCallback);
            // Register the callback for the download completion event.
            downloadResponse.on('complete', completeCallback);
            // Register the callback for the download cancellation event.
            downloadResponse.on('cancel', cancelCallback);
            // Register the callback for the download error event.
            downloadResponse.on('error', errorCallback);
          })
      })
  }
}
```

#### TextToSpeechEngine

Describes a text-to-speech engine instance. Before calling any API of **TextToSpeechEngine**, you must use [createEngine](#texttospeechcreateengine) to create a [TextToSpeechEngine](#texttospeechengine) instance.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

#### listVoices

listVoices(params: VoiceQuery, callback: AsyncCallback<Array<VoiceInfo>>): void

Queries the supported languages and timbres. This API returns the result asynchronously through a callback.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [VoiceQuery](#voicequery) | Yes | Request parameters for querying languages and timbres. |
| callback | [AsyncCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#asynccallback)<Array<[VoiceInfo](#voiceinfo)>> | Yes | Callback that receives the returned query result. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Set query parameters.
let voicesQuery: textToSpeech.VoiceQuery = {
  requestId: '123456', // requestId can be used only once in the same instance. Do not set it repeatedly.
  online: 1
};

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Call listVoices. The result will be returned through a callback.
        ttsEngine.listVoices(voicesQuery, (err: BusinessError, voiceInfo: textToSpeech.VoiceInfo[]) => {
          if (!err) {
            // Receive information such as the supported languages and timbres.
            console.info(`Succeeded in listing voices, voiceInfo is ${JSON.stringify(voiceInfo)}.`);
          } else {
            console.error(`Failed to list voices. Code: ${err.code}, message: ${err.message}.`);
          }
        });
      })
  }
}
```

#### listVoices

listVoices(params: VoiceQuery): Promise<Array<VoiceInfo>>

Queries the supported languages and timbres. This API returns the result asynchronously through a promise.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| params | [VoiceQuery](#voicequery) | Yes | Request parameters for querying languages and timbres. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<Array<[VoiceInfo](#voiceinfo)>> | Promise that returns the query result. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |

**Example**

```
import { BusinessError } from '@kit.BasicServicesKit';
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Set query parameters.
let voicesQuery: textToSpeech.VoiceQuery = {
  requestId: '123456', // requestId can be used only once in the same instance. Do not set it repeatedly.
  online: 1
};

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Call the listVoices method.
        ttsEngine.listVoices(voicesQuery).then((res: textToSpeech.VoiceInfo[]) => {
          // Obtain information such as the supported languages and timbres.
          console.info(`Succeeded in listing voices, result: ${JSON.stringify(res)}.`);
        }).catch((err: BusinessError) =>{
          console.error(`Failed to list voices. Code: ${err.code}, message: ${err.message}.`);
        });
      })
  }
}
```

#### setListener

setListener(listener: SpeakListener): void

Sets the callback function for text-to-speech. This callback function will receive all information related to text-to-speech.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| listener | [SpeakListener](#speaklistener) | Yes | Callback of events related to speech synthesis or playback. |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Define the callback methods for speakListener.
let speakListener: textToSpeech.SpeakListener = {
  // Callback triggered upon initialization of playback.
  onStart(requestId: string, response: textToSpeech.StartResponse) {
    console.info(`onStart, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered upon completion of speech synthesis or playback.
  onComplete(requestId: string, response: textToSpeech.CompleteResponse) {
    console.info(`onComplete, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered when the playback stops.
  onStop(requestId: string, response: textToSpeech.StopResponse) {
    console.info(`onStop, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered when the audio stream is returned.
  onData(requestId: string, audio: ArrayBuffer, response: textToSpeech.SynthesisResponse) {
    console.info(`onData, requestId: ${requestId} sequence: ${JSON.stringify(response)} audio: ${JSON.stringify(audio)}`);
  },
  // Callback triggered when an error occurs.
  onError(requestId: string, errorCode: number, errorMessage: string) {
    console.error(`onError, requestId: ${requestId} errorCode: ${errorCode} errorMessage: ${errorMessage}`);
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
        ttsEngine.setListener(speakListener);
      })
  }
}
```

#### speak

speak(text: string, speakParams: SpeakParams): void

Synthesizes text to be played. Call [setListener](#setlistener) first. Otherwise, the speech synthesis or playback callback cannot be received.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| text | string | Yes | Text for playback. You can set the word pronunciation mode, digit playback policy, specified Chinese character pronunciation, and mute pause during playback based on the actual requirements of scenarios. For details, please refer to [Setting a Playback Policy](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/texttospeech-guide#setting-a-playback-policy). The text length cannot exceed 10,000 characters (excluding spaces at the beginning and end of the text). Otherwise, error code 1002300001 will be returned. |
| speakParams | [SpeakParams](#speakparams) | Yes | Parameters for speech synthesis and playback. |

**Error codes:**

For details about the error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal) and [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech).

| ID | Error Message |
| --- | --- |
| 401 | Parameter error. Possible causes: 1. Mandatory parameters are left unspecified. 2. Incorrect parameter types. 3.Parameter verification failed. |
| 1002300001 | The length of text is out of range or empty. |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Set the content to play back.
let originalText: string = '\n\t\t *Text to be converted into speech* \n\t\t' +
  '*Text to be converted into speech* \n\t\t';

// Parameters for synthesis and playback.
let extraParam: Record<string, Object> = {
  'speed': 1,
  'volume': 2,
  'pitch': 1,
  'languageContext': 'zh-CN',
  'audioType': 'pcm'
};
let speakParams: textToSpeech.SpeakParams = {
  requestId: '123456', // requestId can be used only once in the same instance. Do not set it repeatedly.
  extraParams: extraParam
};

@Entry
@Component
struct Page {
  build() {
    Button()
      .id('Button')
      .onClick( () => {
        // Pass the text (specified by originalText) to call the speak API.
        ttsEngine.speak(originalText, speakParams);
      })
  }
}
```

#### stop

stop(): void

Stops synthesis and playback at the same time. You need to call [setListener](#setlistener) first. Otherwise, the callback for the stop event cannot be received.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Set the content to play back.
let originalText: string = '\n\t\t *Text to be converted into speech* \n\t\t' +
  '*Text to be converted into speech* \n\t\t';

// Parameters for synthesis and playback.
let extraParam: Record<string, Object> = {
  'speed': 1,
  'volume': 2,
  'pitch': 1, 'languageContext': 'zh-CN',
  'audioType': 'pcm'
};
let speakParams: textToSpeech.SpeakParams = {
  requestId: '123456', // requestId can be used only once in the same instance. Do not set it repeatedly.
  extraParams: extraParam
};

@Entry
@Component
struct Page {
  build() {
    Column(){
      Button()
        .id('Button')
        .onClick( () => {
          // Pass the text (specified by originalText) to call the speak API.
          ttsEngine.speak(originalText, speakParams);
        })

      Button()
        .id('Stop')
        .onClick( () => {
          // Call the **stop** API.
          ttsEngine.stop();
        })
    }
  }
}
```

#### isBusy

isBusy(): boolean

Checks whether the engine is currently synthesizing or playing. Call [setListener](#setlistener) first. Otherwise, the callback for errors related to **isBusy()** cannot be received.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Returns:**

| Type | Description |
| --- | --- |
| boolean | Indicates whether speech synthesis or playback is in progress. - **true**: The engine is performing speech synthesis or playback. - **false**: The engine is not performing speech synthesis or playback. |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Set the content to play back.
let originalText: string = '\n\t\t *Text to be converted into speech* \n\t\t' +
  '*Text to be converted into speech* \n\t\t';

// Parameters for synthesis and playback.
let extraParam: Record<string, Object> = {
  'speed': 1,
  'volume': 2,
  'pitch': 1, 'languageContext': 'zh-CN',
  'audioType': 'pcm'
};
let speakParams: textToSpeech.SpeakParams = {
  requestId: '123456', // requestId can be used only once in the same instance. Do not set it repeatedly.
  extraParams: extraParam
};

@Entry
@Component
struct Page {
  build() {
    Column(){
      Button()
        .id('Button')
        .onClick( () => {
          // Pass the text (specified by originalText) to call the speak API.
          ttsEngine.speak(originalText, speakParams);
        })

      Button()
        .id('isBusy')
        .onClick( () => {
          // Call **isBusy**.
          let isBusy = ttsEngine.isBusy();
          console.info(`isBusy: ${isBusy}`);
        })
    }
  }
}
```

#### shutdown

shutdown(): void

Disables the engine to free up engine resources.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Set the content to play back.
let originalText: string = '\n\t\t *Text to be converted into speech* \n\t\t' +
  '*Text to be converted into speech* \n\t\t';

// Parameters for synthesis and playback.
let extraParam: Record<string, Object> = {
  'speed': 1,
  'volume': 2,
  'pitch': 1, 'languageContext': 'zh-CN',
  'audioType': 'pcm'
};
let speakParams: textToSpeech.SpeakParams = {
  requestId: '123456', // requestId can be used only once in the same instance. Do not set it repeatedly.
  extraParams: extraParam
};

@Entry
@Component
struct Page {
  build() {
    Column(){
      Button()
        .id('Button')
        .onClick( () => {
          // Pass the text (specified by originalText) to call the speak API.
          ttsEngine.speak(originalText, speakParams);
        })

      Button()
        .id('shutdown')
        .onClick( () => {
          // Call shutdown.
          ttsEngine.shutdown();
        })
    }
  }
}
```

#### pause

pause(): void

Disables the engine to free up engine resources.

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.1

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Set the content to play back.
let originalText: string = '\n\t\t *Text to be converted into speech* \n\t\t' +
  '*Text to be converted into speech* \n\t\t';

// Parameters for synthesis and playback.
let extraParam: Record<string, Object> = {
  'speed': 1,
  'volume': 2,
  'pitch': 1, 'languageContext': 'zh-CN',
  'audioType': 'pcm'
};
let speakParams: textToSpeech.SpeakParams = {
  requestId: '123456', // requestId can be used only once in the same instance. Do not set it repeatedly.
  extraParams: extraParam
};

@Entry
@Component
struct Page {
  build() {
    Column(){
      Button()
        .id('Button')
        .onClick( () => {
          // Pass the text (specified by originalText) to call the speak API.
          ttsEngine.speak(originalText, speakParams);
        })

      Button()
        .id('pause')
        .onClick( () => {
          // Call the pause API.
          ttsEngine.pause();
        })
    }
  }
}
```

#### resume

resume(): void

Disables the engine to free up engine resources.

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 26.0.1

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Set the content to play back.
let originalText: string = '\n\t\t *Text to be converted into speech* \n\t\t' +
  '*Text to be converted into speech* \n\t\t';

// Parameters for synthesis and playback.
let extraParam: Record<string, Object> = {
  'speed': 1,
  'volume': 2,
  'pitch': 1, 'languageContext': 'zh-CN',
  'audioType': 'pcm'
};
let speakParams: textToSpeech.SpeakParams = {
  requestId: '123456', // requestId can be used only once in the same instance. Do not set it repeatedly.
  extraParams: extraParam
};

@Entry
@Component
struct Page {
  build() {
    Column(){
      Button()
        .id('Button')
        .onClick( () => {
          // Pass the text (specified by originalText) to call the speak API.
          ttsEngine.speak(originalText, speakParams);
        })

      Button()
        .id('resume')
        .onClick( () => {
          // Call the resume API.
          ttsEngine.resume();
        })
    }
  }
}
```

#### SpeakListener

Callback object for the synthesis and playback process. It returns status of the process, such as when the synthesis and playback process starts, when synthesis or playback is complete, and when playback stops.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

#### onStart

onStart(requestId: string, response: StartResponse): void

Called when playback starts, to return the request ID and playback parameters, such as the channel number, sampling rate, and bit depth.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| requestId | string | Yes | Request ID. This parameter uniquely identifies a request. The value contains only letters, digits, and Chinese characters, with no length restrictions. |
| response | [StartResponse](#startresponse) | Yes | Playback parameters. |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Define the callback methods for speakListener.
let speakListener: textToSpeech.SpeakListener = {
  // Callback triggered upon initialization of playback.
  onStart(requestId: string, response: textToSpeech.StartResponse) {
    console.info(`onStart, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered upon completion of speech synthesis or playback.
  onComplete(requestId: string, response: textToSpeech.CompleteResponse) {
    console.info(`onComplete, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered when the playback stops.
  onStop(requestId: string, response: textToSpeech.StopResponse) {
    console.info(`onStop, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered when the audio stream is returned.
  onData(requestId: string, audio: ArrayBuffer, response: textToSpeech.SynthesisResponse) {
    console.info(`onData, requestId: ${requestId} sequence: ${JSON.stringify(response)} audio: ${JSON.stringify(audio)}`);
  },
  // Callback triggered when an error occurs.
  onError(requestId: string, errorCode: number, errorMessage: string) {
    console.error(`onError, requestId: ${requestId} errorCode: ${errorCode} errorMessage: ${errorMessage}`);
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
        ttsEngine.setListener(speakListener);
      })
  }
}
```

#### onStop

onStop(requestId: string, response: StopResponse): void

Called when **stop()** is called, indicating that synthesis or playback has stopped.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| requestId | string | Yes | Request ID. This parameter uniquely identifies a request. The value contains only letters, digits, and Chinese characters, with no length restrictions. |
| response | [StopResponse](#stopresponse) | Yes | Message indicating the stop result. |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Define the callback methods for speakListener.
let speakListener: textToSpeech.SpeakListener = {
  // Callback triggered upon initialization of playback.
  onStart(requestId: string, response: textToSpeech.StartResponse) {
    console.info(`onStart, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered upon completion of speech synthesis or playback.
  onComplete(requestId: string, response: textToSpeech.CompleteResponse) {
    console.info(`onComplete, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered when the playback stops.
  onStop(requestId: string, response: textToSpeech.StopResponse) {
    console.info(`onStop, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered when the audio stream is returned.
  onData(requestId: string, audio: ArrayBuffer, response: textToSpeech.SynthesisResponse) {
    console.info(`onData, requestId: ${requestId} sequence: ${JSON.stringify(response)} audio: ${JSON.stringify(audio)}`);
  },
  // Callback triggered when an error occurs.
  onError(requestId: string, errorCode: number, errorMessage: string) {
    console.error(`onError, requestId: ${requestId} errorCode: ${errorCode} errorMessage: ${errorMessage}`);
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
        ttsEngine.setListener(speakListener);
      })
  }
}
```

#### onComplete

onComplete(requestId: string, response: CompleteResponse): void

Called when synthesis or playback is complete, to return the request ID and playback completion message.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| requestId | string | Yes | Request ID. This parameter uniquely identifies a request. The value contains only letters, digits, and Chinese characters, with no length restrictions. |
| response | [CompleteResponse](#completeresponse) | Yes | Playback completion message. |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Define the callback methods for speakListener.
let speakListener: textToSpeech.SpeakListener = {
  // Callback triggered upon initialization of playback.
  onStart(requestId: string, response: textToSpeech.StartResponse) {
    console.info(`onStart, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered upon completion of speech synthesis or playback.
  onComplete(requestId: string, response: textToSpeech.CompleteResponse) {
    console.info(`onComplete, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered when the playback stops.
  onStop(requestId: string, response: textToSpeech.StopResponse) {
    console.info(`onStop, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered when the audio stream is returned.
  onData(requestId: string, audio: ArrayBuffer, response: textToSpeech.SynthesisResponse) {
    console.info(`onData, requestId: ${requestId} sequence: ${JSON.stringify(response)} audio: ${JSON.stringify(audio)}`);
  },
  // Callback triggered when an error occurs.
  onError(requestId: string, errorCode: number, errorMessage: string) {
    console.error(`onError, requestId: ${requestId} errorCode: ${errorCode} errorMessage: ${errorMessage}`);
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
        ttsEngine.setListener(speakListener);
      })
  }
}
```

#### onData

onData?: OnDataCallback

Called during synthesis and playback, to return the request ID, audio stream information, and additional audio information such as the format and duration. To return audio stream information, implement this API.

Before playing audio, the caller needs to sort audio streams based on [sequence](#synthesisresponse) to avoid audio stream sequence disorder during playback.

If the data size is too large, the **onData** callback may not return all data at once. Continue to receive the **onData** callback.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| onData | [OnDataCallback](#ondatacallback) | No | Callback for synthesis. The audio data is returned through the **audio** parameter. |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Define the callback methods for speakListener.
let speakListener: textToSpeech.SpeakListener = {
  // Callback triggered upon initialization of playback.
  onStart(requestId: string, response: textToSpeech.StartResponse) {
    console.info(`onStart, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered upon completion of speech synthesis or playback.
  onComplete(requestId: string, response: textToSpeech.CompleteResponse) {
    console.info(`onComplete, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered when the playback stops.
  onStop(requestId: string, response: textToSpeech.StopResponse) {
    console.info(`onStop, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered when the audio stream is returned.
  onData(requestId: string, audio: ArrayBuffer, response: textToSpeech.SynthesisResponse) {
    console.info(`onData, requestId: ${requestId} sequence: ${JSON.stringify(response)} audio: ${JSON.stringify(audio)}`);
  },
  // Callback triggered when an error occurs.
  onError(requestId: string, errorCode: number, errorMessage: string) {
    console.error(`onError, requestId: ${requestId} errorCode: ${errorCode} errorMessage: ${errorMessage}`);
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
        ttsEngine.setListener(speakListener);
      })
  }
}
```

#### onError

onError(requestId: string, errorCode: number, errorMessage: string): void

Called when an error occurs during speech synthesis and playback, to return the request ID, error code, and error message.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| requestId | string | Yes | Request ID. This parameter uniquely identifies a request. The value contains only letters, digits, and Chinese characters, with no length restrictions. |
| errorCode | number | Yes | Returned error codes: 401 Parameter Check Failed 1002300001 Invalid Text Length 1002300002 Unsupported Language 1002300003 Unsupported Timbre 1002300009 Invalid Download Parameters For details about the error codes, please refer to [Core Speech Kit Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech). |
| errorMessage | string | Yes | Error message. |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

let ttsEngine: textToSpeech.TextToSpeechEngine;
// Define the callback methods for speakListener.
let speakListener: textToSpeech.SpeakListener = {
  // Callback triggered upon initialization of playback.
  onStart(requestId: string, response: textToSpeech.StartResponse) {
    console.info(`onStart, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered upon completion of speech synthesis or playback.
  onComplete(requestId: string, response: textToSpeech.CompleteResponse) {
    console.info(`onComplete, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered when the playback stops.
  onStop(requestId: string, response: textToSpeech.StopResponse) {
    console.info(`onStop, requestId: ${requestId} response: ${JSON.stringify(response)}`);
  },
  // Callback triggered when the audio stream is returned.
  onData(requestId: string, audio: ArrayBuffer, response: textToSpeech.SynthesisResponse) {
    console.info(`onData, requestId: ${requestId} sequence: ${JSON.stringify(response)} audio: ${JSON.stringify(audio)}`);
  },
  // Callback triggered when an error occurs.
  onError(requestId: string, errorCode: number, errorMessage: string) {
    console.error(`onError, requestId: ${requestId} errorCode: ${errorCode} errorMessage: ${errorMessage}`);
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
        ttsEngine.setListener(speakListener);
      })
  }
}
```

#### OnDataCallback

type OnDataCallback = (requestId: string, audio: ArrayBuffer, response: SynthesisResponse) => void

Callback for synthesis. The audio data is returned through the **audio** parameter.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| requestId | string | Yes | Request ID. This parameter uniquely identifies a request. The value contains only letters, digits, and Chinese characters, with no length restrictions. |
| audio | ArrayBuffer | Yes | Audio stream. |
| response | [SynthesisResponse](#synthesisresponse) | Yes | Returned information about the audio stream. |

#### CreateEngineParams

Parameters for creating an engine instance, including the language, mode, timbre, and style.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| language | string | No | No | Language. Currently, Chinese and English are supported. **zh-CN** is recommended for Chinese. **zh_CN** can also be used. For the English language, **en-US** is recommended and **en_US** can also be used. |
| online | number | No | No | Mode. **0**: online mode, which is not supported currently; **1**: offline mode, which is supported. |
| person | number | No | No | Timbre. For Chinese, **13** indicates Ling Xiaoshan female voice (**13** is recommended and **0** can also be used) and **21** indicates Ling Feizhe male voice (download required). For English, **8** indicates Laura female voice for English (US) (download required). |
| extraParams | Record<string, Object> | No | Yes | - **<'style', string>**: style. Optional. If this parameter is not set, the default value **interaction-broadcast** will be used. Currently, only **interaction-broadcast** is supported. **interaction-broadcast**: broadcast style. - **<'locate', string>**: region information. Optional. If this parameter is not set, the default value **CN** will be used. Currently, only **CN** is supported. **CN**: China - **<'name', string>**: engine name. Optional. The value cannot be a random number. If this parameter is not set, it will be empty by default. Currently, you can create multiple instances for multiple apps. A maximum of three instances are supported for all apps on the same device. - **<'isBackStage', boolean>**: whether playback in the background is supported. Optional. If this parameter is not set, playback in the background is not supported by default. If **isBackStage** is set to **true**, the TTS supports playback in the background. |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

// Set the parameters for creating an engine.
let extraParam: Record<string, Object> = {'style': 'interaction-broadcast', 'locate': 'CN', 'name': 'EngineName', 'isBackStage': true};
let initParamsInfo: textToSpeech.CreateEngineParams = {
  language: 'zh-CN',
  person: 0,
  online: 1,
  extraParams: extraParam
};

@Entry
@Component
struct Page {

  build() {
    // ...
  }
}
```

#### VoiceQuery

Parameters for querying timbre and language information. For example, to query the timbre information supported by the offline mode and the Chinese language, set **online** to **1** and **language** to **zh-CN**.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| requestId | string | No | No | Request ID. This parameter uniquely identifies a request. The value contains only letters, digits, and Chinese characters, with no length restrictions. |
| online | number | No | No | Mode. **0**: online mode, which is not supported currently; **1**: offline mode, which is supported. |
| extraParams | Record<string, Object> | No | Yes | - **<'language', string>**: language to be queried. Optional. The options are **zh-CN** (Chinese) and **en-US** (English). If this parameter is empty, the full list will be queried. - **<'person', number>**: timbre to be queried. Optional. If this parameter is specified, **language** is mandatory. If this parameter is empty, the full list will be queried. Options for Chinese: 13. Ling Xiaoshan female voice (**13** is recommended and **0** can also be used) 21. Ling Feizhe male voice (download required) Options for English: 8. Laura female voice for English (US) (download required) |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

// Set the parameters for creating an engine.
let extraParam: Record<string, Object> = {'language': 'zh-CN', 'person': 0};
let voiceQuery: textToSpeech.VoiceQuery = {
  requestId: '12345678', // requestId can be used only once in the same instance. Do not set it repeatedly.
  online: 1,
  extraParams: extraParam
};

@Entry
@Component
struct Page {

  build() {
    // ...
  }
}
```

#### VoiceDownload

Parameters for downloading timbres. All parameters are obtained through the **listVoices** API.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| requestId | string | No | No | Request ID. This parameter uniquely identifies a request. The value contains only letters, digits, and Chinese characters, with no length restrictions. |
| language | string | No | No | Language that can be downloaded. The valid range can be obtained through [listVoices (returning the result asynchronously through a callback)](#listvoices) and [listVoices (returning the result asynchronously through a promise)](#listvoices-1). |
| person | number | No | No | Timbre that can be downloaded. The valid range can be obtained through [listVoices (returning the result asynchronously through a callback)](#listvoices) and [listVoices (returning the result asynchronously through a promise)](#listvoices-1). |
| style | string | No | No | Style that can be downloaded. The valid range can be obtained through [listVoices (returning the result asynchronously through a callback)](#listvoices) and [listVoices (returning the result asynchronously through a promise)](#listvoices-1). |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

// Set parameters for downloading timbres.
let voicesDownload: textToSpeech.VoiceDownload = {
  requestId: '12345678-b', // Request ID, which must be unique.
  language: 'en-US',
  person: 8,
  style: 'interaction-broadcast'
};
```

#### DownloadResponse

Callback object for downloading timbres and languages.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| requestId | string | No | No | Request ID. This parameter uniquely identifies a request. The value contains only letters, digits, and Chinese characters, with no length restrictions. |

#### on('start')

on(type: 'start', callback: Callback<string>): void

Called when a timbre starts to be downloaded. The download start information will be returned through this method.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Fix the value to **start** to listen to the timbre download start event. |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<string> | Yes | Callback that receives the download start information. |

**Example**

```
// Define the function.
let startCallback: Callback<string> = (info: string) => {
  // Callback triggered when the download starts.
  console.info(`download voice start, info:${info}`);
};
// downloadResponse can be obtained through the textToSpeech.downloadVoice API.
// Register the callback for the download start event.
downloadResponse.on('start', startCallback);
// Unregister the callback for the download start event.
downloadResponse.off('start', startCallback);
```

#### on('progress')

on(type: 'progress', callback: Callback<string>): void

Called during the download of a timbre. The download progress information will be returned through this method.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Fix the value to **progress** to listen to the download progress event. |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<string> | Yes | Callback that receives the download progress information. |

**Example**

```
// Define the function.
let progressCallback: Callback<string> = (schedule: string) => {
  // Callback for the download progress.
  console.info(`download voice schedule, scheduleInfo: ${schedule}`);
};
// downloadResponse can be obtained through the textToSpeech.downloadVoice API.
// Register the callback for the download progress event.
downloadResponse.on('progress', progressCallback);
// Unregister the callback for the download progress event.
downloadResponse.off('progress', progressCallback);
```

#### on('complete')

on(type: 'complete', callback: Callback<VoiceInfo>): void

Called when a timbre is completely downloaded. The download completion information will be returned through this method.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Fix the value to **complete** to listen to the download completion event. |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<[VoiceInfo](#voiceinfo)> | Yes | Callback that receives the timbre information after the download is complete. |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';
// Define the function.
let completeCallback: Callback<textToSpeech.VoiceInfo> = (voiceInfo: textToSpeech.VoiceInfo) => {
  // Callback triggered when the download is complete.
  console.info(`download voice complete, voiceInfo: ${JSON.stringify(voiceInfo)}`);
};
// downloadResponse can be obtained through the textToSpeech.downloadVoice API.
// Register the callback for the download completion event.
downloadResponse.on('complete', completeCallback);
// Unregister the callback for the download completion event.
downloadResponse.off('complete', completeCallback);
```

#### on('cancel')

on(type: 'cancel', callback: Callback<string>): void

Called when the user taps the close button on the progress bar to cancel the download. The download cancellation information will be returned through this method.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Fix the value to **cancel** to listen to the timbre download cancellation event. |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<string> | Yes | Callback that receives the download cancellation information. |

Tapping the cancellation button on the download confirmation pop-up will not trigger this callback.

**Example**

```
// Define the function.
let cancelCallback: Callback<string> = (cancelInfo: string) => {
  // Callback triggered when the user cancels the download.
  console.info(`download voice cancel, cancelInfo: ${cancelInfo}`);
};
// downloadResponse can be obtained through the textToSpeech.downloadVoice API.
// Register the callback for the download cancellation event.
downloadResponse.on('cancel', cancelCallback);
// Unregister the callback for the download cancellation event.
downloadResponse.off('cancel', cancelCallback);
```

#### on('error')

on(type: 'error', callback: ErrorCallback<BusinessError>): void

Called when a timbre download error occurs. The download error information will be returned through this method.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Fix the value to **error** to listen to the download error event. |
| callback | [ErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#errorcallback)<[BusinessError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#businesserror)> | Yes | Callback that receives the download error information. |

**Example**

```
import { BusinessError, ErrorCallback } from '@kit.BasicServicesKit';
// Define the function.
let errorCallback: ErrorCallback<BusinessError> = (err: BusinessError) => {
  // Callback triggered when an error occurs during download.
  console.error(`download voice error, errorCode: ${err.code} errorMessage: ${err.message}`);
};
// downloadResponse can be obtained through the textToSpeech.downloadVoice API.
// Register the callback for the download error event.
downloadResponse.on('error', errorCallback);
// Unregister the callback for the download error event.
downloadResponse.off('error', errorCallback);
```

#### off('start')

off(type: 'start', callback?: Callback<string>): void

Stops listening to the timbre download start event.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Fix the value to **start** to stop listening to the download start event. |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<string> | No | Callback to be unregistered, which must be the same as that passed for listening to the event. If this parameter is not passed, all callback functions will be unregistered. |

**Example**

```
// Define the function.
let startCallback: Callback<string> = (info: string) => {
  // Callback triggered when the download starts.
  console.info(`download voice start, info:${info}`);
};
// downloadResponse can be obtained through the textToSpeech.downloadVoice API.
// Register the callback for the download start event.
downloadResponse.on('start', startCallback);
// Unregister the callback for the download start event.
downloadResponse.off('start', startCallback);
```

#### off('progress')

off(type: 'progress', callback?: Callback<string>): void

Stops listening to the timbre download progress event.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Fix the value to **progress** to stop listening to the download progress event. |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<string> | No | Callback to be unregistered, which must be the same as that passed for listening to the event. If this parameter is not passed, all callback functions will be unregistered. |

**Example**

```
// Define the function.
let progressCallback: Callback<string> = (schedule: string) => {
  // Callback for the download progress.
  console.info(`download voice schedule, scheduleInfo: ${schedule}`);
};
// downloadResponse can be obtained through the textToSpeech.downloadVoice API.
// Register the callback for the download progress event.
downloadResponse.on('progress', progressCallback);
// Unregister the callback for the download progress event.
downloadResponse.off('progress', progressCallback);
```

#### off('complete')

off(type: 'complete', callback?: Callback<VoiceInfo>): void

Stops listening to the timbre download completion event.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Fix the value to **complete** to stop listening to the download completion event. |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<[VoiceInfo](#voiceinfo)> | No | Callback to be unregistered, which must be the same as that passed for listening to the event. If this parameter is not passed, all callback functions will be unregistered. |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';
// Define the function.
let completeCallback: Callback<textToSpeech.VoiceInfo> = (voiceInfo: textToSpeech.VoiceInfo) => {
  // Callback triggered when the download is complete.
  console.info(`download voice complete, voiceInfo: ${JSON.stringify(voiceInfo)}`);
};
// downloadResponse can be obtained through the textToSpeech.downloadVoice API.
// Register the callback for the download completion event.
downloadResponse.on('complete', completeCallback);
// Unregister the callback for the download completion event.
downloadResponse.off('complete', completeCallback);
```

#### off('cancel')

off(type: 'cancel', callback?: Callback<string>): void

Stops listening to the timbre download cancellation event.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Fix the value to **cancel** to stop listening to the download cancellation event. |
| callback | [Callback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#callback)<string> | No | Callback to be unregistered, which must be the same as that passed for listening to the event. If this parameter is not passed, all callback functions will be unregistered. |

**Example**

```
// Define the function.
let cancelCallback: Callback<string> = (cancelInfo: string) => {
  // Callback triggered when the user cancels the download.
  console.info(`download voice cancel, cancelInfo: ${cancelInfo}`);
};
// downloadResponse can be obtained through the textToSpeech.downloadVoice API.
// Register the callback for the download cancellation event.
downloadResponse.on('cancel', cancelCallback);
// Unregister the callback for the download cancellation event.
downloadResponse.off('cancel', cancelCallback);
```

#### off('error')

off(type: 'error', callback?: ErrorCallback<BusinessError>): void

Stops listening to the timbre download error event.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 5.1.1(19)

**Parameters:**

| Parameter | Type | Mandatory | Description |
| --- | --- | --- | --- |
| type | string | Yes | Fix the value to **error** to stop listening to the download error event. |
| callback | [ErrorCallback](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#errorcallback)<[BusinessError](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-base#businesserror)> | No | Callback to be unregistered, which must be the same as that passed for listening to the event. If this parameter is not passed, all callback functions will be unregistered. |

**Example**

```
import { BusinessError, ErrorCallback } from '@kit.BasicServicesKit';
// Define the function.
let errorCallback: ErrorCallback<BusinessError> = (err: BusinessError) => {
  // Callback triggered when an error occurs during download.
  console.error(`download voice error, errorCode: ${err.code} errorMessage: ${err.message}`);
};
// downloadResponse can be obtained through the textToSpeech.downloadVoice API.
// Register the callback for the download error event.
downloadResponse.on('error', errorCallback);
// Unregister the callback for the download error event.
downloadResponse.off('error', errorCallback);
```

#### SpeakParams

Parameters for audio stream synthesis and playback, including the speech speed, volume, pitch, and synthesis type.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| requestId | string | No | No | Request ID, which must be unique globally. This field is used to distinguish different requests and has no length limit. |
| extraParams | Record<string, Object> | No | Yes | - **<'speed', number>**: speech speed. Optional. The value ranges from **0.5** to **2**. If this parameter is not passed, the default value **1** is used, indicating that the audio stream is synthesized at 1x speed. - **<'volume', number>**: volume. Optional. The value ranges from **0** to **2**. If this parameter is not passed, the default value **1** is used, indicating that the audio stream is synthesized at 1x volume. - **<'pitch', number>**: pitch. Optional. The value ranges from **0.5** to **2**. If this parameter is not passed, the default value **1** is used, indicating that the audio stream is synthesized at normal pitch. - **<'languageContext', string>**: language in which Arabic numerals are played. Optional. Currently, only **zh-CN** (Chinese) and **en-US** (English) are supported. If this parameter is not passed, the default value **zh-CN** will be used. - **<'audioType', string>**: audio type. Optional. Currently, only **pcm** is supported. If this parameter is left empty, **pcm** will be used by default, which indicates Pulse Code Modulation. - **<'playType', number>**: synthesis type. Optional. If this parameter is left empty, **1** will be used by default. **0**: Perform only speech synthesis and return the audio stream without playing the speech. **1**: Perform speech synthesis and playback, without returning the audio stream. - **<'soundChannel', number>**: playback channel. Optional. For details about the value range, please refer to [audio stream usage](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-e#streamusage) and select an appropriate audio scenario. If the value is out of the range, an exception will occur. The default value **3** indicates the voice assistant channel. **NOTE** If channel 1 or 12 is used, audio truncation will occur when the device screen is off because the system enters the [low-power mode](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/power-saving-for-playback) for audio playback. - **<'queueMode', number>**: broadcast mode. Optional. If this parameter is left empty, **0** will be used by default. **0**: queue mode **1**: preemption mode |

**Example**

```
import { textToSpeech } from '@kit.CoreSpeechKit';

// Set playback parameters.
let extraParam: Record<string, Object> = {
  'queueMode': 0,
  'speed': 1,
  'volume': 2,
  'pitch': 1,
  'languageContext': 'zh-CN',
  'audioType': 'pcm',
  'soundChannel': 3,
  'playType':1
};
let speakParams: textToSpeech.SpeakParams = {
  requestId: '123456', // requestId can be used only once in the same instance. Do not set it repeatedly.
  extraParams: extraParam
};

@Entry
@Component
struct Page {

  build() {
    // ...
  }
}
```

#### VoiceInfo

Returned parameters related to the query result.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| language | string | No | No | Supported languages. Currently, Chinese and English are supported. **zh-CN** is recommended for Chinese. **zh_CN** can also be used. For the English language, **en-US** is recommended and **en_US** can also be used. |
| person | number | No | No | Supported timbre. For Chinese, **13** indicates Ling Xiaoshan female voice (**13** is recommended and **0** can also be used) and **21** indicates Ling Feizhe male voice (download required). For English, **8** indicates Laura female voice for English (US) (download required). |
| style | string | No | No | Style. - **interaction-broadcast**: playback in Mandarin Chinese. |
| gender | string | No | No | Gender. - **Male**: male - **Female**: female |
| description | string | No | No | Voice description, such as the role attributes and emotions. |
| status | string | No | Yes | Timbre model status. - **'GA'**: downloadable - **'INSTALLED'**: downloaded - **'EOM'**: unavailable **Since:** 5.1.1(19) |

#### StartResponse

Playback parameters returned.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| audioType | string | No | No | Audio type. Currently, only **pcm** (indicating PCM, short for Pulse Code Modulation) is supported. |
| sampleRate | number | No | No | Sampling rate of the audio. Currently, only **16000** is supported. |
| sampleBit | number | No | No | Bit depth of the audio. Currently, only **16** is supported. |
| audioChannel | number | No | No | Channel number of the audio. The value depends on the input channel information. |
| compressRate | number | No | No | Compression rate of the audio. The default value is **0** for the PCM format. |

#### StopResponse

Parameters returned when playback has stopped.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | number | No | No | Stop type. **0**: Stop both the synthesis and playback. **1**: Stop only the playback. |
| message | string | No | No | Returned message. The value contains 0 to 30 characters. |

#### CompleteResponse

Parameters returned when playback is complete.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| type | number | No | No | Indicates which process has been complete, synthesis or playback. **0**: Synthesis has been complete. **1**: Playback has been complete. |
| message | string | No | No | Returned message. The value contains 0 to 30 characters. |

#### SynthesisResponse

Returned information about the audio stream.

**Atomic service API:** This API can be used in atomic services since version 6.1.1(24).

**System capability**: SystemCapability.AI.TextToSpeech

**Model restriction:** This API can be used only in the stage model.

**Since:** 4.1.0(11)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| sequence | number | No | No | Sequence of the returned audio data. It starts from **0** and increments by 1 each time. The value ranges from 0 to 100000. |
| audioType | string | No | No | Type of the returned audio. Currently, only **pcm** is supported. |
