---
title: "Social Communication Applications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/responsive-design-examples2-0000001793536901
fileName: responsive-design-examples2-0000001793536901
lang: en
section: "Design > App design >  Application Design Best Practices"
updated: "2025-11-04 01:57:31"
---
# Social Communication Applications

The social communication scenario mainly involves applications for social feeds, instant messaging, calls, and conferences. This scenario aims to enable users to enjoy efficient browsing and interaction, which requires an application to avoid displaying some elements too large because this may deteriorate the interaction efficiency on the large screen. You are advised to focus on the adaptation of the following pages for better user experience: home page, details page, instant messaging page, and call page.

#### IM Chatting in the Split-View Layout

|  |
| --- |
| You are advised to use the split-view layout for IM chatting to display the message list on the left and message details on the right. In the split-view layout, the list on the left remains unchanged, and the content of the next level can be displayed on the right. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095716.12758651575810490434706844031362:50001231000000:2800:89BB3C5FE29059150A3CF77C715DBC623AD7CB93554883FC92EB2702B695D0E2.png) ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095716.81722583035444486175328730284574:50001231000000:2800:102FAFF580B693EA6A611D716FD5DB038E21174E3DD1BABB50F1B36E19224CE8.png) |

The following are examples of design in an IM chatting scenario on multiple devices:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095716.29620549510359736019596083982828:50001231000000:2800:B9A927EC96C221A4CAE4BBCADDE40A1302A4847BFC6A28FC943FE1E5F3D0C12E.png)

For details about how to develop the split-view mode, see [Instant Messaging](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-communication-app#section18771832172516).

#### In-Application Split-Screen Mode

When a user opens the content such as atomic services, web pages, documents, and video calls in an application, a split-screen entry is provided to implement shopping while chatting or watching while chatting. The following is an example of displaying the in-application split-screen entry when an atomic service is launched during IM chatting:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095717.85501700054155511699874032686367:50001231000000:2800:8FC741953FFA6561A288A52613B5009DC2F3CCD350AA020CD0CF5E7943D9487F.png)

The following is an example of displaying the in-application split-screen entry when a document is opened during IM chatting:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095717.30197817935803893388738159318921:50001231000000:2800:FF3011454705EC07EA960ED408876EC129925CFD66C5C441A187681B396150DD.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095717.92074152971196242553899763879059:50001231000000:2800:E920AA42ADD71536AEB8157D84BC27FA6EE5A478C48111CCF94B3486AA0F94F0.png)

The following is an example of touching the split-screen button displayed during a video call to enable the in-application split-screen mode:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095717.04144760269877074830725296908384:50001231000000:2800:6C957156BBD5FBD54C43AA2A5C0D4344DF1E6806FC6DB685326B604C40B08660.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095717.82718855949592371948873386967247:50001231000000:2800:D1FE8675B9C6EAAECD875A71CAEC79A8BE0F5DEB653CF41D05F842A5614985AF.png)

The following are examples of using the in-application split-screen mode on a foldable device, a tablet, and a PC:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095717.96932155418126380120702310983118:50001231000000:2800:502E620EA9B278B34E592D5BD15624A338DDE2C4149FCC5C26D27B6493B5823C.png)

#### Video Call

#### Two-Party Video Call

|  |
| --- |
| Provide full-screen immersive video images in video call scenarios. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095718.22725913040345197535339915360689:50001231000000:2800:D49DB0403D42E9DF5483C841D00A0B26F0A801FAD572B6B7B1A4662EEBE93AC4.png) |

Video calls need to adapt to the propped up state to avoid displaying images or operation buttons in the crease area in the middle. The upper half of the screen displays the video image, and the lower half displays the operation buttons. Prevent the image of the other party from being displayed horizontally during a video call in the propped up state.

Paradigm 1:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095718.61389531765229220498742717213150:50001231000000:2800:841ACC20CC3137C28F2982BF888C6BAC3D191647A24734C2342923232582A9E8.jpg)

Immersive call effects can also be provided when the device is in the propped up state.

Paradigm 2:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095718.47147736729007498305760621003099:50001231000000:2800:D175AE4CABAA25D3A92224AE612626E881BDC708AE7AE7A7128845853AD31CC0.jpg)

#### Multi-Party Video Call

|  |
| --- |
| During a multi-party call, the viewfinder can be responsively designed based on the physical size of the device to provide a comfortable layout with the maximum screen-to-body ratio. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095719.21801705033650596986366823098884:50001231000000:2800:E371C47324F6930A9506F3D99E6F091DAA6DF455F2F386A88723A9A5DB85791F.png) |
|  |
| The following are examples of the responsive layout for a multi-party call: ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095719.42408463435521911596226342417916:50001231000000:2800:C6085A2A3B9782FAC915DE74EA777CD0578EB350047E4B814A0F2FA60EFEB732.png) |
|  |
| The following are examples of the aspect ratio layout and evenly distributed layout of the same viewfinder images on a device: |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095720.85359687147033224729819811715957:50001231000000:2800:A0EDB2524D7B7AF0BD86822093D7195C67707B1F84D0ECADD63A69A0344C978E.jpg) |

#### Meeting

#### Adaptive Layout for the Meeting Interface

|  |
| --- |
| The meeting interface adapts its layout according to the projected image and participants based on the screen width of the device. ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095720.52320225268823644506590570621371:50001231000000:2800:850F71BFE6BC34C8469EA0E531D386DE1872B62969B5B723FB759946A6740C06.png) |
|  |

The following are examples of adaptive layout based on the proportion of the projected content on devices with the same size:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095721.66836284726098719043750027701871:50001231000000:2800:3287A553EF410DC31F48EEDF5A7242278090D8781BEDD42E4277B6C31316F8B2.png)

#### Adaptation to the Semi-Folded State in Meeting Scenarios

The following shows the meeting scenario design tailored to the semi-folded state of foldables.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095721.30051829452083763430613103265388:50001231000000:2800:8626DE93CD44118FD43B3D449432F0B5C422777C28ED408829864D9F93C39E41.png)

#### Image Layout of Social Feeds

The image-text structure for social feed applications is similar to that of news applications, which generally puts the text above images.

#### Single Image/Video

In single-image scenarios, the image is left-aligned with the text, and the text-above-image layout is used.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095721.23066065502882753487447583164542:50001231000000:2800:3A71F29D812591F2CA59B0CA3CD19015963A3E757F89A40F5CFF562297754542.png)

#### Extended Layout of Multiple Images/Videos

If there are more than three images, you can use the extended layout to allow users to swipe horizontally to view more images.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095722.45613210954859560205675087925857:50001231000000:2800:ADD211ED9A9DD3BB3351C512C385701A1FEA3A4BEF7B52FA321C8770B21BE9E9.png)

#### Multi-image Aggregation Grid Layout

When multiple images are aggregated for display in the grid layout, the total height of the aggregated images on a wide-screen device must not exceed 80% of the screen height. Ideally, the height should be around 55% of the screen height to maintain a visually appealing and balanced layout.

When multiple images are aggregated, you can leave some blank areas on wide-screen devices or reduce or eliminate these blank areas through adaptive cropping of the images.

Paradigm 1 for images displayed in a 6-box grid:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095722.59811028347929607967713183322489:50001231000000:2800:D784A4C84DE16E4F60842931A4975A2499ECA46C5C03D96951135EB7D6C8FB51.png)

Paradigm 2 for images displayed in a 6-box grid:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095723.77918866959579052607812392656093:50001231000000:2800:B46A26331F1A26DA844AF14AB7ADB49256F20FA12243B7D26A45B884BE79D2F5.png)

When five or seven images are aggregated, some areas in the grid are left blank, as shown in the following figure.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095724.22157645243137711500074567888751:50001231000000:2800:0839380316BE2BAADD617A9C135C6C700D1DCAB433CC5D047BE0571CBF712ECF.png)

#### Magazine-based Adaptive Layout of Multiple Images

You can use the adaptive layout of images and the intelligent cropping capability based on the device width to implement a magazine-based adaptive layout of images.

In this layout, images are preferentially displayed in the same proportion and size. To eliminate blank areas on the interface of wide-screen devices and achieve a high space utilization rate, some images can be zoomed in or adaptively cropped as required.

Note that the total height of the images cannot exceed 80% of the screen height. Ideally, the height should be around 55% of the screen height to maintain a visually appealing and balanced layout.

The following are examples of the magazine-based adaptive layout of three images:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095724.78804408222118138455081047457688:50001231000000:2800:27A4E612386C31569789E80DE57608A30C96DF0DBC8F3398996BC5B516A5B6FC.png)

The following are examples of the magazine-based adaptive layout of four images:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095725.55864588644792583644349275825834:50001231000000:2800:8EA5B6F45408BE8F15CF3ED6DC95FFF7BD19CB56CF8C94ADD9DE704F792C25FF.png)

The following are examples of the magazine-based adaptive layout of five images:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095725.49834901115617953335279729236300:50001231000000:2800:44CCF484E05A6AEACD84FE83E27315728AC5CA136BFD71EA255CDF228D6D39C4.png)

The following are examples of the magazine-based adaptive layout of six images:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095726.11145839166034765507385035349540:50001231000000:2800:7E1F6248C47F1CB12491A3F1399B5248696407EDA0A5A83F8754E5578A6AE483.png)

The following are examples of the magazine-based adaptive layout of seven images:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095727.18040423529803840331713735664764:50001231000000:2800:B19BBA2B19F3577B830C56D1291825DA5E382C2D267380EB95E150B67845D034.png)

#### Card Layout of Social Feeds

#### Home Page of Feed Cards

**Widened single-column cards**

Single-column feed cards on bar phones can be widened to display more auxiliary information on wide-screen devices.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095727.75172574365393077583656598908570:50001231000000:2800:D9B9E053E1F1E0D3FC4BADC81F55794077BF355AA82223EF77D194A83BDAD81D.png)

**Single-column to split-view mode + waterfall layout**

The top follow list and feed cards on bar phones can be displayed in the split-view mode using the orientation layout on wide-screen devices. More columns of feed cards can be displayed on tablets and wider-screen devices, forming a split-view mode + waterfall layout.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095728.99284077591703276598125103441101:50001231000000:2800:37DF90F805EBD4666A1088FEA57E2B0B05079555D5465B83BCB1A3E53C9E3F82.png)

For details about how to develop the column layout, see [Instant Messaging](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/multi-communication-app#section133771713132818).

**Single-column mode to waterfall layout**

Alternatively, you can directly use the waterfall layout for wide-screen devices to display the single-column cards on bar phones. In this way, more columns of content are displayed on a wider screen.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095729.35724459175754300198313366965900:50001231000000:2800:A02B208F5EA691AD62E017AA09DDF861D0F6EB0A31679B52F1A2C4404F05B9F0.png)

For details about how to develop the waterfall component, see [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow).

#### Social Details

On wide-screen devices, you can change the up-down structure to the left-right structure using the orientation layout. For example, on a foldable device or tablet, you can use the orientation layout to implement the experience of commenting while watching.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095729.19535103196869399403734472167840:50001231000000:2800:7752136C80E20AD18415FF5D0890F8FA79D6C2689875244EDE914FE05B2E8853.png)

The following is an example of a layout switch button provided on a foldable device with the screen aspect ratio close to 1:1:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095730.02805773052306741101652741835862:50001231000000:2800:2546ECA44B95D2BB85D060BA25D1D2440E7C32E9555BFBF7636E840513400200.png)

The following is an example of immersive browsing experience with the title bar and toolbar automatically hidden when users swipe up for browsing:

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095730.23952858856924151350191415069585:50001231000000:2800:150522D510F6846EA008C9D1F6F5B24EDF6480DC355707429736477065AC74E4.png)

#### Viewing Image Details

In multi-device scenarios, when tapping an image to view details, users can also comment the image while viewing it by tapping the comment button to display the comments. During commenting while viewing, users can swipe horizontally to switch to the next image.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095730.96977614021606539233376197334153:50001231000000:2800:AD7E1A5C0E56EC1FD3A0B6113B7914D20483241D516EB79743DDF2C48411441A.png)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251104095731.40190149094652526184578390169750:50001231000000:2800:208872CC61D69F1C637113BB926CE9835E477E54885056182EDBCD82DA7181CD.png)
