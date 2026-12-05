---
title: "DRM Development (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/drm-arkts-dev-guide
fileName: drm-arkts-dev-guide
lang: en
section: "Guides and API references > Guides > Media > DRM Kit"
updated: "2026-12-02 11:47:26"
---
# DRM Development (ArkTS)

DRM Kit provides ArkTS APIs for comprehensive digital rights management, covering certificate management, license management, content authorization, and content decryption.

Its implementation is built around two core classes: MediaKeySystem and MediaKeySession. MediaKeySystem handles system-level management of DRM certificates and licenses, as well as the lifecycle of MediaKeySession instances. MediaKeySession, in turn, is responsible for authorizing specific content and enabling its decryption through integration with Media Kit or AVCodec Kit for playback.

#### How to Develop

For detailed API descriptions, refer to [@ohos.multimedia.drm](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm).

1. Import the DRM Kit module.
  ```
  import { drm } from '@kit.DrmKit';
  ```
2. Import the BusinessError module to handle error codes from DRM Kit APIs.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
3. (Optional) Call [drm.getMediaKeySystems()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-f#drmgetmediakeysystems12) to obtain the name and ID list of the DRM solutions supported by the device.
  ```
  const descriptions: drm.MediaKeySystemDescription[] = drm.getMediaKeySystems();
  ```
  If the returned array is empty, no supported DRM solutions are available on the device.
4. (Optional) Call [drm.isMediaKeySystemSupported()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-f#drmismediakeysystemsupported) to check whether the device supports a specific DRM solution based on the name, MIME type, and content protection level.
  ```
  const byName = drm.isMediaKeySystemSupported(DRM_SOLUTION_NAME);
  // ...
  const byMimeType = drm.isMediaKeySystemSupported(DRM_SOLUTION_NAME, MIME_TYPE);
  // ...
  const byLevel = drm.isMediaKeySystemSupported(
    DRM_SOLUTION_NAME, MIME_TYPE, drm.ContentProtectionLevel.CONTENT_PROTECTION_LEVEL_SW_CRYPTO);
  // ...
  ```
  If the return value is **false**, the device does not support the specified DRM solution.
5. Call [drm.createMediaKeySystem()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-f#drmcreatemediakeysystem) to create a MediaKeySystem instance.
  ```
  mediaKeySystem = drm.createMediaKeySystem(DRM_SOLUTION_NAME);
  ```
  If the creation fails, **undefined** is returned, indicating that the device does not support this DRM solution.
6. (Optional) Call [on('keySystemRequired')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysystem#onkeysystemrequired) to set a MediaKeySystem status listener.
  Register the **keySystemRequired** callback to listen for DRM certificate request events. This event is triggered when a DRM certificate is needed. Complete the certificate request and handling process at this point.
  ```
  mediaKeySystem.on('keySystemRequired', (eventInfo: drm.EventInfo) => {
    console.info(`keySystemRequired extra:${eventInfo.extraInfo} data:${eventInfo.info}`);
    // Request and process the device DRM certificate.
  });
  ```
7. (Optional) Call [getCertificateStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysystem#getcertificatestatus) to obtain the status of the DRM certificate.
  ```
  const certificateStatus = mediaKeySystem.getCertificateStatus();
  ```
8. (Optional) Call [generateKeySystemRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysystem#generatekeysystemrequest) and [processKeySystemResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysystem#processkeysystemresponse) to generate a DRM certificate request and process its response.
  If the DRM certificate status is not **drm.CertificateStatus.CERT_STATUS_PROVISIONED**, generate a DRM certificate request and process its response.
  ```
  const provisionRequest = await mediaKeySystem.generateKeySystemRequest();
  ```
  ```
  // Send provisionRequest.data from the device DRM certificate request to the DRM certificate service over the network, obtain the certificate response, and process it.
  const provisionResponse = new Uint8Array([0x00, 0x00, 0x00, 0x00]); // Device DRM certificate response.
  await mediaKeySystem.processKeySystemResponse(provisionResponse);
  ```
9. Call [createMediaKeySession](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysystem#createmediakeysession) to create a MediaKeySession instance.
  Create a MediaKeySession instance with the default content protection level of the DRM solution.
  ```
  mediaKeySession = mediaKeySystem.createMediaKeySession();
  ```
10. (Optional) Set MediaKeySession status listeners.
  Listen for MediaKeySession instance events, including media key request, expiration, validity period updates, and change events.
  - Call [on('keyRequired')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession#onkeyrequired) to listen for media key request events. Complete the media key request and handling process at this point.
    ```
    mediaKeySession.on('keyRequired', (eventInfo: drm.EventInfo) => {
      console.info(`keyRequired info:${eventInfo.info} extraInfo:${eventInfo.extraInfo}`);
      // Request and process the media key.
    });
    ```
  - Call [on('keyExpired')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession#onkeyexpired) to listen for media key expiration events.
    ```
    mediaKeySession.on('keyExpired', (eventInfo: drm.EventInfo) => {
      console.info(`keyExpired info:${eventInfo.info} extraInfo:${eventInfo.extraInfo}`);
    });
    ```
  - Call [on('expirationUpdate')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession#onexpirationupdate) to listen for media key validity period update events.
    ```
    mediaKeySession.on('expirationUpdate', (eventInfo: drm.EventInfo) => {
      console.info(`expirationUpdate info:${eventInfo.info} extraInfo:${eventInfo.extraInfo}`);
    });
    ```
  - Call [on('keysChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession#onkeyschange) to listen for media key change events.
    ```
    mediaKeySession.on('keysChange', (keyInfo: drm.KeysInfo[], newKeyAvailable: boolean) => {
      for (let i = 0; i < keyInfo.length; i++) {
        console.info(`keysChange keyId:${keyInfo[i].keyId} value:${keyInfo[i].value}`);
      }
    });
    ```
11. (Optional) Call [requireSecureDecoderModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession#requiresecuredecodermodule) to check whether secure decoding is required.
  ```
  const needSecureDecoder = mediaKeySession.requireSecureDecoderModule(MIME_TYPE);
  ```
12. Call [generateMediaKeyRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession#generatemediakeyrequest) and [processMediaKeyResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession#processmediakeyresponse) to generate a media key request and process its response.
  When DRM information is obtained from protected content, generate a media key request and process its response to acquire a license for content authorization.
  ```
  // In an actual application, extract initData from the PSSH box of the media content.
  const initData = new Uint8Array([0x00, 0x01, 0x02, 0x03]);
  // Set optional data values as required by the DRM solution.
  const optionalData: drm.OptionsData[] = [{
    name: 'optionalDataName',
    value: 'optionalDataValue'
  }];
  const mediaKeyRequest = await mediaKeySession.generateMediaKeyRequest(
    MIME_TYPE, initData, drm.MediaKeyType.MEDIA_KEY_TYPE_ONLINE, optionalData);
  ```
  ```
  // Send mediaKeyRequest.data from the media key request to the DRM service over the network, obtain the media key response, and process it.
  const mediaKeyResponse = new Uint8Array([0x00, 0x00, 0x00, 0x00]); // Media key response.
  const offlineMediaKeyId = await mediaKeySession.processMediaKeyResponse(mediaKeyResponse);
  ```
13. (Optional) Call [restoreOfflineMediaKeys](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession#restoreofflinemediakeys) to restore offline media keys.
  ```
  await mediaKeySession.restoreOfflineMediaKeys(offlineMediaKeyId);
  ```
14. (Optional) Call [checkMediaKeyStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession#checkmediakeystatus) to check the status of media keys.
  ```
  const keyStatus = mediaKeySession.checkMediaKeyStatus();
  ```
15. (Optional) Call [getOfflineMediaKeyIds](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysystem#getofflinemediakeyids) to obtain the IDs of offline media keys, call [getOfflineMediaKeyStatus](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysystem#getofflinemediakeystatus) to obtain their status, and call [clearOfflineMediaKeys](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysystem#clearofflinemediakeys) to remove them.
  The media key ID is used for offline media key management.
  ```
  const offlineMediaKeyIds = mediaKeySystem.getOfflineMediaKeyIds();
  if (offlineMediaKeyIds.length > 0) {
    const offlineStatus = mediaKeySystem.getOfflineMediaKeyStatus(offlineMediaKeyIds[0]);
    mediaKeySystem.clearOfflineMediaKeys(offlineMediaKeyIds[0]);
  }
  ```
16. Destroy the MediaKeySession instance.
  Destroy the MediaKeySession instance when decryption is complete and the instance is no longer needed.
  ```
  mediaKeySession.destroy();
  ```
17. Destroy the MediaKeySystem instance.
  Destroy the MediaKeySystem instance when DRM operations are complete and the instance is no longer needed.
  ```
  mediaKeySystem.destroy();
  ```
