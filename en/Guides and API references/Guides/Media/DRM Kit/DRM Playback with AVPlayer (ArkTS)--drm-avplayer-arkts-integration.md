---
title: "DRM Playback with AVPlayer (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/drm-avplayer-arkts-integration
fileName: drm-avplayer-arkts-integration
lang: en
section: "Guides and API references > Guides > Media > DRM Kit"
updated: "2026-12-02 11:47:27"
---
# DRM Playback with AVPlayer (ArkTS)

To play DRM-protected content using AVPlayer, you can use the ArkTS APIs provided by DRM Kit and Media Kit.

#### How to Develop

1. Import the DRM Kit and Media Kit modules.
  ```
  import { drm } from '@kit.DrmKit';
  import { media } from '@kit.MediaKit';
  ```
2. Import the BusinessError module to handle error codes from DRM Kit APIs.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
3. Call [media.createAVPlayer()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-f#mediacreateavplayer9) to create an AVPlayer instance and set a DRM information listener.
  ```
  private playerHandle?: media.AVPlayer;
  
  async initPlayer(): Promise<void> {
    this.playerHandle = await media.createAVPlayer();
    this.playerHandle.on('mediaKeySystemInfoUpdate', async (mediaKeySystemInfo: drm.MediaKeySystemInfo[]) => {
      console.info('player has received drmInfo signal: ' + JSON.stringify(mediaKeySystemInfo));
      // Process DRM information: create MediaKeySystem and MediaKeySession instances based on the uuid, then request and process the media key.
      try {
        await this.processDrmInfo(mediaKeySystemInfo);
      } catch (err) {
        const e = err as BusinessError;
        console.error(`processDrmInfo failed, code: ${e.code}, message: ${e.message}`);
      }
    });
  }
  ```
4. Call [drm.createMediaKeySystem()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-f#drmcreatemediakeysystem) and [createMediaKeySession()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysystem#createmediakeysession-1) to create MediaKeySystem and MediaKeySession instances based on the UUID in the DRM information.
  ```
  private mediaKeySystem?: drm.MediaKeySystem;
  private mediaKeySession?: drm.MediaKeySession;
  
  async processDrmInfo(mediaKeySystemInfo: drm.MediaKeySystemInfo[]): Promise<void> {
    const drmInfoArr: drm.MediaKeySystemInfo[] = mediaKeySystemInfo;
    for (let i = 0; i < drmInfoArr.length; i++) {
      console.info('drmInfoArr - uuid: ' + drmInfoArr[i].uuid);
      console.info('drmInfoArr - pssh: ' + drmInfoArr[i].pssh);
      const description: drm.MediaKeySystemDescription[] = drm.getMediaKeySystems();
      let solutionName: string = 'com.wiseplay.drm';
      for (let item of description) {
        if (drmInfoArr[i].uuid == item.uuid) {
          solutionName = item.name;
        }
      }
      // Obtain mimeType from the track information of the playback content (for example, AVPlayer.getTrackDescription()) or a known media source.
      // drm.MediaKeySystemInfo does not contain a mimeType field, so mimeType cannot be obtained directly from drmInfoArr[i].
      const mimeType: string = 'video/mp4';
      const isSupported: boolean = drm.isMediaKeySystemSupported(solutionName, mimeType);
      if (isSupported) {
        this.mediaKeySystem = drm.createMediaKeySystem(solutionName);
        this.mediaKeySession = this.mediaKeySystem.createMediaKeySession();
        // Request and process the media key.
        await this.processMediaKey(drmInfoArr[i].pssh, mimeType);
      }
    }
    // Set the decryption session after requesting and processing the media key.
    this.setDecryptionConfig();
  }
  ```
5. Call [generateMediaKeyRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession#generatemediakeyrequest) to generate a media key request, and call [processMediaKeyResponse](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession#processmediakeyresponse) to process its response.
  ```
  async processMediaKey(pssh: Uint8Array, mimeType: string): Promise<void> {
    if (this.mediaKeySession === undefined) {
      return;
    }
    const initData: Uint8Array = new Uint8Array(pssh);
    const optionsData: drm.OptionsData[] = [{
      name: 'optionalDataName',
      value: 'optionalDataValue'
    }];
    try {
      const licenseRequest = await this.mediaKeySession.generateMediaKeyRequest(
        mimeType, initData, drm.MediaKeyType.MEDIA_KEY_TYPE_ONLINE, optionsData);
      console.info('generateMediaKeyRequest success, type: ' + licenseRequest.mediaKeyRequestType);
      // Send licenseRequest.data from the media key request to the DRM service over the network, obtain the media key response, and process it.
      const licenseResponse = new Uint8Array([0x00, 0x00, 0x00, 0x00]); // Media key response.
      await this.mediaKeySession.processMediaKeyResponse(licenseResponse);
    } catch (err) {
      const e = err as BusinessError;
      console.error(`generateMediaKeyRequest or processMediaKeyResponse failed, code: ${e.code}`);
    }
  }
  ```
6. Call [requireSecureDecoderModule](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-drm-mediakeysession#requiresecuredecodermodule) and [setDecryptionConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-media-avplayer#setdecryptionconfig11) to set the decryption session after the media key response is successfully processed.
  ```
  setDecryptionConfig(): void {
    if (this.playerHandle === undefined || this.mediaKeySession === undefined) {
      return;
    }
    // Obtain the codec MIME type (for example, video/avc) from the track information and pass it to requireSecureDecoderModule.
    const svp: boolean = this.mediaKeySession.requireSecureDecoderModule('video/avc');
    this.playerHandle.setDecryptionConfig(this.mediaKeySession, svp);
  }
  ```
7. Destroy the AVPlayer instance and destroy the MediaKeySession and MediaKeySystem instances based on the released event.
  ```
  async releasePlayer(): Promise<void> {
    if (this.playerHandle === undefined) {
      return;
    }
    // Release the AVPlayer instance and destroy the MediaKeySession and MediaKeySystem instances when the released event is received.
    this.playerHandle.on('stateChange', async (state: string, reason: media.StateChangeReason) => {
      if (state == 'released') {
        this.mediaKeySession?.destroy();
        this.mediaKeySystem?.destroy();
        this.mediaKeySession = undefined;
        this.mediaKeySystem = undefined;
        this.playerHandle = undefined;
        // ...
      }
    });
    await this.playerHandle.release();
  }
  ```
