---
title: "2021 年秋季学期模拟与数字电路期中试卷及参考解答"
---

# 2021 年秋季学期模拟与数字电路期中试卷及参考解答

<div class="exam-links">

[试题](/cs/digital-circuits/2021-fall-midterm-mds) / [答案](/cs/digital-circuits/2021-fall-midterm-mds-answers) / **试题+答案** · [下载 PDF（131 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2021-fall-midterm-mds-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2021-fall-midterm-mds/2021-fall-midterm-mds.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（8 分）将十进制数 202.1 分别转换为二进制数、八进制数和十六进制数（四舍五入保留 1 位有效数字）。</p>
<p><strong>【解答】</strong> （答案说明：本答案是同学们考后通过抄在手上等方法共同记忆下来的，或为当中该题满分者的答案，难免有偏差，仅供参考。）</p>
<p>二进制：11001010.0，八进制：321.1，十六进制：CA.2。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）已知十进制数 <span class="tex-math">X=5</span>，<span class="tex-math">Y=7</span>，用 4 位二进制补码形式列竖式计算 <span class="tex-math">X+Y</span> 和 <span class="tex-math">X-Y</span>，将结果转换成十进制形式，并判断运算结果是否溢出。</p>
<p><strong>【解答】</strong> <span class="tex-math">X=(0101)_{\text{补}}</span>，<span class="tex-math">Y=(0111)_{\text{补}}</span>，<span class="tex-math">X+Y=(1101)_{\text{补}}=3</span>，溢出；<span class="tex-math">X-Y=(1110)_{\text{补}}=-2</span>，不溢出。</p>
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
<p><strong>【解答】</strong> 1）真值表略。</p>
<p>2）<span class="tex-math">L=\sum m(2,4,5,6)=\prod M(0,1,3,7)</span>。</p>
<p>3）<span class="tex-math">\overline{L}=(\overline{A}+B)(\overline{B}+C)</span>，注意是求 <span class="tex-math">L</span> <strong>反函数</strong>的最简<strong>或与</strong>式。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（6 分）用代数法将 <span class="tex-math">\overline{\overline{B}\oplus C+\overline{\overline{A}B}\cdot(\overline{A}+\overline{B}\,\overline{C})+\overline{A}C}</span> 化为最简与或式。</p>
<p><strong>【解答】</strong> <span class="tex-math">A\overline{B}C+B\overline{C}</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（12 分）已知输入 <span class="tex-math">ABCD</span> 为 4 位的余三循环码，<span class="tex-math">A</span> 为最高位，<span class="tex-math">D</span> 为最低位，输出 <span class="tex-math">Y</span> 为余三循环码对应的十进制数的奇偶判断（奇数输出 1，偶数输出 0）。要求写出 <span class="tex-math">Y</span> 的最简表达式，并在下图中画出实现方法。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 略。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（18 分）说明以下电路为哪种类型（Mealy/Moore），画出电路的状态转换图和对应的波形图（两个触发器的初始状态均为 0）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 电路为摩尔（Moore）型。画真值表有 3 分。注意两个触发器的 CP 端。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（21 分）已知状态图如下，请使用顺序编码、D 触发器和尽量少的门，设计电路。要求写出设计步骤（状态如能化简需化简、写出状态方程和输出方程等）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{aligned}
Q_1^{n+1}&amp;=\overline{X}\,\overline{Q_1^n}\,Q_0^n+XQ_1^n\overline{Q_0^n},\\
Q_0^{n+1}&amp;=\overline{X}\,\overline{Q_1^n}\,\overline{Q_0^n}+XQ_1^n\overline{Q_0^n},\\
Y&amp;=XQ_1^nQ_0^n.
\end{aligned}</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（15 分）请使用最多 2 个 4 位加法器（ADD）、1 个 2 路 4 位数据选择器（MUX）和尽量少额外的逻辑门，设计实现将 2 个 4 位原码有符号数 <span class="tex-math">a</span> 和 <span class="tex-math">b</span> 相加，输出 4 位原码结果 <span class="tex-math">y</span> 和 1 位溢出标志 <span class="tex-math">v</span>。其中，部件 ADD 的功能：<span class="tex-math">d=a+b+c</span>；MUX 的功能：当 <span class="tex-math">s=0</span> 时，<span class="tex-math">y=m</span>；当 <span class="tex-math">s=1</span> 时，<span class="tex-math">y=n</span>。要求写出设计思路和涉及到的中间变量的逻辑式，并直接在下图中补充完成电路图。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> </p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">a_3</span></th>
<th style="text-align: center;"><span class="tex-math">b_3</span></th>
<th style="text-align: center;"><span class="tex-math">e</span></th>
<th style="text-align: center;"><span class="tex-math">e_3</span></th>
<th style="text-align: center;"><span class="tex-math">f</span></th>
<th style="text-align: center;"><span class="tex-math">y_3</span></th>
<th style="text-align: center;"><span class="tex-math">y_2\sim y_0</span></th>
<th style="text-align: center;"><span class="tex-math">s</span></th>
<th style="text-align: center;"><span class="tex-math">m_3</span></th>
<th style="text-align: center;"><span class="tex-math">n_3</span></th>
<th style="text-align: center;"><span class="tex-math">v</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td rowspan="2" style="text-align: center;"><span class="tex-math">|a|+|b|</span></td>
<td rowspan="2" style="text-align: center;">x</td>
<td rowspan="6" style="text-align: center;"><span class="tex-math">+1</span> / <span class="tex-math">|c|</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">e_2\sim e_0</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">x</td>
<td rowspan="2" style="text-align: center;"><span class="tex-math">e_3</span></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">e_2\sim e_0</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">x</td>
</tr>
<tr>
<td rowspan="2" style="text-align: center;">0</td>
<td rowspan="2" style="text-align: center;">1</td>
<td rowspan="4" style="text-align: center;"><span class="tex-math">+2</span> / <span class="tex-math">|a|-|b|</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">e_2\sim e_0</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">x</td>
<td rowspan="4" style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">f_2\sim f_0</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">x</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td rowspan="2" style="text-align: center;">1</td>
<td rowspan="2" style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">e_2\sim e_0</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">x</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">f_2\sim f_0</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">x</td>
<td style="text-align: center;">0</td>
</tr>
</tbody>
</table>
</div>
<p>卡诺图化简略，<span class="tex-math">s</span>、<span class="tex-math">m_3</span>、<span class="tex-math">n_3</span>、<span class="tex-math">v</span> 各 1 分。参考电路如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p><strong>附：最后一题讲解</strong></p>
<p>给定两个加法器（普通 4 位二进制加法器）和一个 4 位二选一选择器，设计电路，实现 4 位原码的加法器（尽可能少的门电路）。设两个输入分别为 <span class="tex-math">x_3x_2x_1x_0</span> 和 <span class="tex-math">y_3y_2y_1y_0</span>。</p>
<p><strong>方法一：</strong></p>
<p>思路：第一个加法器 ADD(1) 计算 <span class="tex-math">|x|-|y|</span>，那么我们就可以根据第一个加法器的计算结果判断出 <span class="tex-math">|x|</span> 和 <span class="tex-math">|y|</span> 谁大谁小。经过第一个加法器后，我们掌握的信息仅仅是 <span class="tex-math">|x|-|y|</span> 计算结果的补码形式，我们还需要解决的问题有两个：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>如何将 <span class="tex-math">|x|-|y|</span> 的补码形式转化为原码形式；</strong></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>如何计算 <span class="tex-math">|x|+|y|</span>（因为本质上来讲计算 <span class="tex-math">|x|-|y|</span> 是为了解决异号的情况，而计算 <span class="tex-math">|x|+|y|</span> 是为了解决同号的情况）。</strong></p>
</dd>
</dl>
<p>由于我们已经运用了一个加法器 ADD(1) 了，上述问题<strong>“只能通过”</strong>一个加法器 ADD(2) 来实现。</p>
<p>首先我们考虑面临的问题结构（<strong>本质上来讲，我们所面临的问题是由两个分支问题构成的</strong>）：如果“为了解决 <span class="tex-math">|x|-|y|</span> 的补码形式转化为原码形式”这个分支问题，我们应该对 ADD(2) 的输入有一种设置方式；如果“为了解决计算 <span class="tex-math">|x|+|y|</span>”这个分支问题，我们应该对 ADD(2) 的输入有另外一种设置方式。或者说，它如果用 C 语言来表示的话，会是这样子的形式：</p>
<blockquote>
<p>if(x 和 y 异号)//此时我们需要的信息是 <span class="tex-math">|x|-|y|</span><br />
#伪代码：解决 <span class="tex-math">|x|-|y|</span> 的补码形式转化为原码形式;<br />
else if(x 和 y 同号)//此时我们需要的信息是 <span class="tex-math">|x|+|y|</span><br />
#伪代码：解决计算 <span class="tex-math">|x|+|y|</span>;</p>
</blockquote>
<p>面对将一个数字电路设置成类似如上 C 程序的分支情形，是不需要紧张的。利用如下语句：</p>
<p><strong>一个变量 <span class="tex-math">z</span>（可以是 <span class="tex-math">n</span> 位二进制数），在某个条件 control 成立时，<span class="tex-math">z</span> 等于 <span class="tex-math">x</span>；在这个条件 control 不成立时，<span class="tex-math">z</span> 等于 <span class="tex-math">y</span>，则可以把 <span class="tex-math">z</span> 写成如下形式</strong> <span class="tex-math tex-display">z=\mathit{control}\,x+\overline{\mathit{control}}\,y</span> 进一步，我们把变量 <span class="tex-math">z</span> 理解成我们对第二个加法器的输入设置方式，<span class="tex-math">x</span> 是针对“解决 <span class="tex-math">|x|-|y|</span> 的补码形式转化为原码形式”的设置方式，<span class="tex-math">y</span> 是针对“解决计算 <span class="tex-math">|x|+|y|</span>”的设置方式，条件 control 自然就是“<span class="tex-math">x</span> 和 <span class="tex-math">y</span> 同号”。</p>
<p><span class="tex-math">\mathrm{I\_m}_{3}</span> 什么时候为 0？“<span class="tex-math">x_3==0</span> 且 <span class="tex-math">{\mathrm{m\_f}_{3}}==0</span>”或“<span class="tex-math">x_3==1</span> 且 <span class="tex-math">{\mathrm{m\_f}_{3}}==1</span>”。怎么改写成布尔表达式呢？</p>
<p><strong>&amp;&amp; 改写成 <span class="tex-math">\cdot</span>，|| 改写成 <span class="tex-math">+</span>，<span class="tex-math">A==1</span> 改写成 <span class="tex-math">A</span>，<span class="tex-math">A==0</span> 改写成 <span class="tex-math">\overline{A}</span>。</strong></p>
<p>于是 <span class="tex-math">\Rightarrow {\mathrm{I\_m}_{3}}=\overline{x_3}\,\overline{{\mathrm{m\_f}_{3}}}+x_3\,{\mathrm{m\_f}_{3}}</span>。</p>
<p><span class="tex-math">\mathit{control}=x_3y_3+\overline{x_3}\,\overline{y_3}</span>，当且仅当 <span class="tex-math">x</span> 和 <span class="tex-math">y</span> 同号时为 1。电路如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2021-fall-midterm-mds-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
<p><strong>方法二：</strong></p>
<p>思路：<strong>第一个加法器 ADD(1) 处理同号的情况，第二个加法器 ADD(2) 处理异号的情况。</strong>请大家结合“<strong>if-else 分支语句在数字电路中实现的思想</strong>”自己尝试一下。</p>
</dd>
</dl>
</div>
