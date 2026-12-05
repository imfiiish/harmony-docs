---
title: "Recommending Images Using the Photo Picker"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/smart-photopicker
fileName: smart-photopicker
lang: en
section: "Guides and API references > Guides > Media > Media Library Kit"
updated: "2026-12-02 11:47:29"
---
# Recommending Images Using the Photo Picker

If **RecommendationOptions** is specified when the **PhotoPicker** APIs are called, the images that match the recommendation conditions will be displayed in addition to the all images after all the images on the device have been analyzed. This feature helps reduce the time users spend on filtering images.

- Select an image of a specific type ([RecommendationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#recommendationtype11)), such as the ID card, bank card, driver's license, vehicle license, and QR code. The images matching the specified type will be displayed once they are found.
  For example, if QR code is specified in **RecommendationType**, the **QR code** tab page will be displayed, showing all the images containing a QR code in the Gallery.
- If **TextContextInfo** is specified, the system extracts the time, location, object, or activity based on the text information passed in by the application, and displays the recommended images on the photo Picker page based on the extracted information.
  For example, if **TextContextInfo** is "During the National Day holiday, I took my daughter to the Shanghai Wild Animal Park. We saw fierce elephants, beautiful flamingos, and the pandas she had been eagerly waiting to see. She was very happy!" and
  there are related photos on the phone, the photos of elephants, flamingos, and pandas taken at Shanghai Wild Animal Park are displayed on the **Recommendation** tab page.

#### Constraints

- The image recommendation feature depends on the image analysis result. The recommended images can be displayed only after the image analysis in the media library is complete.
  The system automatically performs image analysis when the device battery is sufficient and the temperature is normal or when the device is charging with the screen off.
  To parse the geographical location information contained in images, the device must be connected to the Internet.
- Currently, only images can be recommended.

#### How to Develop

**Prerequisites**

The photo Picker is implemented in either of the following ways:

- [Selecting Media Assets Using Picker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-photoviewpicker)
  When setting the **photoAccessHelper.PhotoSelectOptions** parameter, you must set the MIME type ([PhotoViewMIMETypes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photoviewmimetypes)) to **IMAGE_TYPE** or **IMAGE_VIDEO_TYPE**.
- [Accessing Images/Videos Using PhotoPickerComponent](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/component-guidelines-photoviewpicker)
  When setting the **pickerOptions** attribute of PhotoPickerComponent, set the MIME type ([PhotoViewMIMETypes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#photoviewmimetypes)) to **IMAGE_TYPE** or **IMAGE_VIDEO_TYPE**.

- If the MIME type is set to **IMAGE_TYPE** or **IMAGE_VIDEO_TYPE** and recommendation parameters are set in subsequent steps, files of the **Image** type will be recommended based on the specified parameters. The file type displayed on the **All** tab page is the same as that specified by **MIMEType**.
- If **MIMEType** is set to any other value, recommendation does not take effect. All photos filtered by the photo Picker are displayed.

The following uses **PhotoPickerComponent** as an example to describe how to implement image recommendation.

#### Recommending Images by Type

To recommend images of specific types, such as ID cards, bank cards, driver's licenses, vehicle licenses, and QR codes, you can set [RecommendationOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#recommendationoptions11).recommendationType to specify the image type to be recommended. For details about the supported image types, see [RecommendationType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-e#recommendationtype11).

```
let recommendationOptions: photoAccessHelper.RecommendationOptions = {
  recommendationType: photoAccessHelper.RecommendationType.QR_CODE // Set the type of images to recommend.
};
this.pickerOptions.recommendationOptions = recommendationOptions;// Assign the recommendation parameter to pickerOptions.recommendationOptions.
```

In this example, **PhotoPickerComponent** is used to recommend images.

If Picker APIs are used, assign the recommendation parameter to **photoSelectOptions.recommendationOptions**.

#### Recommending Images Based on Text Information

To recommend images based on text information during image and text editing, set [RecommendationOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-photoaccesshelper-class#recommendationoptions11).textContextInfo.

If both **recommendationType** and **textContextInfo** are set in **RecommendationOptions**, only **textContextInfo** takes effect.

```
let textInfo: photoAccessHelper.TextContextInfo = {
  text: 'During the National Day holiday, I took my daughter to the Shanghai Wild Animal Park. We saw fierce elephants, beautiful flamingos, and the pandas she had been eagerly waiting to see. She was very happy!'
};
let recommendationOptions: photoAccessHelper.RecommendationOptions = {
  textContextInfo: textInfo
};
this.pickerOptions.recommendationOptions = recommendationOptions;// Assign the recommendation parameter to pickerOptions.recommendationOptions.
```

In this example, **PhotoPickerComponent** is used to recommend images.

If Picker APIs are used, assign the recommendation parameter to **photoSelectOptions.recommendationOptions**.

#### Sample Code

- Implementing Image Recommendation with PhotoPicker
