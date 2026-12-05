---
title: "配置隐私和内容合规"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-celia/cloud-configure-privacy-and-content-compliance-0000002775709847
fileName: cloud-configure-privacy-and-content-compliance-0000002775709847
lang: cn
section: "开发与测试 > 小艺开放平台 > 小艺开放平台 > 云A2A模式Agent"
updated: "2026-11-02 09:08:35"
---
# 配置隐私和内容合规

Agent发布上架时，您需要提供隐私政策，以便用户了解Agent的数据收集和使用情况；支持选择自定义隐私政策，或者使用平台隐私声明托管服务生成的隐私协议。

如果您已有描述隐私政策和用户隐私权利的隐私网址：在Agent【配置】-【隐私协议服务】页面，隐私声明处选择“自定义隐私政策”，在隐私政策网址中直接填写隐私网址，无需参考本章节进行隐私声明托管。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b8/v3/S2O0BJeJR62-8LfP5ik_1w/zh-cn_image_0000002751442236.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=BCD1A041D12D6778C878EC64CA5659B9965879F56BB270CA047812C890C03AFC)

通过平台提供的隐私声明托管服务基于标准化模板生成自己的隐私协议。

- 请如实填写，当用户个人信息处理或敏感权限调用等场景发生变动时，请及时更新隐私声明。如实际情况与本声明中内容不符，您将承担由此产生的法律责任及风险。
- 每个Agent可配置多个隐私协议，但上架时仅能关联1个隐私协议。

**步骤一：新建隐私协议**

可以通过【配置】-【隐私协议服务】页面，在隐私声明处选择“隐私托管”，点击【协议服务】，跳转到Agent配置-隐私协议服务页面，点击【新建协议】创建。

也可以直接通过Agent【配置】-【隐私协议服务】页面，点击【新建协议】创建。

点击新建协议后，在弹出窗口中填写“协议名称”，点击“创建”后，开始编辑隐私协议。

**步骤二：编辑隐私协议**

完整协议包含多块内容，您需要逐个配置完成，在配置过程中，您可以随时点击右上方的“保存”按钮保存已填写内容。

**导语部分**

导语内容模板比较固定，提供如下信息：

Agent介绍：简单介绍Agent提供的功能。

重要提示或版本变更说明：描述协议相对上个版本的变更点或重要提示点。

**“我们如何收集和使用您的个人信息”部分**

“我们提供下列服务时会处理必要的个人信息”：提供服务时会处理的个人信息项说明，默认收集用户对话信息；若涉及其他数据项，可通过“新增数据信息”添加，添加后填写“个人信息采集用途”、“前提条件”以及补充说明（补充说明可选）。

“个性化推荐说明”（可选）：仅当向用户推送个性化推荐内容时，需要声明；可通过“新增数据信息”添加。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/dnLAmU--STi7hZcNSkjKFw/zh-cn_image_0000002751282366.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=FCFE6823154ABC37550D961BCDF345AE2D33D44DA8813ACD46CA5DDCF1C764C3)

**“对未成年人的保护”部分（可选）**

声明对未成年人的保护政策；点击“增加对儿童保护声明”，生成对应声明模板，在模板中填写儿童隐私保护声明链接，以及补充说明（补充说明可选）。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/8i_vrdLLTtqR3tUYZEdrPw/zh-cn_image_0000002780921395.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=82B0DB2B854F707D4BD215EFD56821386B902178C77B06A8A938062377352F3F)

**“与第三方共享”部分（可选）**

如果涉及将用户个人信息提供给第三方，则需要对三方共享信息进行声明。点击“增加三方共享信息声明”，生成对应声明模板，填写共享数据的第三方公司的信息；如果将数据共享给多个第三方，点击“增加三方共享信息声明”，继续增加其他第三方共享信息说明。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2f/v3/5AusaTvAQkOQY11CkIpiMw/zh-cn_image_0000002781001241.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=6E544393D83B1A80347F8F0BB4593CC99AF9FAC86B703AF46470F24C7A617EE2)

**“第三方MCP Server”部分（可选）**

如果涉及将用户个人信息提供给第三方MCP Server，则需要对三方MCP Server共享信息进行声明。点击“新增MCP Server信息”，生成对应声明模板，填写共享数据的第三方MCP Server的信息；如果将数据共享给多个第三方，点击“新增MCP Server信息”，继续增加其他第三方MCP Server共享信息说明。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4a/v3/DxHfK8TiTHmYN4yarv6K2A/zh-cn_image_0000002751442250.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=B249637D37EA9FA640E92EDC4B265955C8E23089BA8DA1868D63B912FA4B5668)

**“管理您的个人信息”部分**

固定内容，不可修改

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/Oa2Zuzt2Qtyht5s8soaIjw/zh-cn_image_0000002751282378.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=F57E241FE8B09360559E121E75417AD67304DAF88F2CA6D738AD1D14A2C60252)

**“信息存储地点及期限”部分**

说明对用户信息的存储期限、存储位置。

设置个人数据存储期限：

- 固定存储期限：填写信息会存储的具体时间。
- 非固定存储期限：承诺保存期限为实现处理目的所必要的最短时间。

存储位置：固定为中国境内的服务器。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/h674jtdrS9W8HuMvkOoOdA/zh-cn_image_0000002780921409.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=ABD27AB51D7D0FA28B8D3A73E8D6D332BC8E9EADEAE58C349A0A09238576CC4F)

**“开发者自定义章节”部分（可选）**

如果有其他涉及用户利益、需要提示的事项或者免责说明，在本模块进行说明。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/XA_Uz8OFSfqeNE1DPXpeIw/zh-cn_image_0000002781001251.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=8C3819795114612B5D73A84EA6188DA01BA486AD778DFA53B4A72B1B7E3DF6D6)

**“如何联系我们”部分**

提供用户联系您的方式。点击“增加商业联系方式”添加，可以配置电话、邮箱和公司地址三种联系方式。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/N-KCZjBZTqCupJ7Bwevnnw/zh-cn_image_0000002751442258.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=48E0BE71AB3B124F6090A288F728019CFB4077EB59214E76A99B02BE5884ADBD)

**“隐私政策生效日期”部分**

设置当前隐私政策的生效日期。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/wpeOEV6XS-KCu2datL5Qsg/zh-cn_image_0000002751282384.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=5FB4FDA51BB3D1DCAA7BEC31BC25E1A41C7F1B0EE7C09741A950589A65773D5F)

**步骤三：预览隐私协议**

所有内容编辑完成，可以点击右上角“预览”查看协议生成效果。

**步骤四：生成隐私协议**

隐私协议配置完成后，点击【生成协议】，生成后的隐私协议状态为“完成”，完成状态的协议可供Agent上架时关联。

保存后的隐私协议可通过“编辑”修改协议内容，编辑后需再次点击【生成协议】完成协议更新。

#### 常见问题

**Agent选择隐私托管的隐私协议后，有错误提示？**

Agent关联托管的隐私协议后，平台会自动检测Agent编排涉及隐私相关项与选择的隐私协议中隐私相关项是否一致，若不一致会提示开发者补充，可通过点击“查看更新后的隐私协议”查看具体问题项。

点击“查看更新后的隐私协议”后，可以通过“编辑原文”在原协议中补充，也可以点击“继续使用”新建一个“修改后（自动生成）”的协议，然后点击“生成协议”更新或生成新协议供Agent上架时关联。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/y6TqVCjoSA6lbF_YbicN8Q/zh-cn_image_0000002746110930.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4846F8971A7FF92DF054180D6F075FA8AA9B918BA87820CA9174EF0F98F535A)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/SSuPbWUdQz2Ow0cqj-n9pA/zh-cn_image_0000002775790081.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B8E0D8BD1159F5697A931FC5AE21AE459E28D98505BD9B3EDFA966F6D10DFC5)

**平台创建的隐私协议已修改并保存，上架后选择的仍是旧版隐私协议？**

协议生成后，若发生编辑，需再次点击“生成协议”完成协议更新。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/UFSMdRhRSUaTJS77xM66vw/zh-cn_image_0000002775709957.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=354640A3EFA837CA7A6B77498F8C60DB0C14A8D153B8C8657047E6F5CE50FFCD)

#### 内容合规

应国家法律规定和网信办合规要求：[《生成式人工智能服务管理暂行办法》](https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm)、[《互联网信息服务深度合成管理规定》](https://www.cac.gov.cn/2022-12/11/c_1672221949354811.htm)、[《人工智能生成合成内容标识办法》](https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm)、[《国家互联网信息办公室关于发布生成式人工智能服务已备案信息的公告》](https://www.cac.gov.cn/2024-04/02/c_1713729983803145.htm)，Agent上架前，需完成“人工智能生成合成内容标识”和“大模型备案信息”填写 ，以供平台审核；相关信息可在Agent【配置】-【内容合规】中填写。

**人工智能生成合成内容标识：**“人工智能生成合成内容标识”填写Agent是否涉及人工智能生成的内容，开发者需按照国家法律规定如实在这里填写申报。

| 填写项 | 说明 |
| --- | --- |
| 是否包含人工智能生成合成内容文件 | 结果中是否包含AI生成合成内容，如文本文件、图片、音频、视频、虚拟场景等；若包含选择“是”，否则选择“否”。 |
| AI生成文件 | 涉及AI生成合成内容文件时必填，根据实际勾选对应AI生成文件类型，并填写人工智能生成合成内容标识。 |
| 人工智能生成合成内容标识 | 请仔细阅读相关规定后勾选。 |

“是否包含人工智能生成合成内容文件”选择“是”时需填写人工智能生成合成内容标识。人工智能生成合成内容标识详情可参考[《人工智能生成合成内容标识方法》](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=F32EA2A561F1886CD8D606513512D547)。

| 填写项 | 说明 |
| --- | --- |
| 生成合成标签 (Label) | 存储内容属于、可能、疑似为人工智能生成合成的属性信息：属于人工智能生成合成内容的，值取1；可能为人工智能生成合成内容的，值取2；疑似为人工智能生成合成内容的，值取3。 |
| 生成合成服务提供者 (ContentProducer) | 存储生成合成服务提供者的名称或编码。 |
| 内容制作编号 (ProducerID) | 存储生成合成服务提供者对该内容的唯一编号。 |
| 预留字段1 (ReservedCode1) | 可存储用于生成合成服务提供者自主开展安全防护、保护内容、标识完整性的信息。 |
| 内容传播服务提供者 (ContentPropagator) | 存储内容传播服务提供者的名称或编码。 |
| 内容传播编号 (PropagatorID) | 存储内容传播服务提供者对该内容的唯一编号。 |
| 预留字段2 (ReservedCode2) | 可存储用于内容传播服务提供者自主开展安全防护、保护内容、标识完整性的信息。 |

**大模型备案信息：**开发者如果在Agent中接入了非小艺开放平台提供的三方大模型，需在此处申报备案，多个备案号使用英文逗号分隔。生成式人工智能服务上线备案号查询：登录[《国家互联网信息办公室关于发布生成式人工智能服务已备案信息的公告》](https://www.cac.gov.cn/2024-04/02/c_1713729983803145.htm)查询、算法备案号查询：登录[《互联网信息服务算法备案系统》](https://beian.cac.gov.cn/#/index)查询。

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0e/v3/J5TGrv4bSaea1dMrUCua_A/zh-cn_image_0000002746270812.png?HW-CC-KV=V1&HW-CC-Date=20261205T121325Z&HW-CC-Expire=31536000000&HW-CC-Sign=9353F5524FADFABCC8AB41164711F826FB582FD815A19D0827FE497BB9C6EFD5)
