---
title: "2019 年秋季学期模拟与数字电路期末试卷（回忆版）"
---

# 2019 年秋季学期模拟与数字电路期末试卷（回忆版）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2019-fall-final-mds.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2019-fall-final-mds.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2019-fall-final-mds/2019-fall-final-mds.tex) · [🗂️ 原合集（第 3 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/analog-digital-circuits-recall-2017-2022.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>给出一计数器的状态转换图与计数器引脚功能定义，画出计数器的外围电路。（复位和置数都是异步的）</p>
<p>（据回忆者补充：即利用给定的二进制计数芯片设计一个模 6 的计数器，题中给出了状态转换图，其中状态并不是依次递增 1 的。）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>Verilog 代码阅读（FSM 的 Verilog 描述）。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>c 和 s 分别有什么用（回忆原文：c 下降沿触发时钟信号，r 上升沿触发复位信号）；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>画出 FSM 状态转换图；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>FSM 运行到 S3 时 n 中的值为多少（input d[7] 中 1 的个数）。</p>
</dd>
</dl>
<p>（据回忆者补充：题中代码有一个线网 z 没有定义。）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>用 D 触发器、2-4 线译码器实现一个可编程寄存器，用于逐次比较型 ADC 的计数器。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>考察积分电路 + 传输门 + T 触发器。</p>
<p>（据回忆者补充：一个触发器 + 传输门 + 运放的电路，涉及积分电路、虚短和传输门的工作原理，题目要求画出输出波形。）</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>实现一个 FSM（一共六个状态，已不能化简），根据状态转移图画出状态表，写出 FSM 三个输出端口的激励方程（<span class="tex-math">Q_2</span> 要求使用 T 触发器，<span class="tex-math">Q_1Q_0</span> 使用 D 触发器），并画出门级电路图。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>根据 MOS 管电路图写出电路的功能，输入限制。（回忆原文：两个与非门 <span class="tex-math">C=\overline{AD}</span>，<span class="tex-math">D=\overline{BC}</span>，功能为低电平有效 SR 锁存器，限制为 <span class="tex-math">A</span>、<span class="tex-math">B</span> 不同时为 0）</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>等压降模型二极管，根据 <span class="tex-math">v_i</span> 画出 <span class="tex-math">v_o</span>。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>三极管放大电路，画出交流、直流电路，分析静态工作点，计算 <span class="tex-math">R_i</span>、<span class="tex-math">R_o</span>、<span class="tex-math">A_v</span>，写出电容的作用。（和书上的不太一样）</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>理想运放，分析电路功能，画出电压特性曲线（考察迟滞比较器，加了一个稳压二极管用于输出端限幅）。</p>
</dd>
</dl>
</div>
