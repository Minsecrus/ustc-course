---
title: "2018 年秋季学期计算机网络期末试卷（回忆版）"
---

# 2018 年秋季学期计算机网络期末试卷（回忆版）

<div class="exam-links">

[下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/computer-networks/pdf/2018-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/latex/2018-fall-final/2018-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：本卷为考后回忆整理（整理于 2019.01.08）。）</span></p>
<h2 class="unnumbered" id="一选择题10-times-4">一、选择题（10 <span class="tex-math">\times</span> 4%）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>2018 年中国政府工作报告对过去 5 年工作回顾关于创新驱动发展成果，提到<span class="blank"></span>广泛融入各行各业。</p>
<p>A. 互联网B. 移动支付C. 电子商务D. 共享经济</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>从网络分层体系结构来看，不属于网络层的功能是</p>
<p>A. 差错控制B. 流量控制C. 数据转发D. 设备间通信</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>滑动窗口协议回退 N 步的接收方采用<span class="blank"></span>方式确认收到的帧。</p>
<p>A. 逐个确认B. 累计确认C. 否定确认D. 选择确认</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>差错检测加重传适用于</p>
<p>A. 出错概率高的情况B. 出错概率低的情况C. 无线信道D. 单向信道</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>关于 ALOHA，错误的是</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>可用于无线网络的信道分配</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>可用于有线局域网</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>适用于网络负载重的情况</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>适用于网络负载轻的情况</p>
</dd>
</dl>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>以太网 MAC 协议的最小帧长的作用</p>
<p>A. 冲突检测B. 冲突避让C. 冲突增强D. 安全传输</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>IEEE 802.11 MAC 协议使用<span class="blank"></span>控制帧通知隐藏终端互相避让</p>
<p>A. 信标（Beacon）B. RTSC. CTSD. ACK</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>IPv4 首部分段偏移量的单位是<span class="blank"></span>字节</p>
<p>A. 1B. 2C. 4D. 8</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>关于 UDP 检验和，错误的是</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>伪首部包含非零字段，故检验和不可能为 0</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>无法提高 UDP 的可靠性</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>接收方计算检验和有误时，丢弃报文，但报文中的部分参数出错可能引发 ICMP 向源节点报错</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>UDP 检验和的计算和 TCP 检验和的计算一样</p>
</dd>
</dl>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>FTP 的控制连接使用的端口号是</p>
<p>A. 20B. 21C. 25D. 80</p>
</dd>
</dl>
<h2 class="unnumbered" id="二简答题5-times-4">二、简答题（5 <span class="tex-math">\times</span> 4%）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>网络分层体系结构</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>分析面向连接服务的主要优点和缺点</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>分组交换原理</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>使用无分类地址的路由器为什么要用最长掩码匹配方式查找路由表</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>使用 NAT 技术的依据</p>
</dd>
</dl>
</div>

## 三、综合题（40%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>使用最长匹配原则选择端口（6%）</p>
<div class="minipage">
<p>（1）114.112.15.108<br />
</p>
<table>
<thead>
<tr>
<th style="text-align: left;">Prefix</th>
<th style="text-align: center;">Link interface</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">114.112.10.0/23</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: left;">114.112.14.0/23</td>
<td style="text-align: center;">2</td>
</tr>
<tr>
<td style="text-align: left;">114.112.18.0/23</td>
<td style="text-align: center;">3</td>
</tr>
<tr>
<td style="text-align: left;">Otherwise</td>
<td style="text-align: center;">0</td>
</tr>
</tbody>
</table>
</div>
<div class="minipage">
<p>（2）114.112.15.108<br />
</p>
<table>
<thead>
<tr>
<th style="text-align: left;">Prefix</th>
<th style="text-align: center;">Link interface</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">114.112.10.0/23</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: left;">114.112.14.0/23</td>
<td style="text-align: center;">2</td>
</tr>
<tr>
<td style="text-align: left;">114.112.15.0/24</td>
<td style="text-align: center;">4</td>
</tr>
<tr>
<td style="text-align: left;">114.112.18.0/23</td>
<td style="text-align: center;">3</td>
</tr>
<tr>
<td style="text-align: left;">Otherwise</td>
<td style="text-align: center;">0</td>
</tr>
</tbody>
</table>
</div>
<div class="minipage">
<p>（3）114.112.12.108<br />
</p>
<table>
<thead>
<tr>
<th style="text-align: left;">Prefix</th>
<th style="text-align: center;">Link interface</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">114.112.10.0/23</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: left;">114.112.14.0/23</td>
<td style="text-align: center;">2</td>
</tr>
<tr>
<td style="text-align: left;">114.112.15.0/24</td>
<td style="text-align: center;">4</td>
</tr>
<tr>
<td style="text-align: left;">114.112.18.0/23</td>
<td style="text-align: center;">3</td>
</tr>
<tr>
<td style="text-align: left;">Otherwise</td>
<td style="text-align: center;">0</td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>TCP（12%）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/computer-networks/2018-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><span class="exam-note">（注：图中横轴为传输轮次（Round），纵轴为拥塞窗口 cwnd；原图未标注坐标轴名称。）</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>是 TCP Reno 还是 TCP Tahoe，为什么？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>初始的 ssthresh 是多少？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>Round10 发生了什么？Round11 的 cwnd 和 ssthresh 分别是多少？</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>Round22 发生了什么？Round23 的 cwnd 和 ssthresh 分别是多少？</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>Round36 发生了什么？Round37 的 cwnd 和 ssthresh 分别是多少？</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>使用距离向量算法迭代计算每个路由器的向量表（8%）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/computer-networks/2018-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>A 与 B 进行 TCP 传输，填空（7%）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/computer-networks/2018-fall-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>RSA 算法，<span class="tex-math">p=3</span>，<span class="tex-math">q=11</span>（7%）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求 <span class="tex-math">n</span>，<span class="tex-math">z</span>。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>选择 <span class="tex-math">e=3</span>，<span class="tex-math">d=7</span> 可以吗？原因。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>用 <span class="tex-math">(e,n)</span> 加密 <span class="tex-math">M=9</span>，得到 <span class="tex-math">C</span>；用 <span class="tex-math">(d,n)</span> 解密 <span class="tex-math">C</span>，给出过程。</p>
</dd>
</dl>
</dd>
</dl>
</div>
