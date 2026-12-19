---
title: "2019 年秋季学期计算机网络期中试卷参考解答"
---

# 2019 年秋季学期计算机网络期中试卷参考解答

<div class="exam-links">

[试题](/cs/computer-networks/2019-fall-midterm) / **答案** / [试题+答案](/cs/computer-networks/2019-fall-midterm-with-answers) · [下载 PDF（54 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/computer-networks/pdf/2019-fall-midterm-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/latex/2019-fall-midterm/2019-fall-midterm.tex)

</div>

## 一、单选题（10 分，每题 2 分）

<div class="exam-body" v-pre>
<p><span class="exam-errata">（勘误：共 10 题、每题 2 分，合计应为 20 分；全卷三大题合计 100 分）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>D</p>
</dd>
</dl>
</div>

## 二、简答题（50 分，共 6 题）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>参见教材第 151 页。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（1）电路交换：恒定速率，时延不变；静默期闲置，不够经济。</p>
<p>分组交换：不恒定速率，时延可变；提供更好的带宽共享，充分利用。</p>
<p>（2）计算机的数据是突发式地出现在传输线路的，线路上真正传输数据的时间是很短的，大部分时间都是空闲的。突发数据需要分组交换来处理，电路交换会极大地浪费通信资源。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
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
<p>不正确，参见教材第 129 页。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>通过确认号字段确认已收到的报文段；</p>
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
<p>非持久 HTTP：<span class="tex-math">2(n+1)</span> RTT；</p>
<p>非流水线持久 HTTP：<span class="tex-math">(n+2)</span> RTT；</p>
<p>流水线持久 HTTP：<span class="tex-math">3</span> RTT。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（1）8 或 9。</p>
<p>（2）1–4，9–12。<span class="exam-errata">（勘误：与（3）所列第 11、12 轮重叠）</span></p>
<p>（3）5–6，7–8，11–12。</p>
<p>（4）第 6 轮：冗余 ACK；第 8 轮：超时。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（1）<span class="tex-math">1/101</span>。</p>
<p>（2）<span class="tex-math">10/101</span>。</p>
<p>（3）发送窗口取 101；分组序号至少 7 位（GBN）。</p>
</dd>
</dl>
</div>
