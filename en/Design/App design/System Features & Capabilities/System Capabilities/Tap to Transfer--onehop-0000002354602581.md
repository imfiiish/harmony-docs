---
title: "Tap to Transfer"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/onehop-0000002354602581
fileName: onehop-0000002354602581
lang: en
section: "Design > App design > System Features & Capabilities > System Capabilities"
updated: "2025-10-31 08:49:48"
---
# Tap to Transfer

Users can quickly share content over ultra-near-field communication by tapping devices together. Currently, the Tap to Transfer feature is supported between phones, and between phones and PCs. Phone-to-phone sharing is achieved by tapping the top ends of the devices together, while phone-to-PC sharing is initiated by gently tapping the top of the phone against the PC's screen. For development and adaptation guidelines, see [Share Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/share-introduction).

#### Use Scenarios

Tap to Transfer enables fast content transfer between devices. Supported content includes images, videos, networks, contacts, links, and more.

#### Interface Overview

Once a connection is successfully established for Tap to Transfer, a sharing page appears. It consists of the following four sections:

1. Wormhole area: Plays a wormhole animation at the top through which cards fly in and out when devices are successfully connected. This area does not support application customization.

2. Card area: Displays the shared content. The system provides five template types for ecosystem applications to use based on the content to share.

3. Information area: Shows the recipient's device information, including the Huawei ID avatar and device name. In one-to-many sharing scenarios, avatars are shown stacked. This area does not support application customization.

4. Operation area: The sender side shows guiding text, and the receiver side displays action buttons, indicating the interaction mode and intent. This area does not support application customization.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164946.82854987678455030849850011394215:50001231000000:2800:F7166165C55466749E48222CD6B81EFD9286468F40DB387029C464AA8AF44C48.png)

#### Card Templates

Five template types are available to cater to different content and service requirements. Choose the appropriate template for your application based on its specific needs. (Note: The contact card template is currently available only to the system Contacts app.)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164946.71832402886514984756447634791882:50001231000000:2800:F000B307902A0131171A264D380E1EA0C30BBE3BFA39F1358F861071FA6D611B.png)

#### Image/Video Card Template

1. Use scenario: sharing images or videos.

2. Integration: Applications must provide a preview image or video.

3. Card details: The card is displayed adaptively based on the original aspect ratio of the media. It supports aspect ratios ranging from 4:1 to 1:4. Media outside this range will be center-cropped.

Image/Video card on phones

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164947.84496603940519156749838505943527:50001231000000:2800:A4E1BD3630F28E728D158FFDA179DFE1194E9CA94142E1F998EEE74873A0185F.png)

Image/Video card on foldable devices

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164947.37784798308086594847510512505145:50001231000000:2800:14E37E76C8BEFC055D69AE07BB31D2BDD96D8C8CCF41274E0758F128F38BF70D.png)

#### File Card Template

1. Use scenario: sharing files, Wi-Fi, or personal hotspots.

2. Integration: Applications must provide the primary and secondary text. The primary text should be the file name and type and the secondary text should be the file size.

3. Card details: The card aspect ratio is fixed at 4:3.

File card on phones

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164947.65916663954181488130535137314054:50001231000000:2800:A88F7E899614766A631AD8E24C1663833F87AF3330E024C84B085A49764D0393.png)

File card on foldable devices

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164947.48335823292220547108405442414428:50001231000000:2800:5CCC6BBC3E96C6BAF1B86B349FB85F979488A79FA9D97DE6F6ED7AE624A61D08.png)

#### Link Card Template

1. Use scenario: sharing links, such as music links, video links, and product links.

2. Integration: Applications must provide the primary and secondary text, preview image, and application icon. For contact card sharing, a user avatar is also required.

3. Card details: The recommended preview image aspect ratios are 4:3, 1:1, and 16:9. Applications should provide preview images in these ratios whenever possible. Images with ratios outside the 4:3 to 16:9 range will be center-cropped.

Link card on phones

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164947.15837842697895533127057415413564:50001231000000:2800:0DE5F10DD94757C8D9258B972CF245E77045E4FD63A5C3A58C29B153E37D608A.png)

Link card on foldable devices

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164947.04132165913626737829978746056172:50001231000000:2800:96A3A85D28BBDE20B7609241D3DECEDABBB03D01155D261E26D71049351C65AB.png)

Link card templates are divided into content sharing and contact card sharing. Applications should select the appropriate template based on the content to share.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164948.05410848863577010889465721416171:50001231000000:2800:CDD4F29E1143DCCBC3DB6653B26F6ECBE3B6CBD575D02DC70F1C89F9CA1AFEAD.png)

To prevent cropping, provide preview images in 4:3, 1:1, or 16:9 aspect ratios.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164948.16037179225205693517618882659724:50001231000000:2800:AA4D592618AF53DF5BFBC63A3333A975F26E5A337BA961992BB3284B612C9925.png)

For optimal display, select preview images with a clear subject, appropriate proportions, and no important information near the edges.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164948.13422636540342294969005559815770:50001231000000:2800:0BE377871B88ED16D8C0590B54129522922EAAA9190E76DCF2FEDFE472A54018.png)

#### Other-type Card Template

1. Use scenario: Tap to Transfer via system share panel and special scenarios without preview images.

2. Integration: Applications must provide the primary text, secondary text, and application icon.

3. Card details: When no preview image is provided, the default card style will be displayed.

Other-type card on phones

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164948.67124583425539730635023682061321:50001231000000:2800:7D58F0A484CC654AF34F0E7AC28A5ADF1975EF09F3933DACE903075868C63BD9.png)

Other-type card on foldable devices

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251031164948.70390049967157418337271013197902:50001231000000:2800:C29B98F7B57DD38CF7B25A461E66AD5BE559A9FF6FE9BA73D5E29ED39C1DAE71.png)
