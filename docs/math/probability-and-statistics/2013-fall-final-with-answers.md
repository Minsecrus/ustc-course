---
title: "2013 年秋季学期概率论与数理统计期末试卷及参考解答"
---

# 2013 年秋季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2013-fall-final) / [答案](/math/probability-and-statistics/2013-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2013-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2013-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2013-fall-final/2013-fall-final.tex)

</div>

## 一、判断选择题（每题 3 分，共 30 分，答题请写在试卷上）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设事件 <span class="tex-math">A,B</span> 相互独立且 <span class="tex-math">P(B)=0.5</span>，<span class="tex-math">P(A-B)=0.3</span>，则 <span class="tex-math">P(B-A)=</span><span class="blank"></span>.</p>
<p>(A) <span class="tex-math">0.1</span> (B) <span class="tex-math">0.2</span> (C) <span class="tex-math">0.3</span> (D) <span class="tex-math">0.4</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">A,B,C</span> 为三个事件，若 <span class="tex-math">P(A)=p</span>，<span class="tex-math">P(B)=2p</span>，<span class="tex-math">P(C)=3p</span> 且 <span class="tex-math">P(AB)=P(BC)</span>，则 <span class="tex-math">p</span> 的最大值为<span class="blank"></span>.</p>
<p>(A) <span class="tex-math">1/3</span> (B) <span class="tex-math">1/4</span> (C) <span class="tex-math">1/5</span> (D) <span class="tex-math">1/6</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">X_n\sim B(n,p)</span>，<span class="tex-math">0&lt;p&lt;1</span>，则当 <span class="tex-math">n</span> 很大时，下列叙述不正确的是<span class="blank"></span>.</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\dfrac{X_n}{n}</span> 依概率收敛到 <span class="tex-math">p</span></td>
<td style="text-align: left;">(B) 若 <span class="tex-math">np\approx 5</span>，则 <span class="tex-math">X_n</span> 近似服从参数为 <span class="tex-math">5</span> 的泊松分布</td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">\dfrac{X_n}{n}</span> 近似服从 <span class="tex-math">N\!\left(p,\dfrac{p(1-p)}{n}\right)</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\dfrac{X_n-np}{\sqrt{p(1-p)}}</span> 近似服从 <span class="tex-math">N(0,1)</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>袋中有 <span class="tex-math">10</span> 个球，里面有 <span class="tex-math">0</span> 个，<span class="tex-math">1</span> 个，<span class="tex-math">2</span> 个，<span class="tex-math">\ldots</span>，<span class="tex-math">10</span> 个白球是等可能的. 今向袋中放入一个白球，然后随机从袋中取出一个球，则这个球为白球的概率是<span class="blank"></span>.</p>
<p>(A) <span class="tex-math">5/10</span> (B) <span class="tex-math">6/11</span> (C) <span class="tex-math">5/11</span> (D) <span class="tex-math">4/11</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">(X,Y)</span> 服从二元正态分布，且有 <span class="tex-math">Var(X)=1</span>，<span class="tex-math">Var(Y)=4</span>. 令 <span class="tex-math">W=X-aY</span>，<span class="tex-math">V=X+aY</span>，则当 <span class="tex-math">a=</span><span class="blank"></span> 时 <span class="tex-math">W</span> 和 <span class="tex-math">V</span> 相互独立.</p>
<p>(A) <span class="tex-math">1</span> (B) <span class="tex-math">1/\sqrt{2}</span> (C) <span class="tex-math">1/2</span> (D) <span class="tex-math">1/4</span></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>假设 <span class="tex-math">\theta</span> 的一个无偏估计量为 <span class="tex-math">\theta</span>（原文如此），其在一组样本下的值为 <span class="tex-math">1.2</span>，则下述描述正确的是<span class="blank"></span>.</p>
<p>(A) <span class="tex-math">E\hat\theta=1.2</span> (B) <span class="tex-math">\theta=1.2</span> (C) 估计量 <span class="tex-math">\hat\theta</span> 不存在系统性误差 (D) <span class="tex-math">\hat\theta</span> 是 <span class="tex-math">\theta</span> 的相合估计</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>考虑假设检验问题 <span class="tex-math">H_0:\theta=0\leftrightarrow H_1:\theta=-1</span>，若 <span class="tex-math">T=T(X)</span> 为 <span class="tex-math">\theta</span> 的估计量，则该假设的拒绝域有形式<span class="blank"></span>（其中 <span class="tex-math">c</span> 为合适的常数）.</p>
<p>(A) <span class="tex-math">T&gt;c</span> (B) <span class="tex-math">T&lt;c</span> (C) <span class="tex-math">|T|&gt;c</span> (D) <span class="tex-math">|T|&lt;c</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>某电子计算机有 <span class="tex-math">100</span> 个终端，每个终端有 <span class="tex-math">15\%</span> 的可能处于闲置状态，若各终端被使用与否是相互独立的，则至少有 <span class="tex-math">15</span> 个终端空闲的概率约为<span class="blank"></span>.</p>
<p>(A) <span class="tex-math">0.3</span> (B) <span class="tex-math">0.4</span> (C) <span class="tex-math">0.5</span> (D) <span class="tex-math">0.6</span></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,X_2,X_3</span> 为来自正态分布 <span class="tex-math">N(0,\sigma^2)</span> 的样本，则 <span class="tex-math">S=\dfrac{X_1-X_2}{\sqrt{2}|X_3|}</span> 服从分布<span class="blank"></span>.</p>
<p>(A) <span class="tex-math">F(1,1)</span> (B) <span class="tex-math">F(2,1)</span> (C) <span class="tex-math">t(1)</span> (D) <span class="tex-math">t(2)</span></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math">X_1,\dots,X_n</span> 为来自正态总体 <span class="tex-math">N(\mu,1)</span> 的样本，若要求 <span class="tex-math">\mu</span> 的 <span class="tex-math">95\%</span> 置信区间长度不超过 <span class="tex-math">0.2</span>，则样本量 <span class="tex-math">n</span> 至少为<span class="blank"></span>.</p>
<p>(A) <span class="tex-math">382</span> (B) <span class="tex-math">383</span> (C) <span class="tex-math">384</span> (D) <span class="tex-math">385</span></p>
<p><strong>【解答】</strong> D</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>假设某种品牌的饮料做促销活动，消费者每买一瓶该饮料可获得奖品 A 和 B 之一，且获得奖品 A 和 B 的概率分别为 <span class="tex-math">0.2</span> 和 <span class="tex-math">0.8</span>. 若某人既想获得 A 又想获得 B，问他平均要买几瓶该品牌的饮料？</p>
<p><strong>【解答】</strong> 设需要买 <span class="tex-math">X</span> 瓶才能即（原文如此）得到 <span class="tex-math">A</span> 又得到 <span class="tex-math">B</span>，则对 <span class="tex-math">n\ge 2</span> 有 <span class="tex-math tex-display">P(X=n)=0.2^{n-1}\times 0.8+0.8^{n-1}\times 0.2.</span> 于是 <span class="tex-math tex-display">EX=\sum_{n=2}^{\infty}\bigl(n\times 0.2^{n-1}\times 0.8+n\times 0.8^{n-1}\times 0.2\bigr)=5.25.</span> 或者 <span class="tex-math tex-display">EX=0.2E(X|A)+0.8E(X|B)=0.2(1+1/0.8)+0.8(1+1/0.2)=5.25.</span></p>
</div>

## 三、（15 分）

<div class="exam-body" v-pre>
<p>设随机变量 <span class="tex-math">X</span> 的概率分布为 <span class="tex-math">P(X=1)=P(X=2)=0.5</span>，随机变量 <span class="tex-math">Y</span> 在给定 <span class="tex-math">X=k</span> 时服从均匀分布 <span class="tex-math">U(0,k)</span>，<span class="tex-math">(k=1,2)</span>. 试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求随机变量 <span class="tex-math">Y</span> 的分布函数 <span class="tex-math">F_Y(y)</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">X</span> 和 <span class="tex-math">Y</span> 的相关系数.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 当 <span class="tex-math">y\ge 0</span> 时有 <span class="tex-math tex-display">F_Y(y)=
\begin{cases}
0, &amp; y&lt;0;\\
0.75y, &amp; 0\le y\le 1;\\
0.5+0.25y, &amp; 1&lt;y&lt;2;\\
1, &amp; y\ge 2.
\end{cases}</span></p>
<p>(2) 容易得出 <span class="tex-math tex-display">\begin{align*}
&amp;EX=1.5,\quad EX^2=0.5(1+4)=2.5,\\
&amp;EY=E(Y|X=1)P(X=1)+E(Y|X=2)P(X=2)=0.5(0.5+1)=0.75,\\
&amp;EY^2=\frac56,\quad E(XY)==1.25\text{（原文如此）}.
\end{align*}</span> 进而 <span class="tex-math tex-display">\operatorname{Var}(X)=EX^2-(EX)^2=\frac14,\quad \operatorname{Var}(Y)=\frac{13}{48},\quad \operatorname{Cov}(X,Y)=EXY-EXEY=\frac18.</span> 最后 <span class="tex-math tex-display">\rho(X,Y)=\frac{\operatorname{Cov}(X,Y)}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}}=\sqrt{\frac{3}{13}}.</span></p>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p><span class="tex-math">X_1,\dots,X_n</span> 和 <span class="tex-math">Y_1,\dots,Y_m</span> 为分别抽自正态总体 <span class="tex-math">N(\theta,1)</span> 和 <span class="tex-math">N(\theta,4)</span> 中抽取的独立样本，记 <span class="tex-math">\bar X=\sum_{i=1}^n X_i/n</span>，<span class="tex-math">\bar Y=\sum_{j=1}^m Y_j/m</span>. 试</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">\theta</span> 的最大似然估计为 <span class="tex-math">\hat\theta=\dfrac{4n}{4n+m}\bar X+\dfrac{m}{4n+m}\bar Y</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明 <span class="tex-math">\hat\theta</span> 在一切形如 <span class="tex-math">c\bar X+d\bar Y</span> 的无偏估计里方差最小.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>基于 <span class="tex-math">\hat\theta</span>，作出 <span class="tex-math">\theta</span> 的置信系数为 <span class="tex-math">1-\alpha</span> 的置信区间.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 由对数似然函数 <span class="tex-math tex-display">l(\theta)\propto -\frac12\sum(X_i-\theta)^2-\frac18\sum(Y_j-\theta)^2</span> 看见其最大值为 <span class="tex-math">\hat\theta=\dfrac{4n}{4n+m}\bar X+\dfrac{m}{4n+m}\bar Y</span>.</p>
<p>(2) 由无偏性知 <span class="tex-math">c+d=1</span>，再由方差 <span class="tex-math tex-display">Var\bigl(c\bar X+(1-c)\bar Y\bigr)=c^2\frac1n+(1-c)^2\frac4m</span> 最小化该方差得到 <span class="tex-math">c=\dfrac{4n}{4n+m}</span><span style="color: red">[据上下文补]</span>，对比 <span class="tex-math">\hat\theta</span> 从而得证.</p>
<p>(3) 由于 <span class="tex-math">\hat\theta\sim N\!\left(\theta,\dfrac{4}{4n+m}\right)</span>，从而 <span class="tex-math">\theta</span> 的 <span class="tex-math">1-\alpha</span> 置信区间为 <span class="tex-math tex-display">\hat\theta\mp u_{\alpha/2}\sqrt{\frac{4}{4n+m}}.</span></p>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>装配一个部件可以采用不同的方法. 现在关心的是哪一种方法的效率更高. 从使用两种装配方法装配的部件中各独立随机的抽取 <span class="tex-math">12</span> 件，记录它们的装配时间（单位：分钟），得到</p>
<blockquote>
<p>甲方法：<span class="tex-math">30\ \ 34\ \ 34\ \ 35\ \ 34\ \ 28\ \ 34\ \ 26\ \ 31\ \ 31\ \ 38\ \ 26</span><br />
乙方法：<span class="tex-math">26\ \ 32\ \ 22\ \ 26\ \ 31\ \ 28\ \ 30\ \ 22\ \ 31\ \ 26\ \ 32\ \ 29</span></p>
</blockquote>
<p>若假设两种装配方法的装配时间均服从正态分布，则</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>两种装配方法装配时间的方差有无显著差异？<span class="tex-math">(\alpha=0.05)</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>两种装配方法的平均装配时间有无显著差异？<span class="tex-math">(\alpha=0.05)</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> (1) 考虑假设：<span class="tex-math">H_0:\sigma_1^2=\sigma_2^2\leftrightarrow H_1:\sigma_1^2\ne\sigma_2^2</span>，则使用 <span class="tex-math">F</span> 检验，易知 <span class="tex-math tex-display">F_{0.975}(11,11)=\frac{1}{F_{0.025}(11,11)}&lt;F=S_1^2/S_2^2=14.02/12.63=1.11&lt;F_{0.025}(11,11)</span> 因此不能拒绝 <span class="tex-math">H_0</span>，可以认为两种方法装配时间的方差没有差异.</p>
<p>(2) 考虑假设 <span class="tex-math">H_0:\mu_1=\mu_2\leftrightarrow H_1:\mu_1\ne\mu_2</span>，由题设和 (1) 中的结论知应使用两样本 <span class="tex-math">t</span> 检验. 易知检验统计量值为 <span class="tex-math">2.5722&gt;t_{0.025}(22)</span>，因此拒绝零假设，认为两种方法的平均装配时间有差异.</p>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>袋中有 <span class="tex-math">8</span> 个球，其中红球数未知. 在其中任取 <span class="tex-math">3</span> 个，记录红球的个数 <span class="tex-math">X</span>，然后放回再任取 <span class="tex-math">3</span> 个，记录红球个数，然后放回. 如此反复进行了 <span class="tex-math">112</span> 次，得到结果如下：</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">X</span></td>
<td style="text-align: center;"><span class="tex-math">0</span></td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">2</span></td>
<td style="text-align: center;"><span class="tex-math">3</span></td>
</tr>
<tr>
<td style="text-align: center;">次数</td>
<td style="text-align: center;"><span class="tex-math">1</span></td>
<td style="text-align: center;"><span class="tex-math">31</span></td>
<td style="text-align: center;"><span class="tex-math">55</span></td>
<td style="text-align: center;"><span class="tex-math">25</span></td>
</tr>
</tbody>
</table>
</div>
<p>试在 <span class="tex-math">\alpha=0.05</span> 水平下检验假设 <span class="tex-math">H_0</span>：红球的个数为 <span class="tex-math">5</span>.</p>
<p><strong>【解答】</strong> 在假设 <span class="tex-math">H_0</span> 下，理论分布为 <span class="tex-math tex-display">P(X=i)=\frac{C_5^iC_3^{3-i}}{C_8^3},\quad i=0,1,2,3</span> 即 <span class="tex-math">P(X=0)=1/56</span>，<span class="tex-math">P(X=1)=15/56</span>，<span class="tex-math">P(X=2)=30/56</span>，<span class="tex-math">P(X=3)=10/56</span>. 从而由拟合优度检验方法 <span class="tex-math tex-display">T=\sum\frac{(O-E)^2}{E}=2.2&lt;\chi^2_{0.05}(3)</span> 因此不能拒绝零假设.</p>
</div>
