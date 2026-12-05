---
title: "Page Indicator"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/swiper-0000001956947629
fileName: swiper-0000001956947629
lang: en
section: "Design > App design > Components > Navigation Components"
updated: "2025-10-31 08:48:09"
---
# Page Indicator

Page indicators are a common navigation component used in UI design. They are usually used to display the switching relationship between multiple views and UI content pages. Page indicators intuitively show the number of content pages in a series and indicate which page is currently being displayed. The content pages indicated by the page indicators are of equal importance. For details about the APIs for development, see [Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper).

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164808.13481300718459951072617285990680:50001231000000:2800:6357F9542370EEBBBC2B455FBAACA1DCC70544F84FEC61BD0408B1302340A45A.png)

#### How to Use

**Use page indicators when a user browses multiple pages in sequence and needs to be aware of the number of content pages and which page is currently being displayed.** The forms of page indicators depend on the number of content pages. The page indicator must be synchronized with the view or content page. The page indicator corresponding to the current view or page must be highlighted. A user can tap or scroll page indicators to switch between views or content pages. The interaction response should be timely and smooth.

**Set page indicators to scroll cyclically (that is, return to the first indicator from the last indicator), if there are a large number of views or content pages.** The interaction behavior of page indicators must be consistent within the same product to avoid confusing users.

#### Visual Rules

**Page indicators are usually in circular shapes or other simple geometric shapes rather than designed with too complex graphics.** Generally, page indicators consist of a series of dots. Each dot represents a view or a content page. Page indicators should neither be too big or small, otherwise they may occupy too much space or affect the visibility.

**The page indicator corresponding to the current view or page should have a clear visual distinction, such as fill color or zoom.** Generally, the activated dot is highlighted with a clear color contrast and bright color to differentiate itself from other dots. The switching between different dots has an obvious animation effect for distinction. The color of page indicators should match the overall visual style of the product. Avoid using over-bright colors that affect the appearance.

**Page indicators must be properly laid out to avoid covering other important content.** The operation area is displayed in the lower middle or lower left corner of the banner card. The page indicators are placed at the center of the entire page and displayed below the text information.

**Types**

**Dot Indicators**

They are used when the number of pages is small. The number of dot indicators indicates the number of pages, and the highlighted dot indicator indicates the position of the current page. When you move the cursor to a dot indicator, switch arrows are displayed on the left and right of the dot indicators, and the dot indicators appear in the hover effect. A backing panel in the floating state is added. When you move the cursor to an arrow, a backing panel in the floating state is also added to the arrow.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164808.31462866529240076354298868789186:50001231000000:2800:2B27A9EB49C199EA3405C934BB99C04139DC023D0D30EFA3AC86070FAF973100.png)

**Numeric Indicators**

They are used when there are a large number of pages so that users can easily locate the position of the current page. The first number indicates the current page, and the last number indicates the total pages. When you move the cursor to a number, switch arrows are displayed on the left and right of the numeric indicators. When you move the cursor to an arrow, a backing panel in the floating state is also added to the arrow.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164808.51565032596490904954481554583173:50001231000000:2800:59D0F22CA32BFFF3EC7A92C9A9A71CCD3EF844FEF97D4DD89147D96F1CD508B6.png)

**Switch Arrow**

It is used to view content by swiping left or right when users do not need to be aware of the number of content items. For example, the image viewing page in Gallery and the details page on AppGallery.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164808.32074591868107946649910622897266:50001231000000:2800:1BD3D14CA9728FA658F504C7852F6D9A94209E88BD702140EB511CE4413AEB71.png)

**Page Indicators on Wearables**

On a smart watch, the page indicator is located below the content, and uses small dots and a dash.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164809.88745870610691034740246958457846:50001231000000:2800:24C98BD245EA72E92D38B10B7F0D198A01EDD93428748D697B525A589063D3DC.png)

Usage:

1. The page indicator is displayed once a user opens an app and automatically disappears in 2s if no operation is performed. Touching the screen or pressing the watch crown brings back the page indicator.
2. By default, the page indicator does not automatically scroll the screens. Users must swipe left or right to scroll or refresh the screen.
3. The number of dots matches the total number of available screens. Limit the number of dots shown on a single screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164809.92512512059587857614233251229549:50001231000000:2800:547452EEBAC9FABFE4D5A6A22115DF8AACB18F0899CF972A90FBE955EE95AB60.png)

#### Development Documents

[Swiper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-swiper)
