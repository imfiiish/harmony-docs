---
title: "Photo & Video Applications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples3-0000001746498074
fileName: responsive-design-examples3-0000001746498074
lang: en
section: "Design > App design >  Application Design Best Practices"
updated: "2025-11-04 01:57:33"
---
# Photo & Video Applications

Photo and video applications are applicable to scenarios including shooting, image/video browsing, and image/video beautification editing. These applications often feature functionalities such as photo editing, watermarking, text overlay, and special effect processing, allowing users to make their images more visually appealing and more likely to be shared.

These applications feature the following:

- Concise UI
- Easy to operate
- Rich image processing functions
- Batch processing capability, high efficiency, and experience optimization

#### Immersive Photographing

#### Adaptive Layout

During shooting, the position of buttons such as the shutter button is automatically adjusted based on a physical size and a holding manner of different devices, to provide easier operation experience on a large-sized screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095731.82021001422199868778013253385910:50001231000000:2800:E963633802BD106C7EA046D66F606A8BBEB9DA2E3600AA3F47F7F4FE471E72B2.jpg)

#### Image Browsing

Increase the number of images per row as screen width expands, but avoid information overcrowding. Display four, six, and eight images per row on smartphones, foldable devices, and tablets, respectively. Show the sidebar directory by default on tablets.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095731.11056191199485412847230588860430:50001231000000:2800:55A53BA3022F749C8BC634A2163F12382D700ED5DA23DE3732188A87FA9C62FD.jpg)

It is recommended that the image browsing page supports pinch gestures for adjusting the number of displayed columns.

For details about how to adjust the number of grid columns using pinch gestures, see [PinchGesture](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-basic-gestures-pinchgesture).

#### Image Picker

It is recommended that the image picker page automatically adjust the layout and size based on the screen size.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095732.77337233961599581953411361920635:50001231000000:2800:9FA4CC3C3A352CA10D48E5F6938A3A46EE4175D0082832859356A184776B93BE.png)

#### Viewing Image Details

For full-screen image viewing scenarios, ensure that images are fully displayed across all devices without any cropping or truncation.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095732.19001643446120376659480120215297:50001231000000:2800:919B0BB3DDC64F51CCB527D008FBA5FC57FAED82C2BBD9BFF8FD4BCEEDFF2360.png)

#### Image Editing

It is recommended that the image or video editing page default to the up-down layout on smartphones and foldable devices, and default to the left-right layout on tablets and PCs. It is also recommended that on foldable devices, a layout switch button be provided on the image or video editing page to allow for manual layout adjustment.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095733.26360462379925735067515510222724:50001231000000:2800:C86BC010D62A7F7C818E4A02DF84775C131ADEC915C3A8AAB216F2EF40A71415.jpg)

The following is an example of switching between the up-down and left-right layouts on a foldable device:
