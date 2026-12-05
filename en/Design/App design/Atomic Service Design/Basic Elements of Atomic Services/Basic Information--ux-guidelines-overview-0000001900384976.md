---
title: "Basic Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/ux-guidelines-overview-0000001900384976
fileName: ux-guidelines-overview-0000001900384976
lang: en
section: "Design > App design > Atomic Service Design > Basic Elements of Atomic Services"
updated: "2025-10-31 09:28:29"
---
# Basic Information

Each atomic service has an independent icon and name. The basic information is displayed on the atomic service market and atomic service panel based on the scenario.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172826.81500107815244306851692892775521:50001231000000:2800:BEE060A5EDA18AAFFA975282F62A859F13A847A1762339A77D257B1407C85FBA.png)

#### Name

The atomic service name must be short, easy to understand, and easy to remember. To ensure the display effect, it is recommended that the service name contain a maximum of eight Chinese characters.

#### Icon

Atomic service icons inherit the design language system of HarmonyOS and are obviously different from application icons. On an atomic service icon, the inner circle indicates completeness and independence, and the outer decorative line indicates the precise control, universal coordination, and seamless hopping features.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172826.57337581689737020153985372793960:50001231000000:2800:B09A20E924BCB5A9F92F060180C44F7BE8957AB9DAFBB8E4BED623E9A16C368A.png)

DevEco Studio provides the [atomic service icon generation tool](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-icon-generation) to help you quickly generate atomic service icons in a unified style. With this tool, you only need to upload a square resource image as required, and the tool automatically crops the image to generate a complete atomic service icon.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172827.70376110842771697476195807864555:50001231000000:2800:144ABB3923E9A44C400C45684BC9ACDDEF6D7B7CE445D9E87E5B67D32D8DCE2D.png)

#### Requirements for Square Resource Images to Be Uploaded

The square images uploaded to the atomic service icon generation tool must meet the following requirements:

- Format: static images in .png, .jpeg, or .jpg format
- Size: 1024 px × 1024 px (square)
- Background: opaque
- Quality: The icon's content is distinct and legible, with no blurring, aliasing, or distortion present.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172827.79129172809522822973874487065924:50001231000000:2800:D93276376408AB5DC94984935A16E0745A35A9577E7DD35BC39CED1264C7C3F9.png)

#### Icon Resource Design

(1) When generating an atomic service icon, the icon generation tool proportionally scales the uploaded square image to the size of the center circle, and then uses the square image mask for cropping to match the circular shape of the center circle. You must ensure that the dominant element of an icon occupies a moderate proportion when designing icons, avoiding issues where the dominant element is too large, causing the icon content to be displayed incompletely, or too small, making the icon appear sparse and unbalanced. It is recommended that the dominant element of an icon occupy 77% of the image.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172827.69219721612596303501785339663188:50001231000000:2800:72DC5E303C3DC5FD605570DBA9330EE692B7AAD4145AA25003077D4F0BD89BE1.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172827.91058085074204383997197062210798:50001231000000:2800:9862EA2635F0AD677C1CC540F3860CA8A9AD524AA6C9D7DD3B79745E41865EF5.png)

(2) The background of the uploaded resource image must be opaque, and the size of the resource image must meet the requirements. Avoid incomplete filling of the center circle of icons due to a mismatched size or an inappropriate background. (Note: Ensure that the center circle of the generated atomic service icon is a full circle that is fully filled.)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172828.77826253098438344372061799628391:50001231000000:2800:A0FAA09D8858BE1218813FDCE1B6A67879A1B5AF837B01ADEC256D81CE5BA2F8.png)

(3) Avoid using text or graphic elements such as the red dot and **HOT** label in icons that may mislead users.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172828.84804222815480363918749109311713:50001231000000:2800:F43C9ED6A0DAC3A12A39F71937195399565CD6DD5F5DC020120404EE7FC9C2EA.png)

(4) Avoid using pure white or black as the outer circumference line of an atomic service icon. Otherwise, it cannot be clearly identified on the pure white or pure black UI background. When the center circle background is pure white or pure black, a stroke must be added to the circle to ensure that the outer line of the icon's center circle is clearly visible.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172828.70589266540476791616580721115497:50001231000000:2800:EE6B4D360ED278B8D8D32BC928E93975E8E768B94D1CCE4A14B8E603C3802E93.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172829.24535048492066906472094366165159:50001231000000:2800:B3E138DDBDC98CB63D9A350AC4B721DD1D40483FA4108604A36353CA39E9AB52.png)

(5) If you are developing multiple atomic services, add service name tags to the icons to distinguish different services. Avoid using the same atomic service icon for different atomic services.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031172829.52386220218215326977099326272801:50001231000000:2800:2C0F34F190E2746013970212F3450B047D9852EEBE0F879657393F831F19304E.png)
