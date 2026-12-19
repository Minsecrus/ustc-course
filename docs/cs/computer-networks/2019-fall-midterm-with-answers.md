---
title: "2019 年秋季学期计算机网络期中试卷及参考解答"
---

# 2019 年秋季学期计算机网络期中试卷及参考解答

<div class="exam-links">

[试题](/cs/computer-networks/2019-fall-midterm) / [答案](/cs/computer-networks/2019-fall-midterm-answers) / **试题+答案** · [下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/computer-networks/pdf/2019-fall-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/latex/2019-fall-midterm/2019-fall-midterm.tex)

</div>

## 一、单选题（10 分，每题 2 分）

<div class="exam-body" v-pre>
<p><span class="exam-errata">（勘误：共 10 题、每题 2 分，合计应为 20 分；全卷三大题合计 100 分）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>分组在交换网络中需要经历各种延迟，以下哪种延迟对分组的端到端延迟贡献最大（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">（A）传输延迟</td>
<td style="text-align: left;">（B）传播延迟</td>
<td style="text-align: left;">（C）排队延迟</td>
<td style="text-align: left;">（D）不好说</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>以下哪种设备上运行了完整的协议栈（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">（A）终端</td>
<td style="text-align: left;">（B）路由器</td>
<td style="text-align: left;">（C）交换机</td>
<td style="text-align: left;">（D）以上都是</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>协议是以下哪两个实体之间通信时需要遵循的规则？（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">（A）同一个系统的相邻层实体之间</td>
<td style="text-align: left;">（B）不同系统的相同层实体之间</td>
</tr>
<tr>
<td style="text-align: left;">（C）不同系统的不同层实体之间</td>
<td style="text-align: left;">（D）以上都是</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>以下关于电子邮件系统的说法，哪一个是正确的（）</p>
<p>（A）用户信箱是邮件服务器中的一块内存区域</p>
<p>（B）发信人的用户代理将邮件发送到收信人的邮件服务器</p>
<p>（C）收信人的邮件服务器将邮件推送给收信人的用户代理</p>
<p>（D）邮件报文在邮件服务器之间逐跳转发</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>以下哪个协议不能用于访问用户信箱（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">（A）HTTP</td>
<td style="text-align: left;">（B）POP3</td>
<td style="text-align: left;">（C）SMTP</td>
<td style="text-align: left;">（D）IMAP</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>以下有关 DNS 的说法，哪一个是正确的（）</p>
<p>（A）因特网上的每台主机都需要一个域名</p>
<p>（B）一个域名唯一映射到一个 IP 地址</p>
<p>（C）本地域名服务器不属于域名服务器层次</p>
<p>（D）域名解析每次都要从查询根域名服务器开始</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>以下关于 DNS 的说法，哪一个是错误的（）</p>
<p>（A）DNS 请求报文总是使用 UDP 传输</p>
<p>（B）DNS 响应报文可以使用 UDP 或 TCP 传输</p>
<p>（C）当 DNS 响应报文需要可靠传输时使用 TCP</p>
<p>（D）当 DNS 响应报文太大时使用 TCP</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>传输层最基本的功能是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">（A）可靠传输</td>
<td style="text-align: left;">（B）实现进程-进程通信</td>
</tr>
<tr>
<td style="text-align: left;">（C）流量控制</td>
<td style="text-align: left;">（D）拥塞控制</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>主机 A 向主机 B 发送了一个 TCP 段，序号为 90，包含 100 个字节的数据，主机 B 正确收到后发送一个 TCP 段进行确认，以下关于该 TCP 段中的确认序号，哪一个说法是正确的（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">（A）必定是 91</td>
<td style="text-align: left;">（B）必定是 190</td>
<td style="text-align: left;">（C）可能小于 90</td>
<td style="text-align: left;">（D）不可能大于 190</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>套接字（socket）提供的通信服务是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">（A）主机到主机</td>
<td style="text-align: left;">（B）主机到进程</td>
<td style="text-align: left;">（C）进程到主机</td>
<td style="text-align: left;">（D）进程到进程</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
</dl>
</div>

## 二、简答题（50 分，共 6 题）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）设有一个采用 GBN 的数据传输过程：发送方有 4 个分组（pkt0–pkt3）要发送，发送窗口大小为 3，pkt1 在发送过程中丢失，其余分组都没有丢失。在下面的时间线图中，仿照示例，补充完整 4 个分组的发送和接收过程。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/computer-networks/2019-fall-midterm-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）一个基于重传的可靠传输协议通常包含以下要素：差错编码，确认，重传，定时器，分组序号。请解释为什么需要这些要素。</p>
<p><strong>【解答】</strong> 参见教材第 151 页。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（5 分）通信网络中转发数据有两种基本的方法：电路交换和分组交换。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>说明电路交换和分组交换有哪些不同？（至少说出 2 点）</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>为什么 Internet 选择使用分组交换而不是电路交换？</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）电路交换：恒定速率，时延不变；静默期闲置，不够经济。</p>
<p>分组交换：不恒定速率，时延可变；提供更好的带宽共享，充分利用。</p>
<p>（2）计算机的数据是突发式地出现在传输线路的，线路上真正传输数据的时间是很短的，大部分时间都是空闲的。突发数据需要分组交换来处理，电路交换会极大地浪费通信资源。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（5 分）主机 A 向主机 B 发起一个 TCP 连接，假设主机 A 和主机 B 选择的起始序号分别为 129 和 38，将下表中三次握手交换的报文段的相关信息填充完整。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">报文段</th>
<th style="text-align: left;">SYN flag</th>
<th style="text-align: left;">ACK flag</th>
<th style="text-align: left;">Seq number</th>
<th style="text-align: left;">ACK number</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">1</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">2</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">3</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> </p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">报文段</th>
<th style="text-align: center;">SYN</th>
<th style="text-align: center;">ACK</th>
<th style="text-align: center;">seq</th>
<th style="text-align: center;">ack</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">129</td>
<td style="text-align: center;">—</td>
</tr>
<tr>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">38</td>
<td style="text-align: center;">130</td>
</tr>
<tr>
<td style="text-align: center;">3</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">130</td>
<td style="text-align: center;">39</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（10 分）一个 web 服务器可以在 80 端口上同时为大量客户提供服务，而 web 应用是基于 TCP 连接的，因此 TCP 协议支持点-多点连接，请问这个说法是否正确？并请说明原因。</p>
<p><strong>【解答】</strong> 不正确，参见教材第 129 页。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）TCP 确认报文段在 TCP 协议设计中具有非常重要的作用，它被用于确认已收到的报文段，检测丢失的报文段，调整超时定时器的设置、在流量控制和拥塞控制中发挥作用等，请简要说明 TCP 确认报文段是如何发挥以上作用的。</p>
<p><strong>【解答】</strong> 通过确认号字段确认已收到的报文段；</p>
<p>结合序号字段、确认号字段，通过超时和冗余 ACK 检测丢失报文段；</p>
<p>超时重传时（也即认为报文段丢失），调整超时定时器；</p>
<p>通过窗口字段，接收方告知发送方允许发送的数据量，进行流量、拥塞控制。</p>
</dd>
</dl>
</div>

## 三、计算题（30 分，共 3 题）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）采用非持久 HTTP、非流水线持久 HTTP、流水线持久 HTTP 分别下载一个具有 <span class="tex-math">n</span> 个小图片的网页，忽略发送时间，以上三种方案所需要的最小时间分别是多少？（注意：要求写出计算数据）</p>
<p><strong>【解答】</strong> 非持久 HTTP：<span class="tex-math">2(n+1)</span> RTT；</p>
<p>非流水线持久 HTTP：<span class="tex-math">(n+2)</span> RTT；</p>
<p>流水线持久 HTTP：<span class="tex-math">3</span> RTT。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）主机 B 向主机 A 通过一条新建的 TCP 连接发送一批数据，最大报文段长度（MSS）为 1 KB，假设主机 A 每次发送一整个拥塞窗口的数据，待发送出去的报文段都得到了确认或确信已丢失了，再调整拥塞窗口发送下一批数据。每一次发送称为一轮，下表为每一轮发送时的拥塞窗口大小，请回答以下问题。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>起始时，A 设置的拥塞窗口门限是多少？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>哪几轮发送处于慢启动阶段？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>哪几轮发送处于拥塞避免阶段？</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>第 6 轮、第 8 轮中分别发生了什么事？</p>
</dd>
</dl>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">轮次</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">7</th>
<th style="text-align: center;">8</th>
<th style="text-align: center;">9</th>
<th style="text-align: center;">10</th>
<th style="text-align: center;">11</th>
<th style="text-align: center;">12</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">拥塞窗口（KB）</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">4</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> （1）8 或 9。</p>
<p>（2）1–4，9–12。<span class="exam-errata">（勘误：与（3）所列第 11、12 轮重叠）</span></p>
<p>（3）5–6，7–8，11–12。</p>
<p>（4）第 6 轮：冗余 ACK；第 8 轮：超时。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）假设 A 和 B 为两个卫星地面站，它们之间存在一条 10 Mbps 的微波信道，A 和 B 之间的单向传播延迟为 250 ms，A 向 B 发送一系列长度为 50000 比特的分组，B 每收到一个分组就立即在反向信道上发送一个确认，忽略确认分组的发送时间。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>如果采用停-等协议，这条信道的最大利用率是多少？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>如果采用滑动窗口协议，且发送窗口为 10，这条信道的最大利用率是多少？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>如果希望充分利用信道资源，你会选取多大的发送窗口？相应地，分组序号至少需要多少位？</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）<span class="tex-math">1/101</span>。</p>
<p>（2）<span class="tex-math">10/101</span>。</p>
<p>（3）发送窗口取 101；分组序号至少 7 位（GBN）。</p>
</dd>
</dl>
</div>
