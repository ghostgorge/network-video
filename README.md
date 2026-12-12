# 网络从入门到精通

一套 44 集的计算机网络动画教学视频，覆盖 HCIA → HCIE / CCNA → CCIE 的核心知识：从 VLAN、生成树、OSPF、BGP，到 MPLS VPN、SRv6、SD-WAN，再到 eNSP 实验、故障排查、认证备考和方案对比。

- 中文旁白（ElevenLabs `eleven_v4`），字幕烧录在画面中，另附 SRT
- 动画由 [Manim](https://www.manim.community/) 生成，1080p / 30fps
- 正片 44 集，另有系列预告片、221 条 9:16 竖屏切片、44 张封面

## 目录结构

| 目录 | 内容 |
|---|---|
| `episodes/` | 44 集正片（MP4） |
| `trailer/` | 系列预告片 |
| `shorts/` | 竖屏 9:16 切片，每集按节拆分 |
| `covers/` | 每集封面（1920×1080 PNG） |
| `subtitles/` | 每集 SRT 字幕 |
| `chapters/` | 每集章节时间点（可直接用于 B 站 / YouTube 章节） |
| `scripts/` | 各篇章文案全稿 |
| `source/` | 全部生成代码、配音音频与时长表，可重新渲染 |
| `extras/` | 单集科普《计算机网络入门》及其文案 |

## 剧集列表

### 基础篇（第 1–12 集）

| 集 | 标题 | 时长 |
|---|---|---|
| 01 | [VLAN](episodes/%E7%AC%AC01%E9%9B%86_VLAN.mp4) | 3:46 |
| 02 | [广播风暴与生成树](episodes/%E7%AC%AC02%E9%9B%86_%E5%B9%BF%E6%92%AD%E9%A3%8E%E6%9A%B4%E4%B8%8E%E7%94%9F%E6%88%90%E6%A0%91.mp4) | 4:09 |
| 03 | [IP编址与IPv6](episodes/%E7%AC%AC03%E9%9B%86_IP%E7%BC%96%E5%9D%80%E4%B8%8EIPv6.mp4) | 4:40 |
| 04 | [静态路由动态路由与RIP](episodes/%E7%AC%AC04%E9%9B%86_%E9%9D%99%E6%80%81%E8%B7%AF%E7%94%B1%E5%8A%A8%E6%80%81%E8%B7%AF%E7%94%B1%E4%B8%8ERIP.mp4) | 4:22 |
| 05 | [OSPF](episodes/%E7%AC%AC05%E9%9B%86_OSPF.mp4) | 5:05 |
| 06 | [IS-IS](episodes/%E7%AC%AC06%E9%9B%86_IS-IS.mp4) | 5:01 |
| 07 | [BGP](episodes/%E7%AC%AC07%E9%9B%86_BGP.mp4) | 5:19 |
| 08 | [路由策略与策略路由](episodes/%E7%AC%AC08%E9%9B%86_%E8%B7%AF%E7%94%B1%E7%AD%96%E7%95%A5%E4%B8%8E%E7%AD%96%E7%95%A5%E8%B7%AF%E7%94%B1.mp4) | 4:13 |
| 09 | [VRRP与负载均衡](episodes/%E7%AC%AC09%E9%9B%86_VRRP%E4%B8%8E%E8%B4%9F%E8%BD%BD%E5%9D%87%E8%A1%A1.mp4) | 4:28 |
| 10 | [NAT与ISP出口](episodes/%E7%AC%AC10%E9%9B%86_NAT%E4%B8%8EISP%E5%87%BA%E5%8F%A3.mp4) | 4:16 |
| 11 | [ACL防火墙与地址绑定](episodes/%E7%AC%AC11%E9%9B%86_ACL%E9%98%B2%E7%81%AB%E5%A2%99%E4%B8%8E%E5%9C%B0%E5%9D%80%E7%BB%91%E5%AE%9A.mp4) | 5:08 |
| 12 | [综合实战](episodes/%E7%AC%AC12%E9%9B%86_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98.mp4) | 5:13 |

### 进阶篇（第 13–18 集）

| 集 | 标题 | 时长 |
|---|---|---|
| 13 | [MPLS与MPLS VPN](episodes/%E7%AC%AC13%E9%9B%86_MPLS%E4%B8%8EMPLS_VPN.mp4) | 4:52 |
| 14 | [QoS服务质量](episodes/%E7%AC%AC14%E9%9B%86_QoS%E6%9C%8D%E5%8A%A1%E8%B4%A8%E9%87%8F.mp4) | 4:47 |
| 15 | [组播](episodes/%E7%AC%AC15%E9%9B%86_%E7%BB%84%E6%92%AD.mp4) | 4:46 |
| 16 | [GRE与IPsec VPN](episodes/%E7%AC%AC16%E9%9B%86_GRE%E4%B8%8EIPsec_VPN.mp4) | 4:48 |
| 17 | [数据中心网络](episodes/%E7%AC%AC17%E9%9B%86_%E6%95%B0%E6%8D%AE%E4%B8%AD%E5%BF%83%E7%BD%91%E7%BB%9C.mp4) | 4:52 |
| 18 | [运维与自动化](episodes/%E7%AC%AC18%E9%9B%86_%E8%BF%90%E7%BB%B4%E4%B8%8E%E8%87%AA%E5%8A%A8%E5%8C%96.mp4) | 4:24 |

### 知识补全篇（第 19–24 集）

| 集 | 标题 | 时长 |
|---|---|---|
| 19 | [WLAN无线局域网](episodes/%E7%AC%AC19%E9%9B%86_WLAN%E6%97%A0%E7%BA%BF%E5%B1%80%E5%9F%9F%E7%BD%91.mp4) | 5:10 |
| 20 | [802.1X与AAA](episodes/%E7%AC%AC20%E9%9B%86_802.1X%E4%B8%8EAAA.mp4) | 4:54 |
| 21 | [DHCP DNS与HTTPS](episodes/%E7%AC%AC21%E9%9B%86_DHCP_DNS%E4%B8%8EHTTPS.mp4) | 4:46 |
| 22 | [TCP深入](episodes/%E7%AC%AC22%E9%9B%86_TCP%E6%B7%B1%E5%85%A5.mp4) | 4:24 |
| 23 | [IPv6路由与过渡](episodes/%E7%AC%AC23%E9%9B%86_IPv6%E8%B7%AF%E7%94%B1%E4%B8%8E%E8%BF%87%E6%B8%A1.mp4) | 4:48 |
| 24 | [SR SRv6与SD-WAN](episodes/%E7%AC%AC24%E9%9B%86_SR_SRv6%E4%B8%8ESD-WAN.mp4) | 4:46 |

### 实验篇（第 25–30 集）

| 集 | 标题 | 时长 |
|---|---|---|
| 25 | [实验 环境搭建与基础配置](episodes/%E7%AC%AC25%E9%9B%86_%E5%AE%9E%E9%AA%8C_%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA%E4%B8%8E%E5%9F%BA%E7%A1%80%E9%85%8D%E7%BD%AE.mp4) | 4:01 |
| 26 | [实验 VLAN Trunk与VLAN间路由](episodes/%E7%AC%AC26%E9%9B%86_%E5%AE%9E%E9%AA%8C_VLAN_Trunk%E4%B8%8EVLAN%E9%97%B4%E8%B7%AF%E7%94%B1.mp4) | 4:13 |
| 27 | [实验 OSPF多区域](episodes/%E7%AC%AC27%E9%9B%86_%E5%AE%9E%E9%AA%8C_OSPF%E5%A4%9A%E5%8C%BA%E5%9F%9F.mp4) | 4:16 |
| 28 | [实验 NAT与ACL出口](episodes/%E7%AC%AC28%E9%9B%86_%E5%AE%9E%E9%AA%8C_NAT%E4%B8%8EACL%E5%87%BA%E5%8F%A3.mp4) | 4:14 |
| 29 | [实验 MSTP与VRRP高可用](episodes/%E7%AC%AC29%E9%9B%86_%E5%AE%9E%E9%AA%8C_MSTP%E4%B8%8EVRRP%E9%AB%98%E5%8F%AF%E7%94%A8.mp4) | 4:09 |
| 30 | [实验 BGP](episodes/%E7%AC%AC30%E9%9B%86_%E5%AE%9E%E9%AA%8C_BGP.mp4) | 4:08 |

### 排错篇（第 31–35 集）

| 集 | 标题 | 时长 |
|---|---|---|
| 31 | [排错 排错方法论](episodes/%E7%AC%AC31%E9%9B%86_%E6%8E%92%E9%94%99_%E6%8E%92%E9%94%99%E6%96%B9%E6%B3%95%E8%AE%BA.mp4) | 4:07 |
| 32 | [排错 二层故障](episodes/%E7%AC%AC32%E9%9B%86_%E6%8E%92%E9%94%99_%E4%BA%8C%E5%B1%82%E6%95%85%E9%9A%9C.mp4) | 3:47 |
| 33 | [排错 三层故障](episodes/%E7%AC%AC33%E9%9B%86_%E6%8E%92%E9%94%99_%E4%B8%89%E5%B1%82%E6%95%85%E9%9A%9C.mp4) | 4:26 |
| 34 | [排错 出口与安全故障](episodes/%E7%AC%AC34%E9%9B%86_%E6%8E%92%E9%94%99_%E5%87%BA%E5%8F%A3%E4%B8%8E%E5%AE%89%E5%85%A8%E6%95%85%E9%9A%9C.mp4) | 4:29 |
| 35 | [排错 案例复盘一次全网中断](episodes/%E7%AC%AC35%E9%9B%86_%E6%8E%92%E9%94%99_%E6%A1%88%E4%BE%8B%E5%A4%8D%E7%9B%98%E4%B8%80%E6%AC%A1%E5%85%A8%E7%BD%91%E4%B8%AD%E6%96%AD.mp4) | 3:46 |

### 备考篇（第 36–39 集）

| 集 | 标题 | 时长 |
|---|---|---|
| 36 | [备考 认证体系与学习路线](episodes/%E7%AC%AC36%E9%9B%86_%E5%A4%87%E8%80%83_%E8%AE%A4%E8%AF%81%E4%BD%93%E7%B3%BB%E4%B8%8E%E5%AD%A6%E4%B9%A0%E8%B7%AF%E7%BA%BF.mp4) | 4:26 |
| 37 | [备考 高频考点交换与路由](episodes/%E7%AC%AC37%E9%9B%86_%E5%A4%87%E8%80%83_%E9%AB%98%E9%A2%91%E8%80%83%E7%82%B9%E4%BA%A4%E6%8D%A2%E4%B8%8E%E8%B7%AF%E7%94%B1.mp4) | 6:08 |
| 38 | [备考 高频考点安全VPN QoS与IPv6](episodes/%E7%AC%AC38%E9%9B%86_%E5%A4%87%E8%80%83_%E9%AB%98%E9%A2%91%E8%80%83%E7%82%B9%E5%AE%89%E5%85%A8VPN_QoS%E4%B8%8EIPv6.mp4) | 5:53 |
| 39 | [备考 实验考试与面试 系列终章](episodes/%E7%AC%AC39%E9%9B%86_%E5%A4%87%E8%80%83_%E5%AE%9E%E9%AA%8C%E8%80%83%E8%AF%95%E4%B8%8E%E9%9D%A2%E8%AF%95_%E7%B3%BB%E5%88%97%E7%BB%88%E7%AB%A0.mp4) | 4:27 |

### 对比篇（第 40–44 集）

| 集 | 标题 | 时长 |
|---|---|---|
| 40 | [对比 华为与思科命令对照](episodes/%E7%AC%AC40%E9%9B%86_%E5%AF%B9%E6%AF%94_%E5%8D%8E%E4%B8%BA%E4%B8%8E%E6%80%9D%E7%A7%91%E5%91%BD%E4%BB%A4%E5%AF%B9%E7%85%A7.mp4) | 4:36 |
| 41 | [对比 OSPF与IS-IS](episodes/%E7%AC%AC41%E9%9B%86_%E5%AF%B9%E6%AF%94_OSPF%E4%B8%8EIS-IS.mp4) | 5:07 |
| 42 | [对比 VRRP 堆叠与M-LAG](episodes/%E7%AC%AC42%E9%9B%86_%E5%AF%B9%E6%AF%94_VRRP_%E5%A0%86%E5%8F%A0%E4%B8%8EM-LAG.mp4) | 3:47 |
| 43 | [对比 路由协议怎么选](episodes/%E7%AC%AC43%E9%9B%86_%E5%AF%B9%E6%AF%94_%E8%B7%AF%E7%94%B1%E5%8D%8F%E8%AE%AE%E6%80%8E%E4%B9%88%E9%80%89.mp4) | 4:25 |
| 44 | [对比 VPN方案GRE IPsec MPLS与SD-WAN](episodes/%E7%AC%AC44%E9%9B%86_%E5%AF%B9%E6%AF%94_VPN%E6%96%B9%E6%A1%88GRE_IPsec_MPLS%E4%B8%8ESD-WAN.mp4) | 3:44 |

## 重新渲染

依赖：Python 3、Manim CE 0.18+、ffmpeg、Noto Sans CJK 字体（Linux 需 `libpango1.0-dev`）。

```bash
cd source
# 1. 生成配音（已附 audio/，无需改文案时可跳过）
XI_KEY=<你的 ElevenLabs Key> python3 tts_series.py e05
# 2. 渲染：l = 预览，h = 1080p
./render.sh e05 h
# 3. 合成（3D 转场 + 混音 + 响度归一）
python3 assemble_series.py e05 "第05集_OSPF"
# 4. 发布素材：字幕 / 封面 / 竖屏切片
python3 publish.py srt 5 && python3 publish.py covers 5 && python3 publish.py shorts 5
```

每集是一个 `eNN.py`，每节是一个场景类，`BEATS` 为逐句旁白，`b0()…bn()` 为对应动画；`kit.py` 是公共组件库（设备图标、拓扑、报文动画、命令行面板、对比卡片等）。

> API Key 通过环境变量 `XI_KEY` 传入，仓库中不包含任何密钥。
