---
title: "2020 年秋季学期计算机网络期末试卷（计算机学院）及参考解答"
---

# 2020 年秋季学期计算机网络期末试卷（计算机学院）及参考解答

<div class="exam-links">

阅读：[试题](/cs/computer-networks/2020-fall-final-cs) / [答案](/cs/computer-networks/2020-fall-final-cs-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/pdf/2020-fall-final-cs-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/computer-networks/pdf/2020-fall-final-cs-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/latex/2020-fall-final-cs/2020-fall-final-cs.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/raw/2020-fall-final-cs-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/raw/2020-fall-final-cs-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/raw/2020-fall-final-cs-3.jpg)

</div>

## 一、单选题（10×2）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（）是关于循环冗余码（CRC）正确的描述</p>
<p>CRC 可以用于前向纠错</p>
<p>CRC 的检错能力取决于生成多项式</p>
<p>依靠 CRC 就可以实现从发送方到接收方的正确传送</p>
<p>CRC 不能检测突发型错误</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>以太网中二进制指数后退（BEB）算法的主要功能是（）</p>
<p>竞争检测</p>
<p>竞争避让</p>
<p>阻塞信道</p>
<p>流量控制</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（）是关于 IEEE 802.11 MAC 协议的错误描述</p>
<p>可以采用非竞争的方法分配信道</p>
<p>解决了隐藏站（终端）问题</p>
<p>解决了暴露站（终端）问题</p>
<p>不检测冲突</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>IPv4 首部标识字段的作用是（）</p>
<p>序列号</p>
<p>区分服务</p>
<p>分片</p>
<p>网络标识</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>在 IPv4 和 IPv6 中，IP 地址的长度分别是（）</p>
<p>16 比特、48 比特</p>
<p>32 比特、48 比特</p>
<p>32 比特、64 比特</p>
<p>32 比特、128 比特</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>采用 NAT 技术解决 IPv4 地址不足的最主要依据是（）</p>
<p>网络通信是通过物理地址完成的，IP 地址对网络互连作用不大</p>
<p>NAT 路由器有全球 IP 地址</p>
<p>数据包转发时主要考虑将数据包转发到目的网络</p>
<p>本地网络将主机的物理地址与内网 IP 地址作为全球 IP 地址</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（）是关于无分类编址路由表最长前缀匹配的错误描述</p>
<p>可降低路由查找算法的时间复杂度</p>
<p>可能需要遍历整个路由表</p>
<p>前缀长的网络地址虽然在前缀短的网络地址空间中，但可能并不在前缀短的网络中</p>
<p>同一个 IP 地址中的网络地址可能不相同</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>ICMP 协议中（）在报告差错时不将数据包丢弃</p>
<p>重定向</p>
<p>源抑制</p>
<p>超时</p>
<p>目的地不可达</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>（）是网络安全的目标</p>
<p>可用性</p>
<p>完整性</p>
<p>机密性</p>
<p>以上均是</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>MD5 算法摘要长度是（）</p>
<p>64</p>
<p>128</p>
<p>256</p>
<p>512</p>
<p><strong>【解答】</strong> B</p>
</dd>
</dl>
</div>

## 二、简答题（5×8）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>分析 RIP 协议存在不足。</p>
<p><strong>【解答】</strong> (1) 定期更新周期过于频繁（或过小或 30S）；(2) 缺少分层，对大规模网络无法适用；(3) RIP1 存在收敛性问题（或坏消息传的慢）；(4) 用跳数表示距离（或未使用实际代价表示距离）。4 个要点各 2 分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>分析 OSPF 协议存在的不足。</p>
<p><strong>【解答】</strong> (1) 采用可靠（或带确认）洪泛（或广播）开销过大；(2) 协议复杂（或多种链路状态、多种链路）。2 个要点各 4 分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>IEEE 802.3 与 802.11 MAC 协议解决冲突的区别。</p>
<p><strong>【解答】</strong> (1) 802.3：冲突检测；(2) 02.11（原文如此）：冲突避免。2 个要点各 4 分。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>BGP 协议 AS 边界路由器交换信息主要内容。</p>
<p><strong>【解答】</strong> (1) 可达性；(2) 撤销路由（或不可达性）；(3) 路径属性。第 1 个要点 4 分，其他两个要点各 2 分。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>数据报（例如 RIP）网络与虚电路（例如 MPLS）网络转发路由表的区别。</p>
<p><strong>【解答】</strong> (1) 顺序表，查找时间复杂度为 <span class="tex-math">O(N)</span>；(2) 索引表或 Hash 表，查找时间复杂度为 <span class="tex-math">O(1)</span>。2 个要点各 4 分。</p>
</dd>
</dl>
</div>

## 三、计算题（4×10）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一个子网 IP 地址为 <span class="tex-math">10.80.0.0</span>，子网掩码为 <span class="tex-math">225.224.0.0</span>（原文如此）的网络，它的网络地址、广播地址、最小用户地址、最大用户地址分别是？</p>
<p><strong>【解答】</strong> 网络地址：10.64.0.0（2.5 分）</p>
<p>广播地址：10.95.255.255（2.5 分）</p>
<p>最小用户地址：10.64.0.1（2.5 分）</p>
<p>最大用户地址：10.95.255.254（2.5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>生成多项式 <span class="tex-math">G(x)=x^5+x^4+x^2+1\ (110101)</span>，试计算 <span class="tex-math">100110101101</span> 的循环冗余码（CRC）。</p>
<p><strong>【解答】</strong> 11100</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>假定图中的节点为网络路由器、直线为相邻节点间的通信链路、直线上的数字为相邻节点间的通信距离，并且每个路由器至其它路由器的初始值均为 <span class="tex-math">\infty</span>，请使用若干表（每次的一个表对应路由器间交换的路由表）来说明每个路由器（基于距离向量算法）是如何获知至其他路由器的路由表。当距离相同时选用 IP 地址小的节点（假定 IP 地址顺序为 <span class="tex-math">A&lt;B&lt;C&lt;D&lt;E&lt;F</span>）。例如当 <span class="tex-math">A\to B\to C</span> 与 <span class="tex-math">A\to E\to C</span> 地址相同（原文如此）时，选用 <span class="tex-math">A\to B\to C</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/computer-networks/2020-fall-final-cs-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 第一次交换：3 分</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;">A</th>
<th style="text-align: center;">B</th>
<th style="text-align: center;">C</th>
<th style="text-align: center;">D</th>
<th style="text-align: center;">E</th>
<th style="text-align: center;">F</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">A</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(B,4)</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">(E,5)</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
</tr>
<tr>
<td style="text-align: center;">B</td>
<td style="text-align: center;">(A,4)</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(C,2)</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">(F,6)</td>
</tr>
<tr>
<td style="text-align: center;">C</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">(B,2)</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(D,3)</td>
<td style="text-align: center;">(E,1)</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
</tr>
<tr>
<td style="text-align: center;">D</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">(C,3)</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">(F,7)</td>
</tr>
<tr>
<td style="text-align: center;">E</td>
<td style="text-align: center;">(A,5)</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">(C,1)</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(F,8)</td>
</tr>
<tr>
<td style="text-align: center;">F</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">(B,6)</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">(D,7)</td>
<td style="text-align: center;">(E,8)</td>
<td style="text-align: center;">-</td>
</tr>
</tbody>
</table>
</div>
<p>第二次交换：3 分</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;">A</th>
<th style="text-align: center;">B</th>
<th style="text-align: center;">C</th>
<th style="text-align: center;">D</th>
<th style="text-align: center;">E</th>
<th style="text-align: center;">F</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">A</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(B,4)</td>
<td style="text-align: center;">(B,6)</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">(E,5)</td>
<td style="text-align: center;">(B,10)</td>
</tr>
<tr>
<td style="text-align: center;">B</td>
<td style="text-align: center;">(A,4)</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(C,2)</td>
<td style="text-align: center;">(C,5)</td>
<td style="text-align: center;">(C,3)</td>
<td style="text-align: center;">(F,6)</td>
</tr>
<tr>
<td style="text-align: center;">C</td>
<td style="text-align: center;">(B,6)</td>
<td style="text-align: center;">(B,2)</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(D,3)</td>
<td style="text-align: center;">(E,1)</td>
<td style="text-align: center;">(B,8)</td>
</tr>
<tr>
<td style="text-align: center;">D</td>
<td style="text-align: center;"><span class="tex-math">\infty</span></td>
<td style="text-align: center;">(C,5)</td>
<td style="text-align: center;">(C,3)</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(C,4)</td>
<td style="text-align: center;">(F,7)</td>
</tr>
<tr>
<td style="text-align: center;">E</td>
<td style="text-align: center;">(A,5)</td>
<td style="text-align: center;">(C,3)</td>
<td style="text-align: center;">(C,1)</td>
<td style="text-align: center;">(C,4)</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(F,8)</td>
</tr>
<tr>
<td style="text-align: center;">F</td>
<td style="text-align: center;">(B,10)</td>
<td style="text-align: center;">(B,6)</td>
<td style="text-align: center;">(B,8)</td>
<td style="text-align: center;">(D,7)</td>
<td style="text-align: center;">(E,8)</td>
<td style="text-align: center;">-</td>
</tr>
</tbody>
</table>
</div>
<p>第三次交换：4 分</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;">A</th>
<th style="text-align: center;">B</th>
<th style="text-align: center;">C</th>
<th style="text-align: center;">D</th>
<th style="text-align: center;">E</th>
<th style="text-align: center;">F</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">A</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(B,4)</td>
<td style="text-align: center;">(B,6)</td>
<td style="text-align: center;">(B,9)</td>
<td style="text-align: center;">(E,5)</td>
<td style="text-align: center;">(B,10)</td>
</tr>
<tr>
<td style="text-align: center;">B</td>
<td style="text-align: center;">(A,4)</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(C,2)</td>
<td style="text-align: center;">(C,5)</td>
<td style="text-align: center;">(C,3)</td>
<td style="text-align: center;">(F,6)</td>
</tr>
<tr>
<td style="text-align: center;">C</td>
<td style="text-align: center;">(B,6)</td>
<td style="text-align: center;">(B,2)</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(D,3)</td>
<td style="text-align: center;">(E,1)</td>
<td style="text-align: center;">(B,8)</td>
</tr>
<tr>
<td style="text-align: center;">D</td>
<td style="text-align: center;">(C,9)</td>
<td style="text-align: center;">(C,5)</td>
<td style="text-align: center;">(C,3)</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(C,4)</td>
<td style="text-align: center;">(F,7)</td>
</tr>
<tr>
<td style="text-align: center;">E</td>
<td style="text-align: center;">(A,5)</td>
<td style="text-align: center;">(C,3)</td>
<td style="text-align: center;">(C,1)</td>
<td style="text-align: center;">(C,4)</td>
<td style="text-align: center;">-</td>
<td style="text-align: center;">(F,8)</td>
</tr>
<tr>
<td style="text-align: center;">F</td>
<td style="text-align: center;">(B,10)</td>
<td style="text-align: center;">(B,6)</td>
<td style="text-align: center;">(B,8)</td>
<td style="text-align: center;">(D,7)</td>
<td style="text-align: center;">(E,8)</td>
<td style="text-align: center;">-</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>如果传送的明文信息为 <span class="tex-math">m</span>，散列函数为 <span class="tex-math">H(.)</span>，发送方鉴别用 <span class="tex-math">RSA</span> 私钥为 <span class="tex-math">(e,n)</span>、公钥为 <span class="tex-math">(d,n)</span>，对称加密算法、解密算法、密钥分别为 <span class="tex-math">E(.)</span>、<span class="tex-math">D(.)</span>、<span class="tex-math">K</span>。请给出发送方、接收方保证报文信息机密性和完整性的机制（或过程）。（机密性 4 分、完整性 6 分）</p>
<p><strong>【解答】</strong> (1) 机密性：</p>
<p>发送方：（2 分）加密：<span class="tex-math">p=E_K(m)</span></p>
<p>接收方：（2 分）解密：<span class="tex-math">m'=D_K(p)</span></p>
<p>(2) 完整性：</p>
<p>（2 分）发送方：<span class="tex-math">[H(m)]^e \bmod n</span></p>
<p>（2 分）接收方：<span class="tex-math">[H(m')]^d \bmod n</span>（<span class="tex-math">m'</span> 为解密后的明文报文）</p>
<p>（2 分）比较上述两个结果是否一致。</p>
<p>说明：公式中的 <span class="tex-math">H(m)</span> 代表 <span class="tex-math">H(m)</span> 的数值。</p>
</dd>
</dl>
</div>
