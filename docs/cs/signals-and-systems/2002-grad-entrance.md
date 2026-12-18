---
title: "2002 年硕士研究生入学考试信号与系统试卷"
---

# 2002 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2002-grad-entrance.pdf) · [⬇️ 下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2002-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2002-grad-entrance/2002-grad-entrance.tex) · [🗂️ 原合集（第 15-18 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>线性时不变系统输入 <span class="tex-math">x(t)</span> 与零状态响应 <span class="tex-math">y(t)</span> 之间关系为： <span class="tex-math tex-display">y(t)=\int_{-\infty}^{t}\mathrm{e}^{-(t-\tau)}x(\tau-2)\,\mathrm{d}\tau</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求系统的单位冲击响应 <span class="tex-math">h(t)</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求当 <span class="tex-math">x(t)=u(t+1)-u(t-2)</span> 时的零状态响应，<span class="tex-math">u(t)</span> 为单位阶跃信号；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>用简便方法求图（1）所示之系统的响应。图中 <span class="tex-math">h(t)</span> 为（1）中结果，<span class="tex-math">x(t)</span> 与（2）中相同。</p>
</dd>
</dl>
<p>（16 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2002-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span><br />
<span class="tex-math">h_1(t)=\delta(t-1)</span><br />
图（1）
</div>
</div></dd>
<dt><span>二、</span></dt>
<dd>
<p>设 <span class="tex-math">f(t)</span> 为升余弦脉冲信号，即： <span class="tex-math tex-display">f(t)=\begin{cases}
\dfrac{1}{2}(1+\cos\pi t), &amp; |t|\le 1\\[6pt]
0, &amp; |t|&gt;1
\end{cases}</span> 试用以下方法求其频谱函数 <span class="tex-math">F(\mathrm{j}\omega)</span>：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>利用付立叶变换定义；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>利用微分特性；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>将它看作是窗口函数 <span class="tex-math">g_2(t)</span> 与周期升余弦函数 <span class="tex-math">(1+\cos\pi t)/2</span> 的乘积。</p>
</dd>
</dl>
<p>（16 分）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>系统如图（3）所示，当信号 <span class="tex-math">f(t)</span> 和 <span class="tex-math">s(t)</span> 输入到乘法器后再经过带通滤波器，其输出为 <span class="tex-math">y(t)</span>。带通滤波器的幅频特性 <span class="tex-math">H(\mathrm{j}\omega)</span> 亦示于图（3）中，相频特性 <span class="tex-math">\phi(\omega)=0</span>。设： <span class="tex-math tex-display">f(t)=\frac{\sin 2t}{2\pi t},\quad s(t)=\cos 1000t,\qquad -\infty&lt;t&lt;\infty</span> 试求输出 <span class="tex-math">y(t)</span>。（16 分）</p>
<div class="center">
<div class="minipage">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2002-grad-entrance-fig-02.svg" alt="图 2" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2002-grad-entrance-fig-03.svg" alt="图 3" loading="lazy" /></span><br />
图（3）</p>
</div>
</div>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>设： <span class="tex-math tex-display">Z(z)=\frac{z^2-6z-18.5}{z^3+1.5z^2-8.5z-15}</span> 它的三个极点分别为， <span class="tex-math tex-display">z_1=\rho_1\mathrm{e}^{\mathrm{j}\theta_1},\quad z_2=\rho_2\mathrm{e}^{\mathrm{j}\theta_2},\quad z_3=\rho_3\mathrm{e}^{\mathrm{j}\theta_3}</span> 且：<span class="tex-math">\rho_1&gt;\rho_2&gt;\rho_3</span>。就收敛域的下面四种可能情况，</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: left;">（1）<span class="tex-math">|z|&gt;\rho_1</span>；</td>
<td style="text-align: left;">（2）<span class="tex-math">\rho_1&gt;|z|&gt;\rho_2</span>；</td>
</tr>
<tr>
<td style="text-align: left;">（3）<span class="tex-math">\rho_2&gt;|z|&gt;\rho_3</span>；</td>
<td style="text-align: left;">（4）<span class="tex-math">\rho_3&gt;|z|</span></td>
</tr>
</tbody>
</table>
</div>
<p>分别求 <span class="tex-math">x(n)</span>，并指出哪些是因果序列，哪些不是因果序列。（16 分）</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>试用 Laplace 变换计算图（5）中电容的电压。电压源提供的是单位阶跃电压信号。（18 分）</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2002-grad-entrance-fig-04.svg" alt="图 4" loading="lazy" /></span><br />
图（5）</p>
</div>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>用经典法或 z 变换法求解下面差分方程。（18 分） <span class="tex-math tex-display">y(n)-\frac{3}{4}y(n-1)+\frac{1}{8}y(n-2)=2\sin\frac{n\pi}{2}</span> <span class="tex-math tex-display">y(-1)=2,\qquad y(-2)=4</span></p></dd></dl>
</div>
