---
title: "Observing Media Assets"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-notify-guidelines
fileName: photoaccesshelper-notify-guidelines
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit > Restricted Open Capabilities"
updated: "2026-12-02 11:47:42"
---
# Observing Media Assets

The photoAccessHelper module provides APIs to listen for changes of specified media assets.

Before you get started, obtain a PhotoAccessHelper instance and apply for required permissions. For details, see [Before You Start](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-preparation).

Unless otherwise specified, the PhotoAccessHelper instance obtained in [Before You Start](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-preparation) is used to call photoAccessHelper APIs. If the code for obtaining the PhotoAccessHelper instance is missing, an error will be reported to indicate that photoAccessHelper is not defined.

The APIs related to media asset change notifications can be called asynchronously only in callback mode. This section covers only some of these APIs. For details about all available APIs, see [Module Description](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper).

Unless otherwise specified, all the media assets to be obtained in this document exist in the database. If no media asset is obtained when the sample code is executed, check whether the media assets exist in the database.

#### Listening for a URI

Use [registerChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#registerchange) to listen for a URI. When the observed object changes, the registered callback will be invoked to return the value.

#### Listening for a Media Asset

Register a listener for a PhotoAsset instance. When the observed PhotoAsset changes, the registered callback will be invoked to return the change.

**Prerequisites**

- A PhotoAccessHelper instance is obtained.
- The application has the **ohos.permission.READ_IMAGEVIDEO** and **ohos.permission.WRITE_IMAGEVIDEO** permissions. For details, see [Requesting Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-preparation#requesting-permissions).

The following example describes how to register a listener for an image and then delete the image. A callback will be invoked when the image is deleted.

**How to Develop**

1. [Obtain a media asset](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-resource-guidelines#obtaining-media-assets).
2. Register a listener for the media asset.
3. Delete the media asset.

```
import { dataSharePredicates } from '@kit.ArkData';
import { photoAccessHelper } from '@kit.MediaLibraryKit';

// ...

async function example(phAccessHelper: photoAccessHelper.PhotoAccessHelper, context: Context) {
  let predicates: dataSharePredicates.DataSharePredicates = new dataSharePredicates.DataSharePredicates();
  predicates.equalTo(photoAccessHelper.PhotoKeys.DISPLAY_NAME, 'test.jpg');
  let fetchOptions: photoAccessHelper.FetchOptions = {
    fetchColumns: [],
    predicates: predicates
  };
  let fetchResult: photoAccessHelper.FetchResult<photoAccessHelper.PhotoAsset> | null = null;
  try {
    fetchResult = await phAccessHelper.getAssets(fetchOptions);
    let photoAsset: photoAccessHelper.PhotoAsset = await fetchResult.getFirstObject();
    console.info('getAssets photoAsset.uri : ' + photoAsset.uri);
    let onCallback = (changeData: photoAccessHelper.ChangeData) => {
      console.info('onCallback successfully, changeData: ' + JSON.stringify(changeData));
    }
    phAccessHelper.registerChange(photoAsset.uri, false, onCallback);
    await photoAccessHelper.MediaAssetChangeRequest.deleteAssets(context, [photoAsset]);
    // ...
  } catch (err) {
    console.error('onCallback failed with err: ' + err);
    // ...
  } finally {
    if (fetchResult !== null) {
      fetchResult.close();
    }
  }
}
```

#### Listening for an Album

Register a listener for an album. When the observed album changes, the registered callback will be invoked to return the change.

**Prerequisites**

- A PhotoAccessHelper instance is obtained.
- The application has the **ohos.permission.READ_IMAGEVIDEO** and **ohos.permission.WRITE_IMAGEVIDEO** permissions. For details, see [Requesting Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-preparation#requesting-permissions).

The following example describes how to register a listener for a user album and then rename the album. A callback will be invoked when the album is renamed.

**How to Develop**

1. [Obtain a user album](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-useralbum-guidelines#obtaining-a-user-album).
2. Register a listener for the user album.
3. Rename the user album.

```
import { dataSharePredicates } from '@kit.ArkData';
import { photoAccessHelper } from '@kit.MediaLibraryKit';

// ...

async function example(phAccessHelper: photoAccessHelper.PhotoAccessHelper) {
  let predicates: dataSharePredicates.DataSharePredicates = new dataSharePredicates.DataSharePredicates();
  let albumName: photoAccessHelper.AlbumKeys = photoAccessHelper.AlbumKeys.ALBUM_NAME;
  predicates.equalTo(albumName, 'test');
  let fetchOptions: photoAccessHelper.FetchOptions = {
    fetchColumns: [],
    predicates: predicates
  };

  let fetchResult: photoAccessHelper.FetchResult<photoAccessHelper.Album> | null = null;
  try {
    fetchResult = await phAccessHelper.getAlbums(
      photoAccessHelper.AlbumType.USER,
      photoAccessHelper.AlbumSubtype.USER_GENERIC,
      fetchOptions);
        
    let album: photoAccessHelper.Album = await fetchResult.getFirstObject();
    console.info('getAlbums successfully, albumUri: ' + album.albumUri);

    let onCallback = (changeData: photoAccessHelper.ChangeData) => {
      console.info('onCallback successfully, changeData: ' + JSON.stringify(changeData));
    }
    phAccessHelper.registerChange(album.albumUri, false, onCallback);
    album.albumName = 'newAlbumName' + Date.now();
    await album.commitModify();
    // ...
  } catch (err) {
    console.error('onCallback failed with err: ' + err);
    // ...
  } finally {
    if (fetchResult !== null) {
      fetchResult.close();
    }
  }
}
```

#### Fuzzy Listening

1. You can set **forChildUris** to **true** to enable fuzzy listening.
  If **uri** is an album URI, the value **true** of **forChildUris** enables listening for the changes of the files in the album, and the value **false** enables listening for only the changes of the album itself.
2. If **uri** is **photoAsset**, there is no difference whether **forChildUris** is **true** or **false**.
3. If **uri** is **DefaultChangeUri**, **forChildUris** must be **true**. If **forChildUris** is set to **false**, the URI cannot be found and no message can be received.

#### Listening for All PhotoAssets

Register a listener for all PhotoAsset instances. When a PhotoAsset instance changes, the registered callback will be invoked.

**Prerequisites**

- A PhotoAccessHelper instance is obtained.
- The application has the **ohos.permission.READ_IMAGEVIDEO** and **ohos.permission.WRITE_IMAGEVIDEO** permissions. For details, see [Requesting Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-preparation#requesting-permissions).

The following example describes how to register a listener for all media assets and then delete a media asset. A callback will be invoked when the media asset is deleted.

**How to Develop**

1. Register a listener for all media assets.
2. [Obtain a media asset](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-resource-guidelines#obtaining-media-assets).
3. Delete the media asset.

```
import { dataSharePredicates } from '@kit.ArkData';
import { photoAccessHelper } from '@kit.MediaLibraryKit';

// ...

async function example(phAccessHelper: photoAccessHelper.PhotoAccessHelper, context: Context) {
  let onCallback = (changeData: photoAccessHelper.ChangeData) => {
    console.info('onCallback successfully, changeData: ' + JSON.stringify(changeData));
  }
  phAccessHelper.registerChange(photoAccessHelper.DefaultChangeUri.DEFAULT_PHOTO_URI, true, onCallback);
  let predicates: dataSharePredicates.DataSharePredicates = new dataSharePredicates.DataSharePredicates();
  let fetchOptions: photoAccessHelper.FetchOptions = {
    fetchColumns: [],
    predicates: predicates
  };
  let fetchResult: photoAccessHelper.FetchResult<photoAccessHelper.PhotoAsset> | null = null;
  try {
    fetchResult = await phAccessHelper.getAssets(fetchOptions);
    let photoAsset: photoAccessHelper.PhotoAsset = await fetchResult.getFirstObject();
    console.info('getAssets photoAsset.uri : ' + photoAsset.uri);
    await photoAccessHelper.MediaAssetChangeRequest.deleteAssets(context, [photoAsset]);
    // ...
  } catch (err) {
    console.error('onCallback failed with err: ' + err);
    // ...
  } finally {
    if (fetchResult !== null) {
      fetchResult.close();
    }
  }
}
```

#### Unregistering Listening for a URI

Use [unRegisterChange](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-photoaccesshelper#unregisterchange) to unregister the listening for the specified URI. Multiple listeners can be registered for a URI. If multiple listener callbacks exist, you can specify a callback to unregister a specific listener. If no callback is specified, all listeners of the URI will be unregistered.

**Prerequisites**

- A PhotoAccessHelper instance is obtained.
- The application has the **ohos.permission.READ_IMAGEVIDEO** and **ohos.permission.WRITE_IMAGEVIDEO** permissions. For details, see [Requesting Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-preparation#requesting-permissions).

The following example describes how to unregister the listening for an image and then delete the image. The unregistered listener callback will not be invoked when the image is deleted.

**How to Develop**

1. [Obtain a media asset](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-resource-guidelines#obtaining-media-assets).
2. Unregister listening for the URI of the media asset obtained.
3. Delete the media asset.

```
import { dataSharePredicates } from '@kit.ArkData';
import { photoAccessHelper } from '@kit.MediaLibraryKit';

// ...

async function example(phAccessHelper: photoAccessHelper.PhotoAccessHelper, context: Context) {
  let predicates: dataSharePredicates.DataSharePredicates = new dataSharePredicates.DataSharePredicates();
  predicates.equalTo(photoAccessHelper.PhotoKeys.DISPLAY_NAME, 'test.jpg');
  let fetchOptions: photoAccessHelper.FetchOptions = {
    fetchColumns: [],
    predicates: predicates
  };
  let fetchResult: photoAccessHelper.FetchResult<photoAccessHelper.PhotoAsset> | null = null;
  try {
    fetchResult = await phAccessHelper.getAssets(fetchOptions);
    let photoAsset: photoAccessHelper.PhotoAsset = await fetchResult.getFirstObject();
    console.info('getAssets photoAsset.uri : ' + photoAsset.uri);
    let onCallback1 = (changeData: photoAccessHelper.ChangeData) => {
      console.info('onCallback1, changeData: ' + JSON.stringify(changeData));
    }
    let onCallback2 = (changeData: photoAccessHelper.ChangeData) => {
      console.info('onCallback2, changeData: ' + JSON.stringify(changeData));
    }
    phAccessHelper.registerChange(photoAsset.uri, false, onCallback1);
    phAccessHelper.registerChange(photoAsset.uri, false, onCallback2);
    phAccessHelper.unRegisterChange(photoAsset.uri, onCallback1);
    await photoAccessHelper.MediaAssetChangeRequest.deleteAssets(context, [photoAsset]);
    // ...
  } catch (err) {
    console.error('onCallback failed with err: ' + err);
    // ...
  } finally {
    if (fetchResult !== null) {
      fetchResult.close();
    }
  }
}
```
