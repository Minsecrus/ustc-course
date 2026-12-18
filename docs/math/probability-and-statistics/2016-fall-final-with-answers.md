---
title: "2016 年秋季学期概率论与数理统计（B）期末试卷及参考解答"
---

# 2016 年秋季学期概率论与数理统计（B）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2016-fall-final) / [答案](/math/probability-and-statistics/2016-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2016-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（103 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2016-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2016-fall-final/2016-fall-final.tex)

</div>

## 一、（30 分，每小题均 3 分）填空题或单选题，答案可以直接写在试卷上.

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 为随机事件，<span class="tex-math">\mathrm{P}(A)=0.4</span>，<span class="tex-math">\mathrm{P}(B)=0.3</span>，<span class="tex-math">\mathrm{P}(A|B)=0.4</span>，则（）.</p>
<p>(A) <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 相互独立(B) <span class="tex-math">A</span> 与 <span class="tex-math">B</span> 互斥</p>
<p>(C) <span class="tex-math">A\supset B</span>(D) <span class="tex-math">\mathrm{P}(A\cup B)=\mathrm{P}(A)+\mathrm{P}(B)</span></p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>甲乙二人进行网球比赛，每回合胜者得 1 分，且每回合甲胜的概率为 <span class="tex-math">p\,(0&lt;p&lt;1)</span>，乙胜的概率为 <span class="tex-math">1-p</span>，比赛进行到有一人比另外一个人多 2 分就终止，多 2 分者最终获胜，则甲最终获胜的概率为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">p^2/[p^2+(1-p)^2]</span> 或 <span class="tex-math">p^2/(1-2p+2p^2)</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 服从参数为 <span class="tex-math">\lambda</span> 的 Poisson 分布，且已知 <span class="tex-math">\mathrm{P}(X=1)=\mathrm{P}(X=2)</span>，则 <span class="tex-math">X</span> 取值为 3 的概率为<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\frac43 e^{-2}</span> 或 0.18</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 均服从正态分布 <span class="tex-math">N(0,\sigma^2)</span>，且已知 <span class="tex-math">\mathrm{P}(X\le 2,\ Y\le -2)=0.25</span>，则 <span class="tex-math">\mathrm{P}(X&gt;2,Y&gt;-2)=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 0.25 或 1/4</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 相互独立且分别服从均值为 1 和 1/4 的指数分布，则 <span class="tex-math">\mathrm{P}(X&lt;Y)=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 0.2 或 1/5</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X_1</span> 和 <span class="tex-math">X_2</span> 相互独立，方差均存在，且概率密度函数分别为 <span class="tex-math">f_1(x)</span> 和 <span class="tex-math">f_2(x)</span>. 若 <span class="tex-math">Y_1</span> 的概率密度函数为 <span class="tex-math">[f_1(y)+f_2(y)]/2</span>，而 <span class="tex-math">Y_2=(X_1+X_2)/2</span>，则（）.</p>
<p>(A) <span class="tex-math">\mathrm{E}[Y_1]&gt;\mathrm{E}[Y_2]</span>，<span class="tex-math">\mathrm{Var}[Y_1]&gt;\mathrm{Var}[Y_2]</span>(B) <span class="tex-math">\mathrm{E}[Y_1]=\mathrm{E}[Y_2]</span>，<span class="tex-math">\mathrm{Var}[Y_1]=\mathrm{Var}[Y_2]</span></p>
<p>(C) <span class="tex-math">\mathrm{E}[Y_1]=\mathrm{E}[Y_2]</span>，<span class="tex-math">\mathrm{Var}[Y_1]&lt;\mathrm{Var}[Y_2]</span>(D) <span class="tex-math">\mathrm{E}[Y_1]=\mathrm{E}[Y_2]</span>，<span class="tex-math">\mathrm{Var}[Y_1]&gt;\mathrm{Var}[Y_2]</span></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>在假设检验中，下列关于拒绝域和接受域说法错误的是（）.</p>
<p>(A) 与显著性水平 <span class="tex-math">\alpha</span> 有关(B) 与所构造的统计量的分布有关</p>
<p>(C) 随样本观测值的不同而改变(D) 互不相交</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,X_2,X_3,X_4</span> 为来自总体 <span class="tex-math">N(1,\sigma^2)</span> 的一组简单随机样本，则 <span class="tex-math">T=\frac{(X_1-X_2)^2}{(X_3+X_4-2)^2}</span> 的分布为（）.</p>
<p>(A) <span class="tex-math">t_1</span>(B) <span class="tex-math">F_{1,1}</span>(C) <span class="tex-math">F_{2,2}</span>(D) 以上皆不正确.</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 为来自二项总体 <span class="tex-math">B(n,p)</span> 的一组简单随机样本，且记 <span class="tex-math">\overline{X}</span> 和 <span class="tex-math">S^2</span> 为样本均值和样本方差. 若 <span class="tex-math">\overline{X}+kS^2</span> 为 <span class="tex-math">np^2</span> 的一个无偏估计，则常数 <span class="tex-math">k=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">-1</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设正态总体 <span class="tex-math">X\sim N(\mu,\sigma^2)</span>，其中参数 <span class="tex-math">\mu</span> 和 <span class="tex-math">\sigma^2</span> 均未知. 若样本容量 <span class="tex-math">n</span> 和置信系数 <span class="tex-math">1-\alpha</span> 均保持不变，对于不同的样本观测值，则总体均值 <span class="tex-math">\mu</span> 的置信区间长度（）.</p>
<p>(A) 始终保持不变(B) 与 <span class="tex-math">\mu</span> 的真值有关</p>
<p>(C) 与样本均值有关(D) 不固定.</p>
<p><strong>【解答】</strong> D</p>
</dd>
</dl>
</div>

## 二、（11 分）

<div class="exam-body" v-pre>
<p>设二维随机向量 <span class="tex-math">(X,Y)</span> 的概率密度函数为 <span class="tex-math">f(x,y)=\begin{cases} Ax^2, &amp; 0&lt;|x|&lt;y&lt;1;\\ 0, &amp; \text{其它}.\end{cases}</span> 试求常数 <span class="tex-math">A</span> 的值及条件概率 <span class="tex-math">\mathrm{P}(X\le 0.25|Y=0.5)</span>.</p>
<p><strong>【解答】</strong> 常数 <span class="tex-math">A=6</span>.（5分）</p>
<p>由 <span class="tex-math">f_Y(y)=4y^3</span>，<span class="tex-math">0&lt;y&lt;1</span> 及 <span class="tex-math">f_{X|Y}(x|y)=\frac{3x^2}{2y^3}</span>，<span class="tex-math">-y&lt;x&lt;y</span>，可知 <span class="tex-math">f_{X|Y}(x|\frac12)=12x^2</span>，<span class="tex-math">-\frac12&lt;x&lt;\frac12</span>. 故 <span class="tex-math tex-display">\mathrm{P}(X\le 1/4|Y=1/2)=\int_{-1/2}^{1/4}12x^2\,\mathrm{d}x=\frac{9}{16}.\qquad\text{（6分）}</span></p>
</div>

## 三、（16 分）

<div class="exam-body" v-pre>
<p>设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 相互独立，且 <span class="tex-math">X</span> 的概率分布为 <span class="tex-math">\mathrm{P}(X=0)=\mathrm{P}(X=2)=0.5</span>，<span class="tex-math">Y</span> 的概率密度函数为 <span class="tex-math">f(y)=\begin{cases} 2y, &amp; 0&lt;y&lt;1;\\ 0, &amp; \text{其它}.\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">\mathrm{P}(Y\le \mathrm{E}Y)</span>;</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求 <span class="tex-math">Z=X+Y</span> 的概率密度函数.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 由 <span class="tex-math">\mathrm{E}Y=\frac23</span>，知 <span class="tex-math">\mathrm{P}(Y\le \mathrm{E}Y)=\int_0^{2/3}2y\,\mathrm{d}y=4/9</span>.（6分）</p>
<p>2. 对任意 <span class="tex-math">0&lt;z&lt;3</span>，由全概率公式可知 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(Z\le z)&amp;=\frac12\mathrm{P}(Y\le z)+\frac12\mathrm{P}(Y\le z-2)\\
&amp;=\begin{cases}
z^2/2, &amp; 0\le z&lt;1;\\
1/2, &amp; 1\le z&lt;2;\\
((z-2)^2+1)/2, &amp; 2\le z&lt;3.
\end{cases}\qquad\text{（5分）}
\end{align*}</span> 从而 <span class="tex-math">Z</span> 的概率密度函数为 <span class="tex-math tex-display">l(z)=\begin{cases}
z, &amp; 0\le z&lt;1;\\
z-2, &amp; 2\le z&lt;3;\\
0, &amp; \text{其它}.
\end{cases}\qquad\text{（5分）}</span></p>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>某工程师为了解一台天平的精度，用该天平对一物体进行 <span class="tex-math">n</span> 次测量，该物体的质量 <span class="tex-math">\mu</span> 是已知的. 设 <span class="tex-math">n</span> 次测量结果 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 相互独立且服从正态分布 <span class="tex-math">N(\mu,\sigma^2)</span>，该工程师记录的是 <span class="tex-math">n</span> 次测量的绝对误差 <span class="tex-math">Z_i=|X_i-\mu|</span>，<span class="tex-math">i=1,2,\cdots,n</span>. 现利用这些绝对误差来估计标准差 <span class="tex-math">\sigma</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求 <span class="tex-math">Z_i</span> 的概率密度函数;</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用一阶矩求 <span class="tex-math">\sigma</span> 的矩估计量;</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求 <span class="tex-math">\sigma</span> 的极大似然估计量.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 1. 概率密度函数为 <span class="tex-math">f(z)=\frac{2}{\sqrt{2\pi}\sigma}\exp\{-\frac{z^2}{2\sigma^2}\}</span>，<span class="tex-math">z&gt;0</span>.（5分）</p>
<p>2. 由于 <span class="tex-math">\mathrm{E}[Z_i]=\frac{2\sigma}{\sqrt{2\pi}}</span>，故 <span class="tex-math">\sigma</span> 的矩估计量为 <span class="tex-math">\hat\sigma=\sqrt{\frac{\pi}{2}}\,\overline{Z}</span>，其中 <span class="tex-math">\overline{Z}=\frac1n\sum_{i=1}^n Z_i</span>.（5分）</p>
<p>3. 由对数似然函数为 <span class="tex-math">l(\sigma)=c-n\ln\sigma-\frac{1}{2\sigma^2}\sum_{i=1}^n z_i^2</span>，其中 <span class="tex-math">c</span> 为一与 <span class="tex-math">\sigma</span> 无关的常数，令 <span class="tex-math">\frac{\mathrm{d}l(\sigma)}{\mathrm{d}\sigma}=0</span>，可知 <span class="tex-math">\sigma</span> 的极大似然估计量为 <span class="tex-math">\hat\sigma=\sqrt{\frac1n\sum_{i=1}^n Z_i^2}</span>.</p>
</div>

## 五、（18 分）

<div class="exam-body" v-pre>
<p>在质量管理中，产品的优良性和稳定性可以分别用均值和方差来体现. 要比较甲乙两厂所生产的电视机的质量是否有差异，对两厂所生产的各 10 台产品的使用情况进行了追踪调查，得到这 20 台电视机的寿命（单位：年）数据如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">甲</th>
<th style="text-align: center;">8</th>
<th style="text-align: center;">7</th>
<th style="text-align: center;">9</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">12</th>
<th style="text-align: center;">10</th>
<th style="text-align: center;">9</th>
<th style="text-align: center;">10</th>
<th style="text-align: center;">8</th>
<th style="text-align: center;">7</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">乙</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">11</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
</tr>
</tbody>
</table>
</div>
<p>设电视机的寿命服从正态分布，利用假设检验的知识判断两厂所生产电视机的寿命是否有显著差异（显著性水平取 <span class="tex-math">\alpha=0.05</span>）.</p>
<p><strong>【解答】</strong> 由样本观测值得 <span class="tex-math">\bar x=8.5</span>，<span class="tex-math">s_1^2=3.83</span>，<span class="tex-math">n_1=10</span>；<span class="tex-math">\bar y=7.1</span>，<span class="tex-math">s_2^2=4.99</span>，<span class="tex-math">n_2=10</span>.（4分）</p>
<p>先检验两总体的方差是否相等. 此时 <span class="tex-math">F=\frac{3.83}{4.99}=0.768</span>，而由附表可得 <span class="tex-math">F_{9,9}(0.025)=4.03</span>，<span class="tex-math">F_{9,9}(0.975)=1/4.03=0.248</span>. 因为 <span class="tex-math">0.248&lt;F&lt;4.03</span>，我们可以认为两总体方差相等.（7分）</p>
<p>再检验两总体均值是否相等. 此时 <span class="tex-math">s_w^2=4.411</span>，而统计量 <span class="tex-math">t=\frac{\bar x-\bar y}{s_w\sqrt{1/n_1+1/n_2}}=-1.235</span>（原文如此）. 故由 <span class="tex-math">|t|&lt;t_{18}(0.025)=2.101</span>，我们也可认为两总体均值相等. 综上可知，我们可以认为两厂所生产电视机的寿命没有显著性差异.（7分）</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>对截止目前为止一共 44 位美国总统（含候任总统 Trump）的星座进行分析，发现十二星座中天蝎座和水瓶座各有 5 人，双子座和射手座各有 3 人，处女座和白羊座各有两人，而其余星座均有 4 人. 于是有人宣称有些星座擅长当美国总统，而有些星座则不擅长. 结合你所学的知识，说明该说法是否有统计学上的依据？（显著性水平取 <span class="tex-math">\alpha=0.05</span>）</p>
<p><strong>【解答】</strong> 首先建立假设 <span class="tex-math">H_0</span>：每个星座当上美国总统的可能性是一样的. 计算 <span class="tex-math">\chi^2</span> 统计量的值为 <span class="tex-math">2.91&lt;\chi^2_{11}(0.05)=24.725</span>. 接受 <span class="tex-math">H_0</span>，故我们可以认为该说法没有统计学上的依据.</p>
</div>

## 附录：上分位数表

<div class="exam-body" v-pre>
<p><span class="tex-math">F_{10,10}(0.025)=3.72</span>，<span class="tex-math">F_{9,9}(0.025)=4.03</span>，<span class="tex-math">F_{10,10}(0.05)=2.98</span>，<span class="tex-math">F_{9,9}(0.05)=3.18</span>，</p>
<p><span class="tex-math">t_{20}(0.025)=2.086</span>，<span class="tex-math">t_{19}(0.025)=2.093</span>，<span class="tex-math">t_{18}(0.025)=2.101</span>，<span class="tex-math">\chi^2_{11}(0.05)=24.725</span>.</p>
</div>
