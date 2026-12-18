---
title: "2021 年秋季学期模拟与数字电路期中试卷"
---

# 2021 年秋季学期模拟与数字电路期中试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/digital-circuits/2021-fall-midterm-mds-answers) / [试题+答案](/cs/digital-circuits/2021-fall-midterm-mds-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2021-fall-midterm-mds.pdf) · [⬇️ 下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2021-fall-midterm-mds.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2021-fall-midterm-mds/2021-fall-midterm-mds.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2021-fall-midterm-mds-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2021-fall-midterm-mds-2.docx) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2021-fall-midterm-mds-3.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（8 分）将十进制数 202.1 分别转换为二进制数、八进制数和十六进制数（四舍五入保留 1 位有效数字）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）已知十进制数 <span class="tex-math">X=5</span>，<span class="tex-math">Y=7</span>，用 4 位二进制补码形式列竖式计算 <span class="tex-math">X+Y</span> 和 <span class="tex-math">X-Y</span>，将结果转换成十进制形式，并判断运算结果是否溢出。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（10 分）已知 <span class="tex-math">L(A,B,C)=A\overline{B}+B\overline{C}</span>，求：</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p><span class="tex-math">L</span> 的真值表；</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p><span class="tex-math">L</span> 的标准与或式、标准或与式；</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>使用卡诺图化简法，求 <span class="tex-math">L</span> 反函数的最简或与式。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（6 分）用代数法将 <span class="tex-math">\overline{\overline{B}\oplus C+\overline{\overline{A}B}\cdot(\overline{A}+\overline{B}\,\overline{C})+\overline{A}C}</span> 化为最简与或式。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）已知输入 <span class="tex-math">ABCD</span> 为 4 位的余三循环码，<span class="tex-math">A</span> 为最高位，<span class="tex-math">D</span> 为最低位，输出 <span class="tex-math">Y</span> 为余三循环码对应的十进制数的奇偶判断（奇数输出 1，偶数输出 0）。要求写出 <span class="tex-math">Y</span> 的最简表达式，并在下图中画出实现方法。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（18 分）说明以下电路为哪种类型（Mealy/Moore），画出电路的状态转换图和对应的波形图（两个触发器的初始状态均为 0）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（21 分）已知状态图如下，请使用顺序编码、D 触发器和尽量少的门，设计电路。要求写出设计步骤（状态如能化简需化简、写出状态方程和输出方程等）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（15 分）请使用最多 2 个 4 位加法器（ADD）、1 个 2 路 4 位数据选择器（MUX）和尽量少额外的逻辑门，设计实现将 2 个 4 位原码有符号数 <span class="tex-math">a</span> 和 <span class="tex-math">b</span> 相加，输出 4 位原码结果 <span class="tex-math">y</span> 和 1 位溢出标志 <span class="tex-math">v</span>。其中，部件 ADD 的功能：<span class="tex-math">d=a+b+c</span>；MUX 的功能：当 <span class="tex-math">s=0</span> 时，<span class="tex-math">y=m</span>；当 <span class="tex-math">s=1</span> 时，<span class="tex-math">y=n</span>。要求写出设计思路和涉及到的中间变量的逻辑式，并直接在下图中补充完成电路图。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
