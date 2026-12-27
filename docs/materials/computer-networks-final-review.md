---
pageClass: material-page
title: "计算机网络期末复习"
---

# 计算机网络期末复习

<div class="exam-links">

[全部资料](/materials/) · [计算机网络](/cs/computer-networks/) · [下载 PDF（145 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/cs-review/pdf/computer-networks-final-review.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/cs-review/computer-networks-final-review.tex)

</div>

> **复习提纲**　从分组转发、地址划分与选路，串联链路访问、以太网、无线与移动网络和通信安全。 综合计算机网络期末复习简稿与详稿改写，校正数据平面和控制平面的分工，另配例题。未见个人署名。

<div class="exam-body" v-pre>
<p>综合期末复习简稿与详稿，按分组经过的设备和协议分层重写。两份提纲对平面分工的表述有出入，这里统一采用数据平面执行转发、控制平面决定路径的定义。</p>
</div>

## 一、一个数据报如何走出子网

<div class="exam-body" v-pre>
<p><strong>先看下一跳。</strong> 主机查本机转发表，选择与目的 IP 匹配的最长前缀。若目的地就在直连子网，下一跳是目的主机。若目的地在远端，下一跳通常是某台路由器。IPv4 以太网主机用 ARP 查询下一跳的 MAC 地址，构造本跳链路帧。</p>
<p><strong>例。</strong> 主机地址为 <span class="tex-math">192.0.2.70/26</span>，子网掩码为 <span class="tex-math">255.255.255.192</span>。最后一个字节以 <span class="tex-math">64</span> 为块长，本子网从 <span class="tex-math">64</span> 到 <span class="tex-math">127</span>，网络地址为 <span class="tex-math">192.0.2.64</span>，广播地址为 <span class="tex-math">192.0.2.127</span>。若网关为 <span class="tex-math">192.0.2.65</span>，且无其他路由，访问 <span class="tex-math">192.0.2.95</span> 时查对方 MAC，访问 <span class="tex-math">192.0.2.130</span> 时查网关 MAC。后一帧携带的 IP 数据报目的地址仍为 <span class="tex-math">192.0.2.130</span>。</p>
<p><strong>再看转发表。</strong> 假定三条表项 <span class="tex-math">192.0.2.0/24</span>、<span class="tex-math">192.0.2.128/25</span> 与 <span class="tex-math">0.0.0.0/0</span> 分别指向出口 <span class="tex-math">A,B,C</span>。地址 <span class="tex-math">192.0.2.130</span> 命中三项，比较前缀长度后选择 <span class="tex-math">B</span>。聚合路由允许用短前缀覆盖连续地址块，更具体的前缀可保留例外路径。</p>
</div>

### 路由器内部与控制平面

<div class="exam-body" v-pre>
<p>输入端口去除入站链路帧外壳并查表。交换结构把分组送到输出端口，后者负责排队、调度和发送。多路流量争用同一输出链路会导致输出排队。采用单个先进先出输入队列时，即使后方分组所需出口空闲，也可能被队首分组挡住，这称为队首阻塞。</p>
<p>数据平面依据本地表项对单个分组执行操作。控制平面根据拓扑与策略决定路径并维护这些表项。传统路由器可分布式交换路由信息，软件定义网络也可由逻辑集中的控制器计算并下发流表。虚电路网络在传输前建立沿路状态，转发表可用入接口和虚电路号索引。IP 数据报独立转发，基础服务为尽力交付。</p>
</div>

### IPv4 分片的单位检查

<div class="exam-body" v-pre>
<p>设 IPv4 数据报总长 <span class="tex-math">4000</span> 字节，首部 <span class="tex-math">20</span> 字节且无选项。下一跳 MTU 为 <span class="tex-math">1500</span> 字节，允许分片。片偏移以八字节为单位，除最后一片外，每片数据长度须是八的倍数。每个满片可承载 <span class="tex-math tex-display">8\left\lfloor\frac{1500-20}{8}\right\rfloor=1480</span> 字节。总数据长 <span class="tex-math">3980</span> 字节，分为 <span class="tex-math">1480,1480,1020</span> 字节。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>三片总长度分别为 <span class="tex-math">1500,1500,1040</span>，因为每片各有首部。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>偏移为 <span class="tex-math">0,185,370</span>，根据此前数据字节数计算，不能把分片首部算进去。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>三片标识相同，更多分片标志 MF 为 <span class="tex-math">1,1,0</span>。目的主机负责重组。</p>
</dd>
</dl>
<p>IPv4 路由器逐跳递减 TTL 并更新首部校验和。TTL 耗尽时丢弃数据报，通常通过 ICMP 报告超时。IPv6 基本首部长 <span class="tex-math">40</span> 字节，不含首部校验和，路径中的路由器不分片，必要时由源端处理分片。</p>
</div>

### 主机怎样取得配置

<div class="exam-body" v-pre>
<p>DHCP 的典型初次租约过程为发现、提供、请求、确认。主机可获得地址、子网掩码、默认网关和 DNS 服务器等信息。跨网段时可用中继转交请求。端口地址转换会在出口维护内外地址与端口映射，回包据表还原内部目的端点。它和普通逐跳更换 MAC 地址是两个不同操作。</p>
</div>

## 二、路径信息从哪里来

<div class="exam-body" v-pre>
<p><strong>链路状态。</strong> 路由器测量邻接代价并在相应范围内洪泛链路状态，获得拓扑后独立运行 Dijkstra。OSPF 按区域组织信息，区域边界路由器连接区域与主干。边权变化会触发通告和路径重算。</p>
<p><strong>距离矢量。</strong> 记结点 <span class="tex-math">x</span> 的邻居集合为 <span class="tex-math">N(x)</span>。它只从邻居 <span class="tex-math">v</span> 获取距离估计。直连代价为 <span class="tex-math">c(x,v)</span>，则到目的地 <span class="tex-math">y</span> 的更新为 <span class="tex-math tex-display">D_x(y)=\min_{v\in N(x)}\{c(x,v)+D_v(y)\}.</span> 例如到邻居 <span class="tex-math">a,b</span> 分别花 <span class="tex-math">2,5</span>，它们报告到 <span class="tex-math">y</span> 的距离为 <span class="tex-math">6,1</span>，则应经 <span class="tex-math">b</span>，总代价 <span class="tex-math">6</span>。若 <span class="tex-math">b</span> 报告该路不可达，改经 <span class="tex-math">a</span>，代价 <span class="tex-math">8</span>。失效信息传播慢时可能产生计数到无穷问题。毒性逆转有助于处理两点互指，不能消除全部多点环路。RIP 以跳数计，<span class="tex-math">16</span> 表示不可达。</p>
<p><strong>自治系统之间。</strong> BGP 通告可达前缀和路径属性。eBGP 负责跨自治系统交换，iBGP 在系统内部传播信息。路径选择须考虑本地策略，不能仅比较地理距离。若其他优先条件相同，尽早交给邻网的策略会选内部代价较小的出口。</p>
<p><strong>从单播到广播和多播。</strong> 在生成树上广播可以避免沿环重复发送。反向路径转发依据分组是否来自通往源的预期接口决定是否继续转发。多播还需知道哪里有接收者。主机通过 IGMP 报告 IPv4 组成员关系，路由器可按源建树，也可为一组发送者维护共享树。</p>
</div>

## 三、链路检错、接入和交换

### 从一个 CRC 例子看冗余位

<div class="exam-body" v-pre>
<p>循环冗余校验把比特串视为二元多项式。选次数为 <span class="tex-math">r</span> 的生成多项式 <span class="tex-math">G</span>，将数据 <span class="tex-math">D</span> 左移 <span class="tex-math">r</span> 位后除以 <span class="tex-math">G</span>。每次减法按位异或，余数 <span class="tex-math">R</span> 附在数据后。完整码字 <span class="tex-math">Dx^r+R</span> 能被 <span class="tex-math">G</span> 整除。 例如数据为 <span class="tex-math">1101</span>，生成串为 <span class="tex-math">1011</span>，将 <span class="tex-math">1101000</span> 依次与对齐的 <span class="tex-math">1011000,0101100,0010110,0001011</span> 异或，得三位余数 <span class="tex-math">001</span>。发送串为 <span class="tex-math">1101001</span>。接收余数非零可知有错，余数为零仍可能有漏检。</p>
</div>

### 竞争式接入的效率

<div class="exam-body" v-pre>
<p>时分、频分给各站划定资源，轮询和令牌让站点轮流发送。随机接入允许站点在有数据时竞争。若 <span class="tex-math">N</span> 个站点在一个时隙内各自独立地以概率 <span class="tex-math">p</span> 发送，时隙 ALOHA 恰有一个成功发送的概率为 <span class="tex-math tex-display">S=Np(1-p)^{N-1}.</span> 取 <span class="tex-math">p=1/N</span> 时达到最大值，<span class="tex-math">N</span> 增大时趋于 <span class="tex-math">1/e</span>。纯 ALOHA 没有时隙边界，在泊松尝试模型下，长度为一帧时间的发送要避开前后各一帧时间的重叠，吞吐率为 <span class="tex-math">Ge^{-2G}</span>，最大值为 <span class="tex-math">1/(2e)</span>，其中 <span class="tex-math">G</span> 是每帧时间内的平均尝试次数。</p>
<p>共享式半双工以太网使用载波侦听和碰撞检测。最远站点之间单向传播时延若为 <span class="tex-math">\tau</span>，为使发送方在发完整帧前仍能发现最迟返回的碰撞，简化模型要求 <span class="tex-math">L_{\min}/R\ge2\tau</span>。碰撞后按二进制指数退避随机等待。交换式全双工点到点链路没有这种共享冲突。</p>
</div>

### 交换机如何学习

<div class="exam-body" v-pre>
<p>学习交换机收到一帧，先记录源 MAC 与入端口。目的地址表项存在时，仅在目标端口不同于入端口时转发。未知单播一般在同一广播域内向其余端口泛洪。表项会老化。</p>
<p><strong>例。</strong> 空表交换机的 <span class="tex-math">1,2,3</span> 号端口分别接 <span class="tex-math">A,B,C</span>。<span class="tex-math">A</span> 首次给 <span class="tex-math">B</span> 发帧，交换机学到 <span class="tex-math">A</span> 在 <span class="tex-math">1</span> 口，向 <span class="tex-math">2,3</span> 口发出。<span class="tex-math">B</span> 回帧后，交换机学到 <span class="tex-math">B</span> 在 <span class="tex-math">2</span> 口，且只向 <span class="tex-math">1</span> 口发出。此后 <span class="tex-math">A</span> 再给 <span class="tex-math">B</span> 发帧便可只选 <span class="tex-math">2</span> 口。</p>
</div>

## 四、无线链路和移动性

<div class="exam-body" v-pre>
<p>无线链路有路径损耗、干扰和多径传播。两台主机若都能联系接入点却互相听不到，会同时判定信道空闲，在接入点发生碰撞，这就是隐藏终端问题。802.11 采用碰撞避免。站点侦听信道，在退避阶段只有空闲时隙才减少计数，接收方对成功收到的单播数据帧作链路确认。可选的 RTS/CTS 交换能让听到 CTS 的邻站推迟发送，但控制帧本身也占用时间。</p>
<p>无线描述接入介质，移动性涉及主机改变接入位置后如何保持可达。经典移动 IP 中，固定归属地址标识移动结点，转交地址反映当前位置。间接选路时，归属代理把发往归属地址的数据报封装后送到转交地址，可能形成三角路径。切换造成的延迟或无线差错也可能引起 TCP 重传，单凭丢包很难判断原因。</p>
</div>

## 五、按保护范围辨认安全机制

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>保密性限制谁能读到内容。报文完整性与来源鉴别则回答内容是否被改动、消息是否来自预期发送者。共享密钥的消息认证码可供持钥双方检查，数字签名可由持有相应可信公钥的验证者核验。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>证书把身份与公钥关联。浏览器建立 TLS 连接时需要核验信任链、有效期和目标名称。经认证的握手建立会话密钥，记录层保护连接内的应用数据。仅有一段可读的证书文本不足以证明对端持有对应私钥。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>无线链路保护覆盖无线这一跳。IPsec 隧道可保护两个网关之间的 IP 通信。应用若还需要从客户端到服务端的端点保护，要检查实际建立安全会话的双方。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>包过滤防火墙依据地址、端口与协议实施访问控制，状态检测还能结合连接状态。入侵检测系统可依据已知特征或异常行为告警。告警需要核实，未出现告警也无法单独证明通信安全。</p>
</dd>
</dl>
</div>
