---
title: "DRM Development (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/drm-c-dev-guide
fileName: drm-c-dev-guide
lang: en
section: "Guides and API references > Guides > Media > DRM Kit"
updated: "2026-12-02 11:47:26"
---
# DRM Development (C/C++)

#### When to Use

DRM Kit provides C/C++ APIs for comprehensive digital rights management, covering certificate management, license management, content authorization, and content decryption.

Its implementation is built around two core classes: MediaKeySystem and MediaKeySession. MediaKeySystem handles system-level management of DRM certificates and licenses, as well as the lifecycle of MediaKeySession instances. MediaKeySession, in turn, is responsible for authorizing specific content and enabling its decryption through integration with Media Kit or AVCodec Kit for playback.

#### How to Develop

For detailed API descriptions, see [DRM](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/capi-drm).

1. Import the DRM Kit module.
  ```
  // ...
  #include <cstring>
  #include <multimedia/drm_framework/native_drm_common.h>
  #include <multimedia/drm_framework/native_drm_err.h>
  #include <multimedia/drm_framework/native_mediakeysession.h>
  #include <multimedia/drm_framework/native_mediakeysystem.h>
  ```
2. Link the dynamic libraries in the CMake script.
  ```
  target_link_libraries(sample PUBLIC libnative_drm.so)
  ```
  Replace **sample** with your actual project name as needed.
3. Obtain the name and ID list of the DRM solutions supported by the device.
  ```
  uint32_t count = 3; // Set count to the actual number of DRM plugins supported by the current device.
  DRM_MediaKeySystemDescription descriptions[3];
  memset(descriptions, 0, sizeof(descriptions));
  Drm_ErrCode ret = OH_MediaKeySystem_GetMediaKeySystems(descriptions, &count);
  // ...
  ```
4. (Optional) Check whether the device supports a specific DRM solution based on the name, MIME type, and content protection level.
  ```
  bool isSupported = OH_MediaKeySystem_IsSupported3(name, mimeType, CONTENT_PROTECTION_LEVEL_SW_CRYPTO);
  // ...
  ```
5. Create a MediaKeySystem instance.
  ```
  Drm_ErrCode ret = OH_MediaKeySystem_Create(name, &mediaKeySystem);
  if (ret != DRM_ERR_OK || mediaKeySystem == nullptr) {
      // ...
      return log;
  }
  // ...
  ```
6. (Optional) Set the MediaKeySystem event listener callback.
  ```
  ret = OH_MediaKeySystem_SetCallback(mediaKeySystem, SystemCallBackWithObj);
  // ...
  ```
7. (Optional) Obtain the status of the DRM certificate.
  ```
  DRM_CertificateStatus certStatus = CERT_STATUS_NOT_PROVISIONED;
  ret = OH_MediaKeySystem_GetCertificateStatus(mediaKeySystem, &certStatus);
  // ...
  ```
8. (Optional) Generate a DRM certificate request and process its response.
  ```
  unsigned char request[MAX_DRM_PROVISION_BUF_SIZE] = {0x00};
  int32_t requestLen = MAX_DRM_PROVISION_BUF_SIZE;
  char defaultUrl[2048] = {0x00};
  int32_t defaultUrlLen = 2048;
  ret = OH_MediaKeySystem_GenerateKeySystemRequest(mediaKeySystem, request, &requestLen, defaultUrl, defaultUrlLen);
  // ...
  ```
  ```
  // Send the device DRM certificate request to the DRM service over the network to obtain keySystemResponse. Pass in the actual response data.
  unsigned char keySystemResponse[MAX_DRM_PROVISION_BUF_SIZE] = {0x00};
  ret = OH_MediaKeySystem_ProcessKeySystemResponse(mediaKeySystem, keySystemResponse, sizeof(keySystemResponse));
  // ...
  ```
9. (Optional) Obtain the maximum content protection level supported by the device.
  ```
  DRM_ContentProtectionLevel level = CONTENT_PROTECTION_LEVEL_UNKNOWN;
  ret = OH_MediaKeySystem_GetMaxContentProtectionLevel(mediaKeySystem, &level);
  // ...
  ```
10. Create a MediaKeySession instance.
  ```
  DRM_ContentProtectionLevel securityLevel = CONTENT_PROTECTION_LEVEL_SW_CRYPTO;
  ret = OH_MediaKeySystem_CreateMediaKeySession(mediaKeySystem, &securityLevel, &mediaKeySession);
  // ...
  ```
11. (Optional) Set the MediaKeySession event listener callback.
  ```
  OH_MediaKeySession_Callback sessionCallback = { SessionEventCallBackWithObj, SessionKeyChangeCallBackWithObj };
  ret = OH_MediaKeySession_SetCallback(mediaKeySession, &sessionCallback);
  // ...
  ```
12. (Optional) Check whether secure decoding is required.
  ```
  bool requireSecureDecoder = false;
  ret = OH_MediaKeySession_RequireSecureDecoderModule(mediaKeySession, mimeType, &requireSecureDecoder);
  // ...
  ```
13. Generate a media key request and process its response to request a license for content authorization.
  ```
  DRM_MediaKeyRequest mediaKeyRequest;
  DRM_MediaKeyRequestInfo info;
  // initData corresponds to the PSSH data in the media stream. Pass in the actual data.
  unsigned char initData[512] = {0x00};
  memset(&info, 0, sizeof(DRM_MediaKeyRequestInfo));
  info.initDataLen = sizeof(initData);
  info.type = MEDIA_KEY_TYPE_ONLINE; // MEDIA_KEY_TYPE_ONLINE: online media key request; MEDIA_KEY_TYPE_OFFLINE: offline media key request.
  memcpy(info.mimeType, (char *)"video/mp4", sizeof("video/mp4"));
  memcpy(info.initData, initData, sizeof(initData));
  memcpy(info.optionName[0], (char *)"optionalDataName", sizeof("optionalDataName"));
  memcpy(info.optionData[0], (char *)"optionalDataValue", sizeof("optionalDataValue"));
  info.optionsCount = 1;
  ret = OH_MediaKeySession_GenerateMediaKeyRequest(mediaKeySession, &info, &mediaKeyRequest);
  // ...
  ```
  ```
  // Obtain mediaKeyResponse from the DRM service over the network. Pass in the actual response data.
  unsigned char mediaKeyId[128] = {0x00};
  int32_t mediaKeyIdLen = 128;
  unsigned char mediaKeyResponse[MAX_DRM_MEDIA_KEY_RESPONSE_BUF_SIZE] = {0x00};
  int32_t mediaKeyResponseLen = MAX_DRM_MEDIA_KEY_RESPONSE_BUF_SIZE;
  ret = OH_MediaKeySession_ProcessMediaKeyResponse(mediaKeySession, mediaKeyResponse,
      mediaKeyResponseLen, mediaKeyId, &mediaKeyIdLen);
  // ...
  ```
14. (Optional) Restore offline media keys.
  ```
  ret = OH_MediaKeySession_RestoreOfflineMediaKeys(mediaKeySession, mediaKeyId, mediaKeyIdLen);
  // ...
  ```
15. (Optional) Check the status of media keys.
  ```
  DRM_MediaKeyStatus mediaKeyStatus = {0};
  ret = OH_MediaKeySession_CheckMediaKeyStatus(mediaKeySession, &mediaKeyStatus);
  // ...
  ```
16. (Optional) Obtain the IDs of offline media keys, obtain their status, and clear them.
  ```
  DRM_OfflineMediakeyIdArray offlineMediaKeyIds;
  ret = OH_MediaKeySystem_GetOfflineMediaKeyIds(mediaKeySystem, &offlineMediaKeyIds);
  // ...
  if (ret == DRM_ERR_OK && offlineMediaKeyIds.idsCount > 0) {
      DRM_OfflineMediaKeyStatus offlineStatus = OFFLINE_MEDIA_KEY_STATUS_UNKNOWN;
      ret = OH_MediaKeySystem_GetOfflineMediaKeyStatus(mediaKeySystem, offlineMediaKeyIds.ids[0],
          offlineMediaKeyIds.idsLen[0], &offlineStatus);
      // ...
      ret = OH_MediaKeySystem_ClearOfflineMediaKeys(mediaKeySystem, offlineMediaKeyIds.ids[0],
          offlineMediaKeyIds.idsLen[0]);
      // ...
  }
  ```
17. Destroy the MediaKeySession instance.
  ```
  ret = OH_MediaKeySession_Destroy(mediaKeySession);
  // ...
  ```
18. Destroy the MediaKeySystem instance.
  ```
  ret = OH_MediaKeySystem_Destroy(mediaKeySystem);
  // ...
  ```
