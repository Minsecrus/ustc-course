---
pageClass: material-page
title: "计算机网络期中复习"
---

# 计算机网络期中复习

<div class="exam-links">

[全部资料](/materials/) · [计算机网络](/cs/computer-networks/) · [下载 PDF（137 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/cs-review/pdf/computer-networks-midterm-review.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/cs-review/computer-networks-midterm-review.tex)

</div>

> **复习提纲**　沿一次网页访问计算时延和吞吐率，复习 HTTP、DNS、可靠传输、TCP 窗口与拥塞控制。 合并计算机网络期中复习提纲与两份详略不同的笔记，按主题改写，另配计算例。未见个人署名。

<div class="exam-body" v-pre>
<p>综合计算机网络前三章的三份课堂复习资料，按一次 Web 访问经过的环节重新组织。计算沿用教材中的简化模型。先确认速率单位和是否已建立连接，再画时间线。</p>
</div>

## 一、分组从主机到路由器

<div class="exam-body" v-pre>
<p>端系统经接入网连接边缘路由器。接入链路可以是双绞线、同轴电缆、光纤或无线信道。互联网服务提供商之间可购买转接服务或通过对等互联交换流量。电路交换为连接预留时隙或频带，空闲时预留资源可能闲置。分组交换让突发流量按需共享链路，多个分组同时争用输出端口时就需要排队。</p>
<p>从发送方向下看，应用报文交给运输层，添加 TCP 或 UDP 首部，再由网络层封装为 IP 数据报，链路层封装为帧，物理层传递比特。每跨一跳可以更换链路层帧。IP 提供主机间的尽力交付，运输层借助端口把数据交给相应进程。</p>
</div>

### 时延、吞吐率与分组流水线

<div class="exam-body" v-pre>
<p>设分组长 <span class="tex-math">L</span> 比特，链路速率 <span class="tex-math">R</span> 比特每秒，链路长 <span class="tex-math">d</span>，传播速度 <span class="tex-math">v</span>。分组最后一位到达下一结点前的时延为 <span class="tex-math tex-display">d_{\mathrm{node}}=d_{\mathrm{proc}}+d_{\mathrm{queue}}+\frac{L}{R}+\frac{d}{v}.</span> <span class="tex-math">L/R</span> 是把全部比特送入链路的时间，<span class="tex-math">d/v</span> 是一个比特通过整条链路的时间。若平均每秒到达 <span class="tex-math">a</span> 个等长分组，流量强度为 <span class="tex-math">\rho=aL/R</span>。当 <span class="tex-math">\rho</span> 接近 <span class="tex-math">1</span> 时，突发到达可能造成长队。仅凭平均强度无法确定每个分组的排队时延。</p>
<p><strong>例。</strong> 在 <span class="tex-math">10\,\mathrm{Mb/s}</span> 链路上发送 <span class="tex-math">1500</span> 字节的分组，传输耗时 <span class="tex-math">1500\times8/10^7=1.2\,\mathrm{ms}</span>。若链路长 <span class="tex-math">1000\,\mathrm{km}</span>，传播速度为 <span class="tex-math">2\times10^8\,\mathrm{m/s}</span>，传播还要 <span class="tex-math">5\,\mathrm{ms}</span>。把速率翻倍只会使前一项减半。</p>
<p>沿 <span class="tex-math">k</span> 条同速、单跳传播时延为 <span class="tex-math">\tau</span> 的链路，连续发送 <span class="tex-math">P</span> 个等长分组。按存储转发且忽略处理、排队时延，首包经过 <span class="tex-math">k</span> 次传输与传播到达，此后每隔 <span class="tex-math">L/R</span> 到达一包，总耗时 <span class="tex-math tex-display">(P+k-1)L/R+k\tau.</span> 若有效载荷为 <span class="tex-math">p</span> 比特、每包首部为 <span class="tex-math">h</span> 比特，代入 <span class="tex-math">L=p+h</span>。减小分组会缩短首包到达时间，也会增加首部开销。各跳速率不同时，长流独占路径的稳态吞吐率受最慢链路限制。</p>
</div>

## 二、从域名到网页

### 解析、连接与缓存

<div class="exam-body" v-pre>
<p><strong>DNS。</strong> 主机通常向本地递归解析器请求最终结果。缓存未命中时，解析器可逐级向根、顶级域和权威服务器作迭代查询。A、AAAA 给出主机对应的 IPv4、IPv6 地址，CNAME 给出规范名，NS 指向权威服务器，MX 指向邮件交换服务器。记录可按 TTL 缓存。经典 DNS 服务使用端口 53，查询可使用 UDP 或 TCP。</p>
<p><strong>HTTP。</strong> 考虑明文 HTTP/1.x、一个服务器、无并行连接。令每次往返耗时为 <span class="tex-math">T</span>，域名解析总耗时为 <span class="tex-math">D</span>。连接尚未建立，忽略对象传输、处理时间，基础页面引用 <span class="tex-math">m</span> 个小对象，且读完基础页面才知道这些对象的地址。</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>串行非持续连接共需 <span class="tex-math">D+2(m+1)T</span>。每个对象各花一轮建立 TCP 连接、一轮请求与响应。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>持续连接且串行请求共需 <span class="tex-math">D+(2+m)T</span>，后续对象复用已有连接。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>若 <span class="tex-math">m&gt;0</span> 且可将后续请求一次流水化发出，理想情况共需 <span class="tex-math">D+3T</span>。</p>
</dd>
</dl>
<p>例如 <span class="tex-math">D=20\,\mathrm{ms}</span>，<span class="tex-math">T=40\,\mathrm{ms}</span>，<span class="tex-math">m=4</span>，三种结果依次为 <span class="tex-math">420,260,140\,\mathrm{ms}</span>。题目若计入握手以外的安全协商、较大的响应体或并行下载，应按时间线重新计算。</p>
<p>Cookie 让服务器把请求与已保存的会话状态关联。代理缓存可就近返回仍新鲜的响应。副本需验证时可发带有 If-Modified-Since 的条件请求，服务器若返回 304，客户复用原有响应体。这仍需一次请求往返。</p>
</div>

### 另外三种应用场景

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>经典 FTP 用一条 TCP 控制连接交换命令，控制端口为 21。传输文件另建数据连接。连续取 <span class="tex-math">m</span> 个文件通常共用一条控制连接并分别建立 <span class="tex-math">m</span> 条数据连接。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>邮件服务器间用 SMTP 转交邮件，MIME 可描述不同类型的内容。用户端可用 POP3 取件、用 IMAP 同步服务器上的文件夹，也可在浏览器中访问邮箱。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>大小为 <span class="tex-math">F</span> 比特的文件要分发给 <span class="tex-math">N</span> 个用户。服务器上传速率为 <span class="tex-math">u_s</span>，用户上传速率为 <span class="tex-math">u_i</span>，最慢下载速率为 <span class="tex-math">d_{\min}</span>。集中分发时服务器需上传 <span class="tex-math">NF</span> 比特，故耗时至少为 <span class="tex-math">\max\{NF/u_s,F/d_{\min}\}</span>。允许对等方转发时，服务器至少上传一份，所有上传者合计至少上传 <span class="tex-math">NF</span> 比特，耗时下界为 <span class="tex-math tex-display">\max\left\{\frac F{u_s},\frac F{d_{\min}},\frac{NF}{u_s+\sum_{i=1}^N u_i}\right\}.</span></p>
</dd>
</dl>
</div>

## 三、可靠传输从哪里来

<div class="exam-body" v-pre>
<p>未连接的 UDP 套接字通常按本地地址和目的端口接收不同来源的数据报。UDP 首部共八字节，含源端口、目的端口、长度、校验和。校验和用于检错，重传与排序须由需要这些服务的上层负责。已建立的 TCP 连接由两端地址和端口组成的四元组区分，同一监听端口可以服务多个客户。</p>
<p>停等协议发送一帧后等待确认。序号用于识别重传的副本，定时器处理数据或确认丢失。设往返传播时间为 <span class="tex-math">T</span>，帧发送时间为 <span class="tex-math">t=L/R</span>，确认帧与处理耗时忽略。在无损信道上，窗口含 <span class="tex-math">W</span> 帧时的理想利用率为 <span class="tex-math tex-display">U=\min\left\{1,\frac{Wt}{T+t}\right\}.</span> 例如卫星链路速率 <span class="tex-math">256\,\mathrm{kb/s}</span>，帧长 <span class="tex-math">512</span> 字节，<span class="tex-math">T=512\,\mathrm{ms}</span>，则 <span class="tex-math">t=16\,\mathrm{ms}</span>，需要 <span class="tex-math">33</span> 帧窗口才能填满链路。窗口为 <span class="tex-math">15</span> 帧时吞吐率为 <span class="tex-math">256\times15/33\approx116.36\,\mathrm{kb/s}</span>。</p>
<p><strong>比较丢失一帧后的行为。</strong> 连续发送编号 <span class="tex-math">0,1,2,3</span> 的四帧，只有 <span class="tex-math">1</span> 丢失。回退 N 步协议（GBN）接收方丢弃失序帧并重复累计确认 <span class="tex-math">0</span>。最早未确认帧超时后，发送方重发 <span class="tex-math">1,2,3</span>。选择重传协议（SR）分别确认并缓存 <span class="tex-math">2,3</span>，只需补发 <span class="tex-math">1</span>，随后即可按序交付。序号用 <span class="tex-math">k</span> 位表示时，经典 GBN 的发送窗口至多为 <span class="tex-math">2^k-1</span>，等宽收发窗口的 SR 至多取 <span class="tex-math">2^{k-1}</span>，以免新旧窗口重叠。</p>
</div>

## 四、读 TCP 报文时按字节编号

<div class="exam-body" v-pre>
<p><strong>连接管理。</strong> 客户以序号 <span class="tex-math">x</span> 发送 SYN，服务器用序号 <span class="tex-math">y</span> 回 SYN 和确认号 <span class="tex-math">x+1</span>，客户再以序号 <span class="tex-math">x+1</span> 确认 <span class="tex-math">y+1</span>。SYN、FIN 各占一个序号，纯 ACK 不占序号。两个方向可分别关闭，主动关闭方在通常流程中等待两倍最长报文段生存时间，以便必要时再次确认对方的 FIN。</p>
<p><strong>例。</strong> 客户初始序号 <span class="tex-math">215</span>，握手后单向发送 <span class="tex-math">100</span> 字节，首字节为 <span class="tex-math">216</span>，末字节为 <span class="tex-math">315</span>。对方连续收到这些数据后确认 <span class="tex-math">316</span>。客户接着发送的 FIN 序号为 <span class="tex-math">316</span>，对方确认 <span class="tex-math">317</span>。若中间有缺口，累计确认号停在第一个缺失字节，即使后面已有数据到达。</p>
</div>

### 超时估计和流量控制

<div class="exam-body" v-pre>
<p>按教材平滑模型，记样本为 <span class="tex-math">S</span>，估计往返时间为 <span class="tex-math">E</span>，偏差为 <span class="tex-math">V</span>。本例明确用更新前的 <span class="tex-math">E</span> 求偏差， <span class="tex-math tex-display">V'=(1-\beta)V+\beta|S-E|,\quad
 E'=(1-\alpha)E+\alpha S,\quad
 \mathrm{RTO}=E'+4V'.</span> 若 <span class="tex-math">\alpha=1/8,\ \beta=1/4</span>，旧值 <span class="tex-math">E=100,V=10</span>，样本 <span class="tex-math">S=140</span>，单位均为毫秒，则 <span class="tex-math">V'=17.5,E'=105</span>，未计最小值限制的估计超时为 <span class="tex-math">175</span> 毫秒。无法区分确认对应首次发送还是重传时，不用该样本估计 RTT。超时后通常采用指数退避。</p>
<p>接收窗口 <span class="tex-math">\mathrm{rwnd}</span> 反映接收端可用缓存，拥塞窗口 <span class="tex-math">\mathrm{cwnd}</span> 反映发送端对网络承载能力的估计。若在途未确认数据为 <span class="tex-math">B</span> 字节，此刻新发数据最多为 <span class="tex-math tex-display">\max\{0,\min(\mathrm{rwnd},\mathrm{cwnd})-B\}.</span> 零接收窗口时，窗口探测可避免一次窗口更新丢失后双方无限等待。</p>
</div>

### 慢启动、拥塞避免和快速恢复

<div class="exam-body" v-pre>
<p>按课堂 Reno 模型，以 MSS 为窗口单位，假设每段及时确认、发送方始终有数据可发。慢启动时每个确认新数据的 ACK 使窗口增加约一个 MSS，每轮约翻倍。到达阈值后进入拥塞避免，每个 RTT 增加约一个 MSS。</p>
<p><strong>例。</strong> 初始窗口为 <span class="tex-math">1</span>，阈值为 <span class="tex-math">16</span>，前四轮可分别发送 <span class="tex-math">1,2,4,8</span> 段。若前三轮均确认，第四轮发满且无确认，此时发出 <span class="tex-math">15</span> 段、确认 <span class="tex-math">7</span> 段、在途 <span class="tex-math">8</span> 段。若发生超时，按在途量折半得到阈值 <span class="tex-math">4</span>，窗口回到 <span class="tex-math">1</span>，接下来各轮起始窗口约为 <span class="tex-math">1,2,4,5,6</span>。</p>
<p>若同样有 <span class="tex-math">8</span> 段在途，先收到三个重复 ACK，则经典 Reno 快速重传缺失段，进入快速恢复时窗口暂设为 <span class="tex-math">4+3=7</span>，收到覆盖恢复点的新确认后回到阈值 <span class="tex-math">4</span>。Tahoe 在快速重传后回到慢启动。计算平均吞吐率时，只有在窗口近似从 <span class="tex-math">W/2</span> 线性增加到 <span class="tex-math">W</span>、RTT 固定且无超时的模型下，才可用 <span class="tex-math">3W/(4\,\mathrm{RTT})</span>，其中 <span class="tex-math">W</span> 以字节计。</p>
</div>
