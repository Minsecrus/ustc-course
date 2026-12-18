---
title: "2015 年秋季学期数字逻辑电路期末试卷（A 卷）及参考解答"
---

# 2015 年秋季学期数字逻辑电路期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/cs/digital-circuits/2015-fall-final) / [答案](/cs/digital-circuits/2015-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2015-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（100 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2015-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2015-fall-final/2015-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2015-fall-final.pdf)

</div>

## 一、填空题（每空 1 分，共 18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>十进制数 95.73 对应的 8421BCD 码为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 1001 0101.0111 0011</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>逻辑函数式中的无关项是<span class="blank"></span>项和<span class="blank"></span>项的统称。</p>
<p><strong>【解答】</strong> 约束；任意。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>触发器按触发方式可分为<span class="blank"></span>触发器、<span class="blank"></span>触发器和<span class="blank"></span>触发器；其中<span class="blank"></span>触发器抗干扰能力最强。</p>
<p><strong>【解答】</strong> 电平；边沿；脉冲；边沿。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>函数 <span class="tex-math">F=AB+BC+AC</span> 和 <span class="tex-math">G=\overline{A}\,\overline{B}+\overline{B}\,\overline{C}+\overline{A}\,\overline{C}</span> 之间的逻辑关系是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">F+G=1</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>单稳态触发器的主要用途是<span class="blank"></span>、<span class="blank"></span>、<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 脉冲整形；延时；定时。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>若 <span class="tex-math">A</span> 是逻辑变量，则 <span class="tex-math">A\oplus 1=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">A'</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>256K<span class="tex-math">\times</span>16 位的 RAM 芯片，其地址线是<span class="blank"></span>条，数据线是<span class="blank"></span>条。</p>
<p><strong>【解答】</strong> 18；16。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>石英晶体多谐振荡器的输出脉冲频率取决于<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 石英晶体的固有谐振频率。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>三态门能够输出的三种状态是<span class="blank"></span>、<span class="blank"></span>和<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 高电平；低电平；高阻态。</p>
</dd>
</dl>
</div>

## 二、简答题（共 50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（6 分）将十进制数 465.375 转换为二进制数和十六进制数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（6 分）用公式化简法将函数 <span class="tex-math">F=((XY)'((X\oplus Y)Z)')'</span> 化简为最简与或式。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align*}
F&amp;=((XY)'((X\oplus Y)Z)')'\\
 &amp;=XY+(X\oplus Y)Z\\
 &amp;=XY+XY'Z+X'YZ\\
 &amp;=XYZ+XYZ'+XY'Z+X'YZ\\
 &amp;=XZ+YZ+XYZ'\\
 &amp;=X(Z+Y)+Y(X+Z)=XY+XZ+YZ
\end{align*}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（6 分）试用卡诺图法将下列函数化简为最简与或式： <span class="tex-math tex-display">F=A'D'+AB'C'+B'C'D+A'B'D,\qquad \text{约束条件：}AB+AC=0</span></p>
<p><strong>【解答】</strong> 卡诺图如下（<span class="tex-math">\times</span> 为约束项）：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">AB</span> / <span class="tex-math">CD</span></th>
<th style="text-align: center;">00</th>
<th style="text-align: center;">01</th>
<th style="text-align: center;">11</th>
<th style="text-align: center;">10</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">00</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">01</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">11</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
</tr>
<tr>
<td style="text-align: center;">10</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
</tr>
</tbody>
</table>
</div>
<p>化简得 <span class="tex-math">F=B'+D'</span>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（6 分）什么是组合逻辑电路中的竞争—冒险现象？有哪些方法可以消除竞争—冒险现象？</p>
<p><strong>【解答】</strong> 竞争：门电路两个输入端同时向相反的电平跳变。</p>
<p>竞争—冒险：由于竞争的发生，输出端可能产生尖峰脉冲的现象。</p>
<p>消除方法：① 接入滤波电容；② 引入选通脉冲；③ 修改逻辑设计。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（6 分）CMOS 电路如下图所示，试分析其功能。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 真值表：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">A</span></th>
<th style="text-align: center;"><span class="tex-math">B</span></th>
<th style="text-align: center;"><span class="tex-math">Y</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
</tbody>
</table>
</div>
<p>故 <span class="tex-math">Y=A\oplus B</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（6 分）如图所示的主从 JK 触发器电路中，已知 <span class="tex-math">CLK</span> 和 <span class="tex-math">A</span> 的电压波形如图所示，试画出 <span class="tex-math">Q</span> 端对应的电压波形。设触发器的初始状态为 <span class="tex-math">Q=0</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math">Q^*=JQ'+K'Q=AQ'</span>，又 <span class="tex-math">R'=(CLK\cdot Q)'</span>，故 <span class="tex-math">Q^*=(CLK\cdot Q)'(AQ')</span>。<span class="tex-math">Q</span> 端波形如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>（8 分）用置数法将两片 74160（同步 10 进制计数器）接成 37 进制计数器。74160 的功能表如下表所示，74160 的框图如下图所示。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">CLK</span></th>
<th style="text-align: center;"><span class="tex-math">R_D'</span></th>
<th style="text-align: center;"><span class="tex-math">LD'</span></th>
<th style="text-align: center;"><span class="tex-math">EP</span></th>
<th style="text-align: center;"><span class="tex-math">ET</span></th>
<th style="text-align: left;">工作状态</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: left;">置零</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: left;">预置数</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: left;">保持</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"><span class="tex-math">\times</span></td>
<td style="text-align: center;">0</td>
<td style="text-align: left;">保持（但 <span class="tex-math">C=0</span>）</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">\uparrow</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: left;">计数</td>
</tr>
</tbody>
</table>
<p>74160 功能表</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 左片为低位片，右片为高位片。两片 <span class="tex-math">D_3D_2D_1D_0</span> 均接 0，<span class="tex-math">R_D'</span> 均接 1；低位片 <span class="tex-math">EP=ET=1</span>，其进位 <span class="tex-math">C</span> 接高位片的 <span class="tex-math">EP</span>、<span class="tex-math">ET</span>；两片共用 <span class="tex-math">CLK</span>。计到 36（高位片 0011、低位片 0110）时，由低位片 <span class="tex-math">Q_2</span>、<span class="tex-math">Q_1</span> 与高位片 <span class="tex-math">Q_1</span>、<span class="tex-math">Q_0</span> 经与非门产生 <span class="tex-math">LD'=0</span>，下一个 <span class="tex-math">CLK</span> 上升沿置入 0，计数循环为 0～36 共 37 个状态。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>（6 分）如下图所示为用 555 定时器接成的电路，<span class="tex-math">v_{CO}</span> 为输入，<span class="tex-math">v_O</span> 为输出，试分析该电路功能。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> <span class="tex-math">v_O</span> 为低电平时，<span class="tex-math">C</span> 通过 <span class="tex-math">R_2</span> 放电；当 <span class="tex-math">v_C=v_2=v_6&lt;\frac12V_{CO}</span> 时，<span class="tex-math">Q=1</span>，<span class="tex-math">Q'=0</span>，<span class="tex-math">v_O=1</span>，<span class="tex-math">T_D</span> 截止，<span class="tex-math">V_{CC}</span> 通过 <span class="tex-math">R_1</span>、<span class="tex-math">R_2</span> 向 <span class="tex-math">C</span> 充电；当 <span class="tex-math">v_C=v_2=v_6&gt;V_{CO}</span> 时，<span class="tex-math">Q=0</span>，<span class="tex-math">Q'=1</span>，<span class="tex-math">v_O=0</span>，<span class="tex-math">C</span> 放电。 <span class="tex-math tex-display">\text{放电：}T_1=R_2C\ln\frac{0-V_{CO}}{0-\frac12V_{CO}},\qquad
\text{充电：}T_2=(R_1+R_2)C\ln\frac{V_{CC}-\frac12V_{CO}}{V_{CC}-V_{CO}},</span> <span class="tex-math">f=\dfrac{1}{T_1+T_2}</span>，该电路为压控多谐振荡器。</p>
</dd>
</dl>
</div>

## 三、设计题（共 32 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（14 分）设 A、B、C 为保密锁的 3 个按键，当 A 键单独按下时，锁既不打开也不报警；只有当 A、B、C 或者 A、B 或者 A、C 分别同时按下时，锁才能被打开，当不符合上述组合状态时，将发出报警信息，请设计此保密锁的逻辑电路。</p>
<p>（1）求该逻辑电路的最简与或式；（2）用与非门实现该电路；（3）用 4 选 1 的数据选择器实现该电路。4 选 1 数据选择器的框图如下图所示，在 <span class="tex-math">S'=0</span> 时输出的逻辑函数式为：<span class="tex-math">Y=A_1'A_0'D_0+A_1'A_0D_1+A_1A_0'D_2+A_1A_0D_3</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 设 <span class="tex-math">A</span>、<span class="tex-math">B</span>、<span class="tex-math">C</span> 为 1 表示按下、为 0 表示不按；<span class="tex-math">X_1=1</span> 表示打开，<span class="tex-math">X_1=0</span> 表示不打开；<span class="tex-math">X_2=1</span> 表示报警，<span class="tex-math">X_2=0</span> 表示不报警。真值表：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">A</span></th>
<th style="text-align: center;"><span class="tex-math">B</span></th>
<th style="text-align: center;"><span class="tex-math">C</span></th>
<th style="text-align: center;"><span class="tex-math">X_1</span></th>
<th style="text-align: center;"><span class="tex-math">X_2</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
</tbody>
</table>
</div>
<p>（1）<span class="tex-math">X_1=A(B+C)=AB+AC</span>，<span class="tex-math">X_2=A'(B+C)=A'B+A'C</span>。</p>
<p>（2）<span class="tex-math">X_1=((AB+AC)')'=((AB)'(AC)')'</span>，<span class="tex-math">X_2=((A'B)'(A'C)')'</span>。用与非门实现如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
<p>（3）<span class="tex-math">X_1=ABC+ABC'+AB'C+0\cdot B'C'</span>，<span class="tex-math">X_2=A'BC+A'BC'+A'B'C+0\cdot B'C'</span>。对比 <span class="tex-math">Y=D_3A_1A_0+D_2A_1A_0'+D_1A_1'A_0+D_0A_1'A_0'</span>，令 <span class="tex-math">A_1=B</span>，<span class="tex-math">A_0=C</span>：对 <span class="tex-math">X_1</span>，<span class="tex-math">D_3=D_2=D_1=A</span>，<span class="tex-math">D_0=0</span>；对 <span class="tex-math">X_2</span>，<span class="tex-math">D_3=D_2=D_1=A'</span>，<span class="tex-math">D_0=0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（18 分）某计数器的输出波形如下图所示。（1）试确定该计数器的计数循环中有几个状态？（2）列出状态转换表、画出状态转换图。（3）若使用 D 触发器实现该计数器，写出驱动方程。（4）画出计数器电路图。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （1）计数循环中共有 7 个状态。</p>
<p>（2）状态转换表（表中为次态 <span class="tex-math">Q_3^*Q_2^*Q_1^*</span>）：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">Q_3</span> / <span class="tex-math">Q_2Q_1</span></th>
<th style="text-align: center;">00</th>
<th style="text-align: center;">01</th>
<th style="text-align: center;">11</th>
<th style="text-align: center;">10</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;"><span class="tex-math">\times\times\times</span>（取 011）</td>
<td style="text-align: center;">011</td>
<td style="text-align: center;">111</td>
<td style="text-align: center;">101</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">010</td>
<td style="text-align: center;">001</td>
<td style="text-align: center;">110</td>
<td style="text-align: center;">100</td>
</tr>
</tbody>
</table>
</div>
<p>状态转换图（<span class="tex-math">Q_3Q_2Q_1</span>）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-11.svg" alt="图 11" loading="lazy" /></span></div>
</div>
<p>（3）由状态转换表得 <span class="tex-math tex-display">Q_3^*=Q_2,\qquad Q_2^*=Q_2'Q_1'+Q_3'Q_2'+Q_2Q_1,\qquad Q_1^*=Q_3'+Q_2'Q_1.</span> 由 <span class="tex-math">Q_3^*=D_3</span>，<span class="tex-math">Q_2^*=D_2</span>，<span class="tex-math">Q_1^*=D_1</span>，得驱动方程 <span class="tex-math tex-display">D_3=Q_2,\qquad D_2=Q_2'Q_1'+Q_3'Q_2'+Q_2Q_1,\qquad D_1=Q_3'+Q_2'Q_1.</span> （4）电路图（各 <span class="tex-math">D</span> 端按上述驱动方程由门电路产生）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-with-answers-fig-12.svg" alt="图 12" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
