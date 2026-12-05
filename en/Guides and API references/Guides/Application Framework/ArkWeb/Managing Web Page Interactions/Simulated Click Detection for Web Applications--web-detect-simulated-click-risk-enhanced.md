---
title: "Simulated Click Detection for Web Applications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-detect-simulated-click-risk-enhanced
fileName: web-detect-simulated-click-risk-enhanced
lang: en
section: "Guides and API references > Guides > Application Framework > ArkWeb > Managing Web Page Interactions"
updated: "2026-12-02 11:50:07"
---
# Simulated Click Detection for Web Applications

Starting from API version 23, simulated click detection for web applications is supported.

A web application calls the **window.detectSimulatedClickRiskEnhanced** API through JavaScript to obtain the simulated click detection result. This module detects cheating behaviors like automated clicks and device farming.

The application can evaluate how to perform service operations based on the detection result.

#### Constraints

- Each application can call the API for up to 10 times every 30 seconds and up to 20 times per day on each device.
- Currently, only phones support this detection.

#### API Description

window.detectSimulatedClickRiskEnhanced(algorithm, nonce, version)

Obtains the simulated click detection result. This API uses a promise to return the result.

**Input parameters**:

| Name | Type | Optional | Description |
| --- | --- | --- | --- |
| algorithm | number | No | Digital signature algorithm. Possible values: **0**: SHA256withECDSA algorithm. |
| nonce | array | No | Array containing random numbers, which is used to prevent replay attacks. The value will be included in the detection result. The length ranges from 24 to 80, and the element value ranges from –128 to 127. |
| version | number | Yes | Version of the detection result message format. Currently, only version 1 is supported. Default value: **1** |

**Return value**

Simulated click detection result, which is a JWS string encoded using Base64URL and returned through a promise. If an exception or error occurs, an error code will be returned. The JWS contains three parts: Header, Payload, Signature, with each part separated by ".". The fields in the decoded string are defined as follows:

- Header

Example:

```
{
    "alg": "ES256",
    "x5c": ["", ""],
    "nonce": "R2Rra24fVm5xa2Mg",
    "appId": "xxxxxxxx",
    "authToken": "xxxxxxxx"
}
```

| Field | Description |
| --- | --- |
| alg | Signature algorithm name. **ES256** indicates that the ECDSA and SHA256 algorithms are used for signature. |
| x5c | Certificate chain of the JWS signature by the Huawei signature server. **x5c[0]** is the certificate used to sign the JWS, and **x5c[1]** is the level-2 CA of the certificate chain. |
| nonce | Base64-encoded nonce value in the request. |
| appId | App ID that you have obtained from the HUAWEI Developers official website. |

- Payload

Example:

```
{
    "timestampMs": 9860437986543,
    "version": 1,
    "riskDecision": "fake",
    "tags": ["AbnormalTap"]
}
```

| Field | Description |
| --- | --- |
| timestampMs | Timestamp generated when the request is initiated. |
| version | Version number of a detection result message format. The default value is **1**. Currently, only **1** is supported. |
| riskDecision | Risk detection result. |
| tags | Key features of simulated clicks. If **tags** is empty, no key feature is found. |

| riskDecision | Description |
| --- | --- |
| fake | This device exhibits high-risk cheating behaviors. Automated manipulation or device farm manipulation has been detected. For details, refer to the **tags** field. |
| likelyReal | There is a high probability that the current device is operated by a real user. |
| unknown | Unknown. No obvious feature is detected. |

| tags | Description |
| --- | --- |
| AbnormalDeviceIntegrity | The device integrity is compromised. |
| AbnormalDeviceBehavior | Abnormal device behavior, such as device connection error and incorrect sensor status. |
| AbnormalTap | Abnormal clicks, such as click event injection and automated clicks. |

- Signature

The JWS signature certificate x5c[0] is used to sign the Header and Payload calculation. For details about the output format of the signature, refer to RFC 7518.

- Error codes:

If an exception occurs during the call, you can use the catch method of the promise to capture the exception. e.code indicates the error code, and e.message indicates the error message.

| Result Code | Error Message |
| --- | --- |
| 1012500001 | Internal error. |
| 1012500002 | The network is unreachable. |
| 1012500003 | Access cloud server fail. |
| 1012500005 | The interface access frequency exceeds the limit. |
| 1012500006 | Internal timeout. |
| 1012500007 | Invalid parameters. |

#### Sample Code

```
// Check compatibility.
if (window.detectSimulatedClickRiskEnhanced) {
    // The nonce input parameter here is only an example. In actual development, the input parameter should be an array containing random numbers.
    window.detectSimulatedClickRiskEnhanced(0, new Array(48).fill(0), 1).then(result => {
        console.info('Detect simulated click risk success. length: ', result.length);
        const resultArray = result.split('.');
        const header = resultArray[0];
        const payload = resultArray[1];
        const signature = resultArray[2];
    }).catch(e => {
        console.error('Detect simulated click risk failed: ', e.code, e.message);
    });
} else {
// The API is not supported.
}
```

#### Development Process

**1. Your application obtains the nonce.**

When calling the window.detectSimulatedClickRiskEnhanced API, you must pass a randomly generated nonce array. The value of nonce will be contained in the check result. You can check the value to verify that the returned result corresponds to your request and does not encounter replay attacks.

**Description**

- nonce is an array, whose length ranges from 24 to 80. The element value ranges from –128 to 127.
- It is recommended that a new nonce array be randomly generated by the server for each request.

**2. Initiate a simulated click detection request.**

After receiving the request, the device collects the simulated click clue data, sends the clue data and nonce to the Device Security server for detection, and returns the detection result to the application through an API.

**3. Verify the simulated click detection result on your application server.**

Before initiating a service request, your application needs to verify the simulated click detection result on your application server. Perform the following steps to verify the detection result:

1. Parse the JWS-format result to obtain header, payload, and signature.
2. Obtain the certificate chain from header and use Huawei CBG Device Attestation Root CA certificate pair to verify it.
3. Check whether Common Name of the x5c[0] certificate in the certificate chain is Harmony OS Device Attestation Service.
4. Obtain the signature from signature and verify it.
5. Obtain the simulated click detection result from payload.

For details about how to verify the detection result, see the [Java sample code](https://gitcode.com/HarmonyOS_Samples/device-security-kit-sample-code-business-risk-intelligent-detection-server-demo-java).
