---
title: "ArkTS API Error Codes"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-corespeech
fileName: errorcode-corespeech
lang: en
section: "Guides and API references > API references > AI > Core Speech Kit"
updated: "2026-12-02 11:53:35"
---
# ArkTS API Error Codes

This section describes only module-specific error codes. For details about universal error codes, please refer to [Universal Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-universal).

#### 1002200001 Engine Creation Failed

**Error Message**

Create engine failed.

**Error Description**

Engine creation failed.

**Possible Causes**

1. The language is not supported.
2. The mode is not supported.
3. The needed resource does not exist or the initialization times out.
4. Frequent engine creation and destruction cause resource competition, resulting in a creation failure.

**Solution**

1. Call the [listLanguages](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-speechrecognizer#listlanguages) method to query the supported languages. Then try again.
2. Currently, only [CreateEngineParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-speechrecognizer#createengineparams) is supported. Try again after confirming the mode.
3. If the needed resource does not exist or the initialization times out, try again later.
4. Store the created engine instance. In scenarios where the engine parameters are the same, reuse the engine instance instead of destroying it immediately after use. Destroy the engine instance only when it is no longer needed.

#### 1002200002: Failed to Start Recognition

**Error Message**

Start listening failed.

**Error Description**

Failed to start recognition.

**Possible Causes**

Speech recognition has already been started and is started again.

**Solution**

Check whether speech recognition has been started. Do not start it repeatedly.

#### 1002200003 Audio Too Long

**Error Message**

Exceeded the maximum audio length supported.

**Error Description**

The audio length exceeds the maximum.

**Possible Causes**

The audio length exceeds the maximum.

**Solution**

It is recommended that the audio not exceed 60,000 ms. After adjusting the length, try again.

#### 1002200004 Failed to End Recognition

**Error Message**

Finish recognition failed.

**Error Description**

Failed to end recognition.

**Possible Causes**

No recognition task exists.

**Solution**

Call the [startListening](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-speechrecognizer#startlistening) method to start the speech recognition task and try again.

#### 1002200005 Failed to Cancel Recognition

**Error Message**

Cancel recognition failed.

**Error Description**

Failed to cancel recognition.

**Possible Causes**

No recognition task exists.

**Solution**

Call the [startListening](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-speechrecognizer#startlistening) method to start the speech recognition task and try again.

#### 1002200006 Service Busy

**Error Message**

The engine of SpeechRecognition is busy.

**Error Description**

The recognition service is busy.

**Possible Causes**

The engine is performing a recognition task.

**Solution**

Call the [isBusy](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-speechrecognizer#isbusy) method to query the service status and try again when the service is idle.

#### 1002200007 Engine Not Initialized

**Error Message**

The engine is not initialized.

**Error Description**

The engine has not been initialized.

**Possible Causes**

The engine has not been initialized.

**Solution**

Call the [speechRecognizer.createEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-speechrecognizer#speechrecognizercreateengine) method to initialize the engine and try again.

#### 1002200008 Engine Destroyed

**Error Message**

The engine of SpeechRecognition is being destroyed.

**Error Description**

The engine has been destroyed.

**Possible Causes**

The engine has been destroyed.

**Solution**

Call the [speechRecognizer.createEngine](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-speechrecognizer#speechrecognizercreateengine) method to initialize the engine and try again.

#### 1002200009 Internal Service Error

**Error Message**

Internal Service Error.

**Error Description**

Internal service error.

**Possible Causes**

1. An internal service error occurred, preventing the engine function from being called.
2. The service process is terminated due to a system exception.

**Solution**

Call the API again and rectify the fault based on the error information.

If the error persists, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). Huawei will get back to you as soon as possible.

#### 1002200010 Speech Recognition Not Started

**Error Message**

Write audio failed because the start listening is failed.

**Error Description**

The engine has not started recognition.

**Possible Causes**

The engine has not started recognition.

**Solution**

Call the [startListening](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-speechrecognizer#startlistening) method to start the speech recognition task and try again.

#### 1002200011 Speech Recognition Exception

**Error Message**

Error in recognition.

**Error Description**

An exception occurs during speech recognition.

**Possible Causes**

An exception occurs during speech recognition.

**Solution**

Call the [startListening](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-speechrecognizer#startlistening) method to try again.

#### 1002200012 No Microphone Permission

**Error Message**

AudioCapturer create failed, please check the permission of MICROPHONE.

**Error Description**

Failed to create the [AudioCapturer](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiocapturer). Check the microphone permission.

**Possible Causes**

The microphone permission is not obtained.

**Solution**

Check whether the microphone permission has been obtained. For details, see step 10 in [Development Procedure](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/speechrecognizer-guide#development-procedure).

#### 1002300001 Invalid Text Length

**Error Message**

The length of text is out of range or empty.

**Error Description**

Invalid text length.

**Possible Causes**

The text length is 0 or exceeds 10,000 characters.

**Solution**

Modify the text and try again.

#### 1002300002: Unsupported Language

**Error Message**

The language is not supported.

**Error Description**

The language is not supported.

**Possible Causes**

An unsupported language is used.

**Solution**

Call the [listVoices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-texttospeech#listvoices-1) method to query the supported languages. Select a supported language and try again.

#### 1002300003 Unsupported Timbre

**Error Message**

The person is not supported.

**Error Description**

The timbre is not supported.

**Possible Causes**

An unsupported timbre is used.

**Solution**

Call the [listVoices](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/hms-ai-texttospeech#listvoices-1) method to query the supported timbres. Select a supported timbre and try again.

#### 1002300005 Engine Creation Failed

**Error Message**

Create engine failed.

**Error Description**

Engine creation failed.

**Possible Causes**

1. The engine service is abnormal.
2. Failed to load engine resources.

**Solution**

Try again later.

#### 1002300008 Failed to Download a Timbre

**Error Message**

Failed to download voice.

**Error Description**

The API provided by the TTS capability for downloading a timbre does not work.

**Possible Causes**

The network is unavailable, or an internal service error occurs.

**Solution**

Try again later.

#### 1002300009 Invalid Download Parameters

**Error Message**

Parameter error. Possible causes:

1. Mandatory parameters are left unspecified.
2. Incorrect parameter types.
3. Parameter verification failed.

**Error Description**

The parameters passed to the download API of the TTS capability are invalid.

**Possible Causes**

The parameters are not passed according to the requirements.

**Solution**

Ensure that the input parameter is correct and try again.

#### 1002300010 Timbre Already Downloaded

**Error Message**

Voice has already been downloaded.

**Error Description**

The TTS timbre has already been downloaded.

**Possible Causes**

The timbre has already been downloaded.

**Solution**

Query timbres that have not been downloaded through the query API.
