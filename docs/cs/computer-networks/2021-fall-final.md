---
title: "2021 年秋季学期计算机网络期末试卷（A 卷）"
---

# 2021 年秋季学期计算机网络期末试卷（A 卷）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/pdf/2021-fall-final.pdf) · [⬇️ 下载 PDF（95 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/computer-networks/pdf/2021-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原合集（第 13-16 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/raw/computer-networks-collection-2017-2021.pdf)

</div>

## 一、填空题（每空 1 分，共 20 分，请将答案写在试卷上！）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出下列协议的全称（中英文皆可），并填写该协议的主要功能或组成：</p>
<p>ARP</p>
<hr />
<p>height -2pt depth 2.4pt，负责解析</p>
<hr />
<p>height -2pt depth 2.4pt地址与</p>
<hr />
<p>height -2pt depth 2.4pt地址的对应关系；</p>
<p>ICMP</p>
<hr />
<p>height -2pt depth 2.4pt，该协议主要包含两类报文：</p>
<hr />
<p>height -2pt depth 2.4pt报文和</p>
<hr />
<p>height -2pt depth 2.4pt报文；</p>
<p>URL</p>
<hr />
<p>height -2pt depth 2.4pt，由协议、</p>
<hr />
<p>height -2pt depth 2.4pt和路径及文件名组成。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在 IEEE802 系列标准中，数据链路层划分为两个子层，分别是</p>
<hr />
<p>height -2pt depth 2.4pt和</p>
<hr />
<p>height -2pt depth 2.4pt子层。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>网络中常说的标识一个数据流的五元组有源 IP 地址、</p>
<hr />
<p>height -2pt depth 2.4pt、</p>
<hr />
<p>height -2pt depth 2.4pt、目的端口号与</p>
<hr />
<p>height -2pt depth 2.4pt。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>在机房完成的课程配套系列实验中，Cisco 路由器 IP 组网模拟采用的软件是</p>
<hr />
<p>height -2pt depth 2.4pt，用来进行抓包分析的软件是</p>
<hr />
<p>height -2pt depth 2.4pt和 tcpdump。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>在 TCP 的套接字通信中，服务器端在建立连接时需执行的套接字（函数）有：</p>
<hr />
<p>height -2pt depth 2.4pt，Bind，</p>
<hr />
<p>height -2pt depth 2.4pt，</p>
<hr />
<p>height -2pt depth 2.4pt。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>常见的防火墙类型有</p>
<hr />
<p>height -2pt depth 2.4pt，</p>
<hr />
<p>height -2pt depth 2.4pt和代理型防火墙。</p>
</dd>
</dl>
</div>

## 二、不定项选择题（前 5 题是单选题；每题 2 分，共 20 分，请将答案写在试卷上！）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>TCP 协议是由下面哪个标准化组织制定：</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A）ITU</td>
<td style="text-align: left;">B）IEEE</td>
<td style="text-align: left;">C）ISO</td>
<td style="text-align: left;">D）IETF</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>关于 CSMA/CD，下面哪个叙述是正确的：</p>
<p>A）CSMA/CD 是一种分布式的共享信道访问控制机制，不需要集中式的控制器</p>
<p>B）CSMA/CD 实现共享信道的无争用（Contention-Free）访问</p>
<p>C）CSMA/CD 运行过程中只要监听到信道空闲就发送数据</p>
<p>D）CSMA/CD 运行过程中如果监听到信道忙，则随机等待一段时间后再开始监听信道</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对 IP 数据报分片的重组通常发生在</p>
<hr />
<p>height -2pt depth 2.4pt上。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A）源主机</td>
<td style="text-align: left;">B）目的主机</td>
<td style="text-align: left;">C）经过的路由器</td>
<td style="text-align: left;">D）经过的交换机</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>以下哪种类型的攻击属于被动攻击：</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A）拒绝服务</td>
<td style="text-align: left;">B）流量分析</td>
<td style="text-align: left;">C）重放</td>
<td style="text-align: left;">D）篡改</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>一个长 2 km 的总线型局域网，带宽为 <span class="tex-math">10^7</span> bps，使用 CSMA/CD 协议。信号沿电缆传播的速度为 <span class="tex-math">2\times10^8</span> m/s，该网络可用的最小数据帧大小为多少？</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A）50 比特</td>
<td style="text-align: left;">B）100 比特</td>
<td style="text-align: left;">C）200 比特</td>
<td style="text-align: left;">D）400 比特</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>关于 MAC 地址，下面哪个或者哪些叙述是正确的：</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A）MAC 地址一般固化在网络设备中</td>
<td style="text-align: left;">B）MAC 地址只需要在链路范围内唯一</td>
</tr>
<tr>
<td style="text-align: left;">C）MAC 地址长度是 64 比特</td>
<td style="text-align: left;">D）MAC 地址可任意配置，不需要统一管理</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>已知一个网络，其地址块为 192.168.10.19/28，下列哪些地址是在该网络上的有效主机地址？</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A）192.168.10.29</td>
<td style="text-align: left;">B）192.168.10.16</td>
<td style="text-align: left;">C）192.168.10.31</td>
<td style="text-align: left;">D）192.168.10.17</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>下列哪些设备可以隔离碰撞域：</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A）中继器</td>
<td style="text-align: left;">B）网关</td>
<td style="text-align: left;">C）以太网交换机</td>
<td style="text-align: left;">D）路由器</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>下列哪些说法是正确的？</p>
<p>A）电路交换是面向连接的，分组交换是无连接的。</p>
<p>B）分组交换是面向连接的，电路交换是无连接的</p>
<p>C）分组交换也有面向连接和无连接之分。</p>
<p>D）电路交换是面向连接的，但面向连接的也可以是分组交换。</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>IPSec 提供下列哪些安全服务：</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A）机密性</td>
<td style="text-align: left;">B）不可否认性</td>
<td style="text-align: left;">C）数据完整性</td>
<td style="text-align: left;">D）抗重播攻击</td>
</tr>
</tbody>
</table>
</dd>
</dl>
</div>

## 三、计算题（每题 6 分，共 24 分，请将答案写在试卷上！）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑一个 50 Kbps 的卫星信道，它的往返传播时间为 500 毫秒，假设帧的大小为 1 Kb，试问，如果采用停-等协议，信道的利用率是多少？假如用滑动窗协议来代替停-等协议，窗口大小多大才能使得信道利用率 100%？（这里的 K 按 1000 计算）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>要发送的数据为 1101011010，采用 CRC 校验，生成多项式 <span class="tex-math">x^4+x+1</span>，试问 1）CRC 校验位是多少？2）采用 CRC 校验后，以太网的数据链路层传输是否就变成可靠了？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>假定使用 Jacobson 算法确定重传定时器超时间隔的过程中，设前个时刻 RTT 的估计值为 80 ms，偏差变量 <span class="tex-math">D</span> 为 16 ms，此时测得从发送数据段到收到确认所花费的时间为 160 ms，那么根据 Jacobson 算法，计算得到的超时间隔为多少？假设所有平滑参数 <span class="tex-math">\alpha</span> 的值取为 <span class="tex-math">7/8</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>主机 A 向主机 B 连续发送了两个 TCP 报文段，其序号分别为 70 和 100，问：1）第一个报文段携带了多少字节的数据？2）主机 B 收到第一个报文段后发出的确认中其确认号应该是多少？3）如果主机 B 收到第二个报文段发回的确认中确认号是 180，那么第二个报文段的数据是多少字节？4）如果主机 A 发送的第一个报文段丢失了，主机 B 收到第二个报文段后，向 A 发送确认，其确认号是多少？</p>
</dd>
</dl>
</div>

## 四、问答题（共 36 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>什么是距离矢量路由算法与链路状态路由算法？各举例一个采用了该算法的路由协议。（8 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>简述 Traceroute 的功能和工作原理？（8 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>拥塞控制与流量控制的起因有何不同？TCP 中是如何进行拥塞窗口（只需描述 Tahoe 算法）和流量控制的？（8 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>如图所示网络，R0、R1、R2、R3 为路由器，子网 1、子网 2、子网 3、子网 4 的 IP 地址数量需求分别为 16、26、18、56，现有 IP 地址块 195.163.1.0/24，请给出划分子网方案，并回答下面问题。（12 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/computer-networks/2021-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>（1）给出子网 1、子网 2、子网 3、子网 4 的子网号和子网掩码。</p>
<p>（2）给所有路由器的端口 0 配置 IP 地址，并且给出路由器 R2 的路由表。</p>
</dd>
</dl>
</div>
