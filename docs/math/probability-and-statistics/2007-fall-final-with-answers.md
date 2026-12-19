---
title: "2007 年秋季学期概率论与数理统计期末试卷及参考解答"
---

# 2007 年秋季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2007-fall-final) / [答案](/math/probability-and-statistics/2007-fall-final-answers) / **试题+答案** · [下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2007-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2007-fall-final/2007-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（考期：2008 年 1 月 22 日，闭卷，可用计算器）</p>
</div>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>（15 分）一串 <span class="tex-math">0,1</span> 数字（独立同分布）组成的序列中 <span class="tex-math">1</span> 的概率 <span class="tex-math">p</span> 代表了某种有用的信息，由于某种原因需要对其保密。现对该串数字进行随机加密，对序列中的每一个数字抛一枚硬币（每次正面出现的概率为 <span class="tex-math">\pi</span>），若抛出的为正面，则原序列的数字不变，若抛出的为反面，则原序列中相应的数字由 <span class="tex-math">x</span> 变成 <span class="tex-math">1-x</span>（即 <span class="tex-math">0</span> 变成 <span class="tex-math">1</span>，<span class="tex-math">1</span> 变成 <span class="tex-math">0</span>）。加密后的序列可以公布，其中 <span class="tex-math">1</span> 的概率 <span class="tex-math">p^*</span> 可以估计出来。若知道 <span class="tex-math">\pi</span> 的值，就可以从加密后的序列中的 <span class="tex-math">1</span> 的频率为 <span class="tex-math">p^*</span> 计算出原序列的 <span class="tex-math">p</span>，所以 <span class="tex-math">\pi</span> 称为“密钥”。</p>
<p>（1）现已知 <span class="tex-math">p^*=0.7</span>，如果“密钥” <span class="tex-math">\pi=0.4</span>，试求 <span class="tex-math">p</span>；</p>
<p>（2）试说明为什么均匀硬币（<span class="tex-math">\pi=0.5</span>）不适合用来加密。</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">p^*=p\pi+(1-p)(1-\pi)</span>，<span class="tex-math">p=(p^*-1+\pi)\big/(2\pi-1)</span>，当 <span class="tex-math">p^*=0.55</span><span class="exam-errata">（勘误：题干给的是 <span class="tex-math">p^*=0.7</span>）</span>, <span class="tex-math">\pi=0.4</span> 时，<span class="tex-math">p=0.25</span>；</p>
<p>（2）当 <span class="tex-math">\pi=0.5</span> 时，<span class="tex-math">p^*\equiv 0.5</span>，由此无法解出 <span class="tex-math">p</span>。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（15 分）设随机变量 <span class="tex-math">X</span> 满足：<span class="tex-math">|X|\leq 1</span>，<span class="tex-math">P(X=-1)=1/8</span>，<span class="tex-math">P(X=1)=1/4</span>，而且，<span class="tex-math">X</span> 在 <span class="tex-math">(-1,\,1)</span> 内任一子区间上取值的概率与该子区间的长度成正比。试求：</p>
<p>（1）<span class="tex-math">X</span> 的概率分布函数 <span class="tex-math">F(x)=P(X\leq x)</span>；</p>
<p>（2）<span class="tex-math">X</span> 取负值的概率；（3）<span class="tex-math">X</span> 的数学期望 <span class="tex-math">E(X)</span>。</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">F(x)=\begin{cases}1, &amp; x\geq 1,\\ \frac{5x+7}{16}, &amp; -1&lt;x&lt;1,\\ \frac18, &amp; x=-1,\\ 0, &amp; x&lt;-1;\end{cases}</span>（2）<span class="tex-math">=F(0)=\dfrac{7}{16}</span>；（3）<span class="tex-math">E(X)=\dfrac18</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（20 分）二维随机变量 <span class="tex-math">(X,Y)</span> 的密度函数为： <span class="tex-math tex-display">f(x,y)=\begin{cases}A\mathrm{e}^{-(3x+4y)}, &amp; (x&gt;0,\ y&gt;0),\\ 0, &amp; \text{其他}.\end{cases}</span></p>
<p>（1）试求系数 <span class="tex-math">A=?</span>；（2）<span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 是否独立？</p>
<p>（3）试求 <span class="tex-math">Z=X+Y</span> 的密度函数 <span class="tex-math">f_Z(z)</span>；</p>
<p>（4）试求 <span class="tex-math">Var\left(X\mid X+Y=1\right)</span>。</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">A=12</span>；（2）独立；（3）<span class="tex-math">f_Z(z)=12(\mathrm{e}^{-3z}-\mathrm{e}^{-4z}),\ (z&gt;0)</span>；</p>
<p>（4）<span class="tex-math">f_{X|Z}(x\mid Z=1)=\dfrac{\mathrm{e}^x}{\mathrm{e}-1},\ (0&lt;x&lt;1)</span>；<span class="tex-math">E(X\mid Z=1)=\dfrac{1}{\mathrm{e}-1}</span><span class="exam-note">（注：原解答仅求出 <span class="tex-math">E(X\mid Z=1)</span>，未继续求 <span class="tex-math">\mathrm{Var}(X\mid Z=1)</span>）</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（20 分）设样本 <span class="tex-math">(X_1,X_2,\cdots,X_n)</span> 抽自正态总体 <span class="tex-math">X\sim N(\mu,\,1)</span>，<span class="tex-math">\mu</span> 为未知参数。</p>
<p>（1）试求 <span class="tex-math">\theta=P(X\geq 2)</span> 的极大似然估计 <span class="tex-math">\theta^*</span>（结果可用 <span class="tex-math">\Phi(.)</span> 的形式表示）；</p>
<p>（2）写出 <span class="tex-math">\mu</span> 的 <span class="tex-math">(1-\alpha)</span> 置信区间，并求 <span class="tex-math">\theta</span> 的 <span class="tex-math">(1-\alpha)</span> 置信区间。</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">\theta^*=1-\Phi(2-\overline{X})</span>；（2）<span class="tex-math">\mu\in\overline{X}\pm u_{\frac{\alpha}{2}}\dfrac{1}{\sqrt n}</span>；<span class="tex-math">\theta\in\Phi\Bigl(\overline{X}-2\pm u_{\frac{\alpha}{2}}\dfrac{1}{\sqrt n}\Bigr)</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（15 分）为考查 <span class="tex-math">A,B</span> 两种制鞋材料的耐磨性，用它们制作了 10 双鞋，其中每双鞋的两只鞋分别用 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 两种材料制作（左、右脚两只鞋随机地采用 <span class="tex-math">A</span> 或 <span class="tex-math">B</span>）。10 个男孩试穿这 10 双鞋之后的磨损情况如下表所示（数字代表磨损程度），假定 <span class="tex-math">A,B</span> 两组数据的差服从正态分布，问是否可以认为这两种材料的耐磨性无显著差异？（<span class="tex-math">\alpha=0.05</span>）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">男孩</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">7</th>
<th style="text-align: center;">8</th>
<th style="text-align: center;">9</th>
<th style="text-align: center;">10</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">A</span></td>
<td style="text-align: center;">13.2</td>
<td style="text-align: center;">8.2</td>
<td style="text-align: center;">10.9</td>
<td style="text-align: center;">14.3</td>
<td style="text-align: center;">10.7</td>
<td style="text-align: center;">6.6</td>
<td style="text-align: center;">9.5</td>
<td style="text-align: center;">10.8</td>
<td style="text-align: center;">8.8</td>
<td style="text-align: center;">13.3</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">B</span></td>
<td style="text-align: center;">14.0</td>
<td style="text-align: center;">8.8</td>
<td style="text-align: center;">11.2</td>
<td style="text-align: center;">14.2</td>
<td style="text-align: center;">11.8</td>
<td style="text-align: center;">6.4</td>
<td style="text-align: center;">9.8</td>
<td style="text-align: center;">11.3</td>
<td style="text-align: center;">9.3</td>
<td style="text-align: center;">13.6</td>
</tr>
<tr>
<td style="text-align: center;">差</td>
<td style="text-align: center;"><span class="tex-math">-0.8</span></td>
<td style="text-align: center;"><span class="tex-math">-0.6</span></td>
<td style="text-align: center;"><span class="tex-math">-0.3</span></td>
<td style="text-align: center;"><span class="tex-math">0.1</span></td>
<td style="text-align: center;"><span class="tex-math">-1.1</span></td>
<td style="text-align: center;"><span class="tex-math">0.2</span></td>
<td style="text-align: center;"><span class="tex-math">-0.3</span></td>
<td style="text-align: center;"><span class="tex-math">-0.5</span></td>
<td style="text-align: center;"><span class="tex-math">-0.5</span></td>
<td style="text-align: center;"><span class="tex-math">-0.3</span></td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> <span class="tex-math tex-display">H_0:\mu_Z=0\leftrightarrow H_1:\mu_Z\neq 0</span> <span class="tex-math">\dfrac{\lvert\overline{Z}\rvert}{S_Z\big/\sqrt n}=\dfrac{\lvert -0.41\rvert}{0.3872\big/\sqrt{10}}\approx 3.3485&gt;2.2622=t_{0.025}(9)</span>，拒绝 <span class="tex-math">H_0</span>，有显著差异。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（15 分）投资者感兴趣的一个问题，是上市公司股票价格的变化与其公司总部所在地是否有关。下表给出的是美国两个不同地区（公司总部所在地）的上市公司在 1998 年第三季度内股价变化情况。表格内的数字是相应的上市公司的个数。问股票价格的变化是否存在地区间的差异？（<span class="tex-math">\alpha=0.05</span>）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">总部所在地 / 股价变化</th>
<th style="text-align: center;">上升</th>
<th style="text-align: center;">不变</th>
<th style="text-align: center;">下降</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">新英格兰地区</td>
<td style="text-align: center;">100</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">561</td>
</tr>
<tr>
<td style="text-align: center;">西北地区</td>
<td style="text-align: center;">88</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">370</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> <span class="tex-math">Z\approx 5.4437&lt;5.9915=\chi^2_{0.05}(2)</span>，无法拒绝 <span class="tex-math">H_0</span>，未见有显著差异。</p>
</dd>
</dl>
<div class="center">
<p>（完）</p>
</div>
<p>（参考数值：<span class="tex-math">\chi^2_{0.025}(2)=7.3778</span>；<span class="tex-math">\chi^2_{0.05}(2)=5.9915</span>；<span class="tex-math">\chi^2_{0.025}(6)=14.4494</span>；<span class="tex-math">\chi^2_{0.05}(6)=12.5916</span>；<span class="tex-math">t_{0.025}(9)=2.2622</span>；<span class="tex-math">t_{0.05}(9)=1.8331</span>；<span class="tex-math">t_{0.025}(10)=2.2281</span>；<span class="tex-math">t_{0.05}(10)=1.8125</span>。）</p>
</div>
