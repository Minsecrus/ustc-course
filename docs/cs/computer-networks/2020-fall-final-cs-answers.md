---
title: "2020 年秋季学期计算机网络期末试卷（计算机学院）参考解答"
---

# 2020 年秋季学期计算机网络期末试卷（计算机学院）参考解答

<div class="exam-links">

阅读：[试题](/cs/computer-networks/2020-fall-final-cs) / **答案** / [试题+答案](/cs/computer-networks/2020-fall-final-cs-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/pdf/2020-fall-final-cs-answers.pdf) · [⬇️ 下载 PDF（56 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/computer-networks/pdf/2020-fall-final-cs-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/latex/2020-fall-final-cs/2020-fall-final-cs.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/raw/2020-fall-final-cs-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/raw/2020-fall-final-cs-2.jpg) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-networks/raw/2020-fall-final-cs-3.jpg)

</div>

## 一、单选题（10×2）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>B</p>
</dd>
</dl>
</div>

## 二、简答题（5×8）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(1) 定期更新周期过于频繁（或过小或 30S）；(2) 缺少分层，对大规模网络无法适用；(3) RIP1 存在收敛性问题（或坏消息传的慢）；(4) 用跳数表示距离（或未使用实际代价表示距离）。4 个要点各 2 分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(1) 采用可靠（或带确认）洪泛（或广播）开销过大；(2) 协议复杂（或多种链路状态、多种链路）。2 个要点各 4 分。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(1) 802.3：冲突检测；(2) 02.11（原文如此）：冲突避免。2 个要点各 4 分。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(1) 可达性；(2) 撤销路由（或不可达性）；(3) 路径属性。第 1 个要点 4 分，其他两个要点各 2 分。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(1) 顺序表，查找时间复杂度为 <span class="tex-math">O(N)</span>；(2) 索引表或 Hash 表，查找时间复杂度为 <span class="tex-math">O(1)</span>。2 个要点各 4 分。</p>
</dd>
</dl>
</div>

## 三、计算题（4×10）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>网络地址：10.64.0.0（2.5 分）</p>
<p>广播地址：10.95.255.255（2.5 分）</p>
<p>最小用户地址：10.64.0.1（2.5 分）</p>
<p>最大用户地址：10.95.255.254（2.5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>11100</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>第一次交换：3 分</p>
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
<p>(1) 机密性：</p>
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
