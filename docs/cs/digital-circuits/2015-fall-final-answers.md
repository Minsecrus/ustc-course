---
title: "2015 年秋季学期数字逻辑电路期末试卷（A 卷）参考解答"
---

# 2015 年秋季学期数字逻辑电路期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/cs/digital-circuits/2015-fall-final) / **答案** / [试题+答案](/cs/digital-circuits/2015-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/pdf/2015-fall-final-answers.pdf) · [⬇️ 下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/digital-circuits/pdf/2015-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/latex/2015-fall-final/2015-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/digital-circuits/raw/2015-fall-final.pdf)

</div>

## 一、填空题（每空 1 分，共 18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>1001 0101.0111 0011</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>约束；任意。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>电平；边沿；脉冲；边沿。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">F+G=1</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>脉冲整形；延时；定时。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">A'</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>18；16。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>石英晶体的固有谐振频率。</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>高电平；低电平；高阻态。</p>
</dd>
</dl>
</div>

## 二、简答题（共 50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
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
<p>卡诺图如下（<span class="tex-math">\times</span> 为约束项）：</p>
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
<p>竞争：门电路两个输入端同时向相反的电平跳变。</p>
<p>竞争—冒险：由于竞争的发生，输出端可能产生尖峰脉冲的现象。</p>
<p>消除方法：① 接入滤波电容；② 引入选通脉冲；③ 修改逻辑设计。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>真值表：</p>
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
<p><span class="tex-math">Q^*=JQ'+K'Q=AQ'</span>，又 <span class="tex-math">R'=(CLK\cdot Q)'</span>，故 <span class="tex-math">Q^*=(CLK\cdot Q)'(AQ')</span>。<span class="tex-math">Q</span> 端波形如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>左片为低位片，右片为高位片。两片 <span class="tex-math">D_3D_2D_1D_0</span> 均接 0，<span class="tex-math">R_D'</span> 均接 1；低位片 <span class="tex-math">EP=ET=1</span>，其进位 <span class="tex-math">C</span> 接高位片的 <span class="tex-math">EP</span>、<span class="tex-math">ET</span>；两片共用 <span class="tex-math">CLK</span>。计到 36（高位片 0011、低位片 0110）时，由低位片 <span class="tex-math">Q_2</span>、<span class="tex-math">Q_1</span> 与高位片 <span class="tex-math">Q_1</span>、<span class="tex-math">Q_0</span> 经与非门产生 <span class="tex-math">LD'=0</span>，下一个 <span class="tex-math">CLK</span> 上升沿置入 0，计数循环为 0～36 共 37 个状态。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">v_O</span> 为低电平时，<span class="tex-math">C</span> 通过 <span class="tex-math">R_2</span> 放电；当 <span class="tex-math">v_C=v_2=v_6&lt;\frac12V_{CO}</span> 时，<span class="tex-math">Q=1</span>，<span class="tex-math">Q'=0</span>，<span class="tex-math">v_O=1</span>，<span class="tex-math">T_D</span> 截止，<span class="tex-math">V_{CC}</span> 通过 <span class="tex-math">R_1</span>、<span class="tex-math">R_2</span> 向 <span class="tex-math">C</span> 充电；当 <span class="tex-math">v_C=v_2=v_6&gt;V_{CO}</span> 时，<span class="tex-math">Q=0</span>，<span class="tex-math">Q'=1</span>，<span class="tex-math">v_O=0</span>，<span class="tex-math">C</span> 放电。 <span class="tex-math tex-display">\text{放电：}T_1=R_2C\ln\frac{0-V_{CO}}{0-\frac12V_{CO}},\qquad
\text{充电：}T_2=(R_1+R_2)C\ln\frac{V_{CC}-\frac12V_{CO}}{V_{CC}-V_{CO}},</span> <span class="tex-math">f=\dfrac{1}{T_1+T_2}</span>，该电路为压控多谐振荡器。</p>
</dd>
</dl>
</div>

## 三、设计题（共 32 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span>、<span class="tex-math">B</span>、<span class="tex-math">C</span> 为 1 表示按下、为 0 表示不按；<span class="tex-math">X_1=1</span> 表示打开，<span class="tex-math">X_1=0</span> 表示不打开；<span class="tex-math">X_2=1</span> 表示报警，<span class="tex-math">X_2=0</span> 表示不报警。真值表：</p>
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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>（3）<span class="tex-math">X_1=ABC+ABC'+AB'C+0\cdot B'C'</span>，<span class="tex-math">X_2=A'BC+A'BC'+A'B'C+0\cdot B'C'</span>。对比 <span class="tex-math">Y=D_3A_1A_0+D_2A_1A_0'+D_1A_1'A_0+D_0A_1'A_0'</span>，令 <span class="tex-math">A_1=B</span>，<span class="tex-math">A_0=C</span>：对 <span class="tex-math">X_1</span>，<span class="tex-math">D_3=D_2=D_1=A</span>，<span class="tex-math">D_0=0</span>；对 <span class="tex-math">X_2</span>，<span class="tex-math">D_3=D_2=D_1=A'</span>，<span class="tex-math">D_0=0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（1）计数循环中共有 7 个状态。</p>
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
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p>（3）由状态转换表得 <span class="tex-math tex-display">Q_3^*=Q_2,\qquad Q_2^*=Q_2'Q_1'+Q_3'Q_2'+Q_2Q_1,\qquad Q_1^*=Q_3'+Q_2'Q_1.</span> 由 <span class="tex-math">Q_3^*=D_3</span>，<span class="tex-math">Q_2^*=D_2</span>，<span class="tex-math">Q_1^*=D_1</span>，得驱动方程 <span class="tex-math tex-display">D_3=Q_2,\qquad D_2=Q_2'Q_1'+Q_3'Q_2'+Q_2Q_1,\qquad D_1=Q_3'+Q_2'Q_1.</span> （4）电路图（各 <span class="tex-math">D</span> 端按上述驱动方程由门电路产生）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/digital-circuits/2015-fall-final-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
