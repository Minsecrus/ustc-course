---
title: "2020 年秋季学期概率论与数理统计（B）期末试卷及参考解答"
---

# 2020 年秋季学期概率论与数理统计（B）期末试卷及参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2020-fall-final) / [答案](/math/probability-and-statistics/2020-fall-final-answers) / **试题+答案** · [下载 PDF（119 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2020-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2020-fall-final/2020-fall-final.tex)

</div>

## 一、（30分，每小题3分）填空题或单选题，答案可以直接写在试卷上.

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">A,B</span> 为随机事件，且 <span class="tex-math">0&lt;\mathrm{P}(B)&lt;1</span>，下列为假命题的是（）</p>
<p>(A) 若 <span class="tex-math">\mathrm{P}(A|B)=\mathrm{P}(A)</span>，则 <span class="tex-math">\mathrm{P}(A|\overline{B})=\mathrm{P}(A)</span></p>
<p>(B) 若 <span class="tex-math">\mathrm{P}(A|B)&gt;\mathrm{P}(A)</span>，则 <span class="tex-math">\mathrm{P}(\overline{A}|\overline{B})&gt;\mathrm{P}(\overline{A})</span></p>
<p>(C) 若 <span class="tex-math">\mathrm{P}(A|B)&gt;\mathrm{P}(A|\overline{B})</span>，则 <span class="tex-math">\mathrm{P}(A|B)&gt;\mathrm{P}(A)</span></p>
<p>(D) 若 <span class="tex-math">\mathrm{P}(A|A\cup B)&gt;\mathrm{P}(\overline{A}|A\cup B)</span>，则 <span class="tex-math">\mathrm{P}(A)&gt;\mathrm{P}(B)</span></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设平面上有 <span class="tex-math">n</span> 个点，编号分别为 <span class="tex-math">1,2,\cdots,n</span>. 现一质点在此点集上做随机游动，每次它在一点上停留片刻后就会在其余各点中随机地选择一个并移动到该点上. 已知其初始位置为点 1，则它在第一次返回点 1 之前访问过点 2 的概率是<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{n}{2(n-1)}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 服从参数为 <span class="tex-math">0&lt;p&lt;1</span> 的几何分布，且在条件 <span class="tex-math">X=k</span> 下，<span class="tex-math">Y</span> 服从参数为 <span class="tex-math">k</span> 的指数分布. 对任一实数 <span class="tex-math">y&gt;0</span>，则 <span class="tex-math">\mathrm{P}(Y&gt;y)=</span>（）.</p>
<p>(A) <span class="tex-math">\mathrm{e}^{-y/p}</span>(B) <span class="tex-math">p\mathrm{e}^{-y}</span>(C) <span class="tex-math">p/(y+p)</span>(D) <span class="tex-math">p/(\mathrm{e}^{y}-1+p)</span></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 满足 <span class="tex-math">\mathrm{P}(X^2+Y^2=2)=1</span>，则下列说法中一定不成立的是（）</p>
<p>(A) <span class="tex-math">(X,Y)</span> 为连续型随机向量(B) <span class="tex-math">\mathrm{P}(X+Y=0)=1/2</span></p>
<p>(C) <span class="tex-math">\mathrm{E}X=\mathrm{E}Y=0</span>(D) <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 相互独立</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 为相互独立的标准正态随机变量，则 <span class="tex-math">\mathrm{P}(\max\{X,Y\}\ge 0)=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{3}{4}</span></p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 分别服从参数为 <span class="tex-math">\lambda</span> 和 <span class="tex-math">\mu</span> 的 Poisson 分布，且相互独立. 对任一非负整数 <span class="tex-math">n</span>，则条件期望 <span class="tex-math">\mathrm{E}[X|X+Y=n]=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{n\lambda}{\lambda+\mu}</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>设随机向量 <span class="tex-math">(X,Y)</span> 服从二维正态分布 <span class="tex-math">N(a,a;\sigma^2,\sigma^2;0)</span>，则 <span class="tex-math">\mathrm{Cov}(X,XY^2)=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">(a^2+\sigma^2)\sigma^2</span></p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,X_2,\cdots,X_n,X_{n+1}</span> 是来自总体 <span class="tex-math">N(\mu,\sigma^2)</span> 的简单随机样本，且 <span class="tex-math">\overline{X}=\frac{1}{n}\sum_{i=1}^{n}X_i</span>，<span class="tex-math">m_2=\frac{1}{n}\sum_{i=1}^{n}(X_i-\overline{X})^2</span>. 已知 <span class="tex-math">T=c(X_{n+1}-\overline{X})/\sqrt{m_2}</span> 服从 <span class="tex-math">t</span> 分布，则 <span class="tex-math">c=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\sqrt{\dfrac{n-1}{n+1}}</span></p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>设正态总体 <span class="tex-math">X\sim N(\mu,\sigma^2)</span>，其中 <span class="tex-math">\sigma^2</span> 未知，若样本容量 <span class="tex-math">n</span> 和置信水平 <span class="tex-math">1-\alpha</span> 均保持不变，对不同的样本观察值，则总体均值 <span class="tex-math">\mu</span> 的置信区间长度（）</p>
<p>(A) 与样本均值有关(B) 与 <span class="tex-math">\mu</span> 本身有关(C) 保持不变(D) 不确定</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,X_2,\cdots,X_{16}</span> 是来自总体 <span class="tex-math">N(\mu,4)</span> 的简单随机样本，<span class="tex-math">\overline{X}</span> 为其样本均值，<span class="tex-math">\Phi(x)</span> 为标准正态分布函数. 考虑假设检验问题：<span class="tex-math">H_0:\mu\le 10\leftrightarrow H_1:\mu&gt;10</span>. 若其拒绝域为 <span class="tex-math">W=\{\overline{X}\ge 11\}</span>，则当 <span class="tex-math">\mu=11.5</span> 时，该检验犯第二类错误的概率为（）</p>
<p>(A) <span class="tex-math">1-\Phi(0.5)</span>(B) <span class="tex-math">1-\Phi(1)</span>(C) <span class="tex-math">1-\Phi(1.5)</span>(D) <span class="tex-math">1-\Phi(2)</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
</dl>
</div>

## 二、（10分）

<div class="exam-body" v-pre>
<p>设有两个罐子，一罐中有 <span class="tex-math">m</span> 个红球和 <span class="tex-math">n</span> 个黑球，另一罐中有 <span class="tex-math">n</span> 个红球和 <span class="tex-math">m</span> 个黑球，且 <span class="tex-math">m&gt;n</span>. 某人随机选取一个罐子并从中随机抽取一球，发现为红球. 现将该球放回原罐后并摇匀，然后再次在此罐中随机抽取一球，则它仍为红色的概率是否比 <span class="tex-math">1/2</span> 大？通过计算事件的概率来证明你的结论.</p>
<p><strong>【解答】</strong> 以 <span class="tex-math">A</span> 表示选取的罐子为甲罐（<span class="tex-math">m</span> 红 <span class="tex-math">n</span> 黑）的事件，<span class="tex-math">B</span> 表示第一次取出的球为红球的事件，则由 Bayes 公式可知 <span class="tex-math tex-display">\mathrm{P}(A|B)=\frac{\mathrm{P}(B|A)\mathrm{P}(A)}{\mathrm{P}(B|A)\mathrm{P}(A)+\mathrm{P}(B|A^c)\mathrm{P}(A^c)}=\frac{m}{m+n}.</span> 再由全概率公式可知，第二次抽取的球仍为红色的概率为 <span class="tex-math tex-display">\frac{m}{m+n}\mathrm{P}(A|B)+\frac{n}{m+n}\mathrm{P}(A^c|B)=\frac{m^2+n^2}{(m+n)^2}&gt;\frac{1}{2}.</span></p>
</div>

## 三、（20分）

<div class="exam-body" v-pre>
<p>将区间 <span class="tex-math">(0,2)</span> 随机截成两段，记较短一段的长度为 <span class="tex-math">X</span>，较长一段的长度为 <span class="tex-math">Y</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的相关系数 <span class="tex-math">\mathrm{Corr}(X,Y)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">X</span> 的概率密度函数 <span class="tex-math">f(x)</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>求 <span class="tex-math">Z=\frac{Y}{X}</span> 的概率密度函数 <span class="tex-math">g(z)</span>；</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X^*</span> 与 <span class="tex-math">X</span> 独立同分布，试求 <span class="tex-math">V=2|X-X^*|</span> 的概率密度函数 <span class="tex-math">h(v)</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由 <span class="tex-math">\mathrm{P}(X+Y=2)=1</span> 立知 <span class="tex-math">\mathrm{Corr}(X,Y)=-1</span>.</p>
<p>(2) 设随机变量 <span class="tex-math">U\sim U(0,2)</span>，而 <span class="tex-math">X</span> 取值范围为 <span class="tex-math">(0,1)</span>，故对任意 <span class="tex-math">0&lt;x&lt;1</span>， <span class="tex-math tex-display">\mathrm{P}(X\le x)=\mathrm{P}(U\le x)+\mathrm{P}(2-U\le x)=\frac{x}{2}+\frac{x}{2}=x,</span> 即 <span class="tex-math">X\sim U(0,1)</span>. 故 <span class="tex-math">X</span> 的概率密度函数 <span class="tex-math">f(x)=1</span>，<span class="tex-math">0&lt;x&lt;1</span>.</p>
<p>(3) 易知 <span class="tex-math">Z=\frac{Y}{X}=\frac{2-X}{X}</span> 及 <span class="tex-math">X=\frac{2}{Z+1}</span>，由 (2) 和密度变换公式可知 <span class="tex-math">g(z)=\frac{2}{(z+1)^2}</span>，<span class="tex-math">z&gt;1</span>.</p>
<p>(4) 利用密度变换公式或者几何概型，可知 <span class="tex-math">V</span> 的概率密度函数为 <span class="tex-math tex-display">h(v)=\begin{cases}
v, &amp; 0&lt;v\le 1;\\
2-v, &amp; 1&lt;v&lt;2.
\end{cases}</span> <span class="exam-errata">（勘误：对于 <span class="tex-math">V=2|X-X^*|</span>，正确密度应为 <span class="tex-math">h(v)=1-\frac{v}{2}</span>（<span class="tex-math">0&lt;v&lt;2</span>））</span></p>
<p>注：若上述密度函数表达式中变量范围缺乏或不正确，按每处扣分.</p>
</div>

## 四、（16分）

<div class="exam-body" v-pre>
<p>已知总体 <span class="tex-math">X</span> 的概率密度函数为 <span class="tex-math">f(x)=(\theta+1)x^{\theta}</span>，<span class="tex-math">0&lt;x&lt;1</span>，其中 <span class="tex-math">\theta&gt;-1</span> 为一未知参数. 设 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 是来自该总体的一组简单随机样本.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">\theta</span> 的矩估计量 <span class="tex-math">\hat\theta</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">g(\theta)=\frac{1}{\theta+1}</span> 的极大似然估计量 <span class="tex-math">\hat g</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>问 <span class="tex-math">\hat g</span> 是否为 <span class="tex-math">g(\theta)</span> 的一个无偏估计？证明你的结论.</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>求常数 <span class="tex-math">b</span>，使得对任意实数 <span class="tex-math">x</span>，都有 <span class="tex-math">\lim\limits_{n\to\infty}\mathrm{P}\bigl(\sqrt{n}(\hat g-g(\theta))/b\le x\bigr)=\Phi(x)</span> 成立，其中 <span class="tex-math">\Phi(x)</span> 为标准正态分布函数.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由 <span class="tex-math">\mathrm{E}X=\frac{\theta+1}{\theta+2}</span>，解方程 <span class="tex-math">\frac{\theta+1}{\theta+2}=\overline{X}</span> 可知 <span class="tex-math">\theta</span> 的矩估计量 <span class="tex-math">\hat\theta=\frac{2\overline{X}-1}{1-\overline{X}}</span>.</p>
<p>(2) 由题意，似然函数 <span class="tex-math">L(\theta)=(\theta+1)^n\prod_{i=1}^{n}x_i^{\theta}</span>，从而对数似然函数为 <span class="tex-math tex-display">l(\theta)=\ln L(\theta)=n\ln(\theta+1)+\theta\sum_{i=1}^{n}\ln x_i.</span> 令 <span class="tex-math">\frac{\mathrm{d}l(\theta)}{\mathrm{d}\theta}=0</span>，可得 <span class="tex-math">\frac{n}{\theta+1}+\sum_{i=1}^{n}\ln x_i=0</span>. 由此可知，<span class="tex-math">g(\theta)=\frac{1}{\theta+1}</span> 的极大似然估计量 <span class="tex-math tex-display">\hat g=-\frac{1}{n}\sum_{i=1}^{n}\ln X_i.</span></p>
<p>(3) 记 <span class="tex-math">Y_i=-\ln X_i</span>，<span class="tex-math">i=1,2,\cdots,n</span>，则易知 <span class="tex-math">\{Y_i,1\le i\le n\}</span> 独立同分布于参数为 <span class="tex-math">\theta+1</span> 的指数分布，由此即知 <span class="tex-math">\mathrm{E}\hat g=\frac{1}{\theta+1}</span>. 故 <span class="tex-math">\hat g</span> 是 <span class="tex-math">g(\theta)</span> 的一个无偏估计.</p>
<p>(4) 由上可知，<span class="tex-math">\hat g</span> 可表示为一列独立同分布随机变量 <span class="tex-math">\{Y_i,1\le i\le n\}</span> 的平均，故由经典场合下的中心极限定理可知，常数 <span class="tex-math">b=\sqrt{\mathrm{Var}(Y_1)}=\frac{1}{\theta+1}</span>.</p>
</div>

## 五、（14分）

<div class="exam-body" v-pre>
<p>在 1970 年代后期，人们发现酿造啤酒时麦芽干燥的过程中会形成致癌物质亚硝基二甲胺（NDMA）. 在 1980 年代初期为此开发了一种新麦芽干燥工艺. 独立地随机抽查了新旧工艺下各一组样本，得到 NDMA 含量（以 10 亿份中的份数计）的结果如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">旧工艺</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">7</th>
<th style="text-align: center;">4</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">新工艺</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">3</td>
</tr>
</tbody>
</table>
</div>
<p>设旧、新工艺下的两样本均来自正态总体. 在显著性水平 <span class="tex-math">\alpha=0.05</span> 下，</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>是否可以认为两个总体的方差相等？</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>是否可以认为旧工艺下 NDMA 平均含量比新工艺下显著地大 3？</p>
</dd>
</dl>
<p><strong>【解答】</strong> 先计算一些统计量的值. 旧工艺：<span class="tex-math">n_1=12</span>，<span class="tex-math">\overline{x}=5.25</span>，<span class="tex-math">(n_1-1)S_1^2=10.25</span>；新工艺：<span class="tex-math">n_2=12</span>，<span class="tex-math">\overline{y}=1.5</span>，<span class="tex-math">(n_2-1)S_2^2=11</span>；<span class="tex-math">S_w^2=0.983^2</span>.</p>
<p>(1) <span class="tex-math">H_0:\sigma_1^2=\sigma_2^2\ \leftrightarrow\ H_1:\sigma_1^2\ne\sigma_2^2</span>. 由 <span class="tex-math tex-display">\frac{1}{3.474}=\frac{1}{F_{11,11}(0.025)}&lt;\frac{S_1^2}{S_2^2}=0.932&lt;F_{11,11}(0.025)=3.474,</span> 接受 <span class="tex-math">H_0</span>，即可以认为两个总体的方差相等.</p>
<p>(2) <span class="tex-math">H_0:\overline{X}-\overline{Y}\le 3\ \leftrightarrow\ H_1:\overline{X}-\overline{Y}&gt;3</span>. 由 <span class="tex-math tex-display">t=\frac{\overline{X}-\overline{Y}-3}{S_w\sqrt{\frac{1}{n_1}+\frac{1}{n_2}}}=1.867&gt;t_{22}(0.05)=1.717,</span> 拒绝 <span class="tex-math">H_0</span>，即可以认为旧工艺下 NDMA 平均含量比新工艺下显著地大 3.</p>
</div>

## 六、（10分）

<div class="exam-body" v-pre>
<p>某种鸟在起飞前，双足齐跳的次数 <span class="tex-math">X</span> 服从参数为 <span class="tex-math">p</span> 的几何分布，即其分布律为 <span class="tex-math">\mathrm{P}(X=k)=p(1-p)^{k-1}</span>，<span class="tex-math">k=1,2,\cdots</span>. 某人观测 130 次后，获得一组样本如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">k</span></th>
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
<th style="text-align: center;">11</th>
<th style="text-align: center;">12</th>
<th style="text-align: center;"><span class="tex-math">\ge 13</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">频数</td>
<td style="text-align: center;">48</td>
<td style="text-align: center;">31</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
</tbody>
</table>
</div>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">p</span> 的最大似然估计值（精确到小数点后三位）；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在拟合优度检验中频数一般不能小于 5，故需将上述所有 <span class="tex-math">k\ge 7</span> 情形下的频数进行合并，此时请检验假设“<span class="tex-math">X</span> 服从几何分布”是否成立（显著性水平 <span class="tex-math">\alpha=0.05</span>）.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 对几何分布总体，易知其参数 <span class="tex-math">p</span> 的极大似然估计值为 <span class="tex-math tex-display">\hat p=\frac{1}{\overline{X}}=\frac{130}{363}=0.358.</span></p>
<p>(2) 合并后的数据为</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">k</span></th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;"><span class="tex-math">\ge 7</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">频数</td>
<td style="text-align: center;">48</td>
<td style="text-align: center;">31</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">11</td>
</tr>
</tbody>
</table>
</div>
<p>从而检验统计量 <span class="tex-math tex-display">\begin{aligned}
\chi^2&amp;=\frac{(48-130\times\hat p)^2}{130\times\hat p}+\frac{[31-130\times\hat p(1-\hat p)]^2}{130\times\hat p(1-\hat p)}+\cdots+\frac{[11-130\times(1-\hat p)^6]^2}{130\times(1-\hat p)^6}\\
&amp;=1.868&lt;\chi^2_5(0.05)=11.071.
\end{aligned}</span> 故接受原假设.</p>
</div>

## 附录

<div class="exam-body" v-pre>
<p><span class="tex-math">t_{22}(0.025)=2.074</span>，<span class="tex-math">t_{22}(0.05)=1.717</span>，<span class="tex-math">t_{23}(0.025)=2.069</span>，<span class="tex-math">t_{23}(0.05)=1.714</span></p>
<p><span class="tex-math">F_{11,11}(0.025)=3.474</span>，<span class="tex-math">F_{11,11}(0.05)=2.818</span>，<span class="tex-math">F_{12,12}(0.025)=3.277</span>，<span class="tex-math">F_{12,12}(0.05)=2.687</span></p>
<p><span class="tex-math">\chi^2_5(0.05)=11.071</span>，<span class="tex-math">\chi^2_5(0.95)=1.145</span>，<span class="tex-math">\chi^2_6(0.05)=12.592</span>，<span class="tex-math">\chi^2_6(0.95)=1.635</span></p>
</div>
