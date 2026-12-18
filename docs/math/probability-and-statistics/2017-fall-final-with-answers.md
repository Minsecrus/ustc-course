---
title: "2017 年秋季学期概率论与数理统计（B）期末试卷及参考解答"
---

# 2017 年秋季学期概率论与数理统计（B）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2017-fall-final) / [答案](/math/probability-and-statistics/2017-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2017-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2017-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2017-fall-final/2017-fall-final.tex)

</div>

## 一、（30 分，每小题 3 分）填空题或单选题，答案可以直接写在试卷上。

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设随机事件 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 相互独立，<span class="tex-math">A</span> 和 <span class="tex-math">C</span> 相互独立，且 <span class="tex-math">B</span> 和 <span class="tex-math">C</span> 互斥。若 <span class="tex-math">\mathrm{P}(A)=\mathrm{P}(B)=1/2</span>，<span class="tex-math">\mathrm{P}(AC\,|\,AB\cup C)=1/4</span>，则 <span class="tex-math">\mathrm{P}(C)=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac14</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>一只蚂蚁从等边三角形 <span class="tex-math">\triangle ABC</span> 的顶点 <span class="tex-math">A</span> 出发开始沿着边爬行，设它每次爬行到一个顶点后，会休憩片刻再随机选择一条边继续爬行，则第 <span class="tex-math">n</span> 次爬行是往 <span class="tex-math">A</span> 爬的概率为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac13\Bigl[1-\Bigl(-\dfrac12\Bigr)^{n-1}\Bigr]</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设连续型随机变量 <span class="tex-math">X</span> 的密度函数 <span class="tex-math">f(x)</span> 满足 <span class="tex-math">f(1+x)=f(1-x)</span>，且 <span class="tex-math">\int_0^2 f(x)\,\mathrm{d}x=0.4</span>，则 <span class="tex-math">\mathrm{P}(X&lt;0)=</span>（）</p>
<p>(A) <span class="tex-math">0.2</span>(B) <span class="tex-math">0.3</span>(C) <span class="tex-math">0.4</span>(D) <span class="tex-math">0.5</span></p>
<p><strong>【解答】</strong> B。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 的分布函数为 <span class="tex-math">F(x)=0.5\Phi(x)+0.5\Phi\bigl(\frac{x-4}{2}\bigr)</span>，其中 <span class="tex-math">\Phi(x)</span> 为标准正态分布函数，则 <span class="tex-math">X</span> 的数学期望 <span class="tex-math">\mathrm{E}X=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">2</span>。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 相互独立，<span class="tex-math">X</span> 的概率分布为 <span class="tex-math">\mathrm{P}(X=1)=\mathrm{P}(X=-1)=1/2</span>，<span class="tex-math">Y</span> 服从参数为 <span class="tex-math">\lambda&gt;0</span> 的 Poisson 分布。若记 <span class="tex-math">Z=XY</span>，则 <span class="tex-math">\mathrm{Cov}(X,Z)=</span><span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\lambda</span>。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设将 <span class="tex-math">1</span> 米长的木棒随机截成两段，其中一段的长度记为 <span class="tex-math">X</span>，另一段长度的 <span class="tex-math">1/3</span> 记为 <span class="tex-math">Y</span>，则 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 的相关系数为（）</p>
<p>(A) <span class="tex-math">1</span>(B) <span class="tex-math">-1</span>(C) <span class="tex-math">-1/3</span>(D) <span class="tex-math">1/3</span></p>
<p><strong>【解答】</strong> B。</p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,X_2,\cdots,X_9</span> 是来自总体 <span class="tex-math">X\sim N(0,1)</span> 的一组简单随机样本，则下列统计量中服从 <span class="tex-math">F</span> 分布的是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">\dfrac{X_1^2+X_2^2+X_3^2}{X_4^2+X_5^2+\cdots+X_9^2}</span></td>
<td style="text-align: left;">(B) <span class="tex-math">\dfrac{X_1^2+X_2^2+X_3^2+X_4^2+X_5^2}{X_5^2+X_6^2+X_7^2+X_8^2+X_9^2}</span></td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">\dfrac{X_1^2+X_2^2+X_3^2}{2(X_4^2+X_5^2+\cdots+X_9^2)}</span></td>
<td style="text-align: left;">(D) <span class="tex-math">\dfrac{2(X_1^2+X_2^2+X_3^2)}{X_4^2+X_5^2+\cdots+X_9^2}</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D。</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 是来自总体 <span class="tex-math">X</span> 的一组简单随机样本，以 <span class="tex-math">\overline{X}</span> 和 <span class="tex-math">S^2</span> 分别表示样本均值和样本方差。若记 <span class="tex-math">\mathrm{Var}(X)=\sigma^2</span>，则（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(A) <span class="tex-math">S</span> 是 <span class="tex-math">\sigma</span> 的无偏估计量</td>
<td style="text-align: left;">(B) <span class="tex-math">S</span> 是 <span class="tex-math">\sigma</span> 的极大似然估计量</td>
</tr>
<tr>
<td style="text-align: left;">(C) <span class="tex-math">S</span> 与 <span class="tex-math">\overline{X}</span> 相互独立</td>
<td style="text-align: left;">(D) 以上均不对</td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> C。</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>设来自总体 <span class="tex-math">X\sim N(\mu,0.9^2)</span> 一组容量为 <span class="tex-math">9</span> 的简单随机样本，其样本均值 <span class="tex-math">\overline{X}=5</span>，则未知参数 <span class="tex-math">\mu</span> 的置信度为 <span class="tex-math">0.95</span> 的置信区间为<span class="blank"></span>（保留到小数点后三位）。</p>
<p><strong>【解答】</strong> <span class="tex-math">[4.412,\,5.588]</span>。</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 是来自正态总体 <span class="tex-math">N(\mu,\sigma^2)</span> 的一组简单随机样本，据此样本做假设检验 <span class="tex-math">H_0:\mu=\mu_0\leftrightarrow H_1:\mu\neq\mu_0</span>，其中 <span class="tex-math">\mu_0</span> 是给定的已知常数，则（）</p>
<p>(A) 如果在检验水平 <span class="tex-math">\alpha=0.05</span> 下接受 <span class="tex-math">H_0</span>，那么在检验水平 <span class="tex-math">\alpha=0.01</span> 下必接受 <span class="tex-math">H_0</span></p>
<p>(B) 如果在检验水平 <span class="tex-math">\alpha=0.05</span> 下拒绝 <span class="tex-math">H_0</span>，那么在检验水平 <span class="tex-math">\alpha=0.01</span> 下必接受 <span class="tex-math">H_0</span></p>
<p>(C) 如果在检验水平 <span class="tex-math">\alpha=0.05</span> 下接受 <span class="tex-math">H_0</span>，那么在检验水平 <span class="tex-math">\alpha=0.01</span> 下必拒绝 <span class="tex-math">H_0</span></p>
<p>(D) 如果在检验水平 <span class="tex-math">\alpha=0.05</span> 下拒绝 <span class="tex-math">H_0</span>，那么在检验水平 <span class="tex-math">\alpha=0.01</span> 下必拒绝 <span class="tex-math">H_0</span></p>
<p><strong>【解答】</strong> A。</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>二、</span></dt>
<dd>
<p>（16 分）设二维随机向量 <span class="tex-math">(X,Y)</span> 的联合密度函数为 <span class="tex-math tex-display">f(x,y)=C\mathrm{e}^{-2x^2+2xy-y^2},\qquad -\infty&lt;x,y&lt;\infty.</span> （1）求常数 <span class="tex-math">C</span> 的值；</p>
<p>（2）在 <span class="tex-math">X=x</span> 的条件下，求 <span class="tex-math">Y</span> 的条件密度 <span class="tex-math">f_{Y|X}(y|x)</span>。</p>
<p><strong>【解答】</strong> （1）（8 分）由 <span class="tex-math tex-display">\int_{-\infty}^{\infty}\!\int_{-\infty}^{\infty}\mathrm{e}^{-2x^2+2xy-y^2}\,\mathrm{d}x\,\mathrm{d}y=\int_{-\infty}^{\infty}\mathrm{e}^{-x^2}\,\mathrm{d}x\int_{-\infty}^{\infty}\mathrm{e}^{-(x-y)^2}\,\mathrm{d}y=\pi</span> 可知 <span class="tex-math">C=\dfrac{1}{\pi}</span>；</p>
<p>（2）（8 分）由于 <span class="tex-math">X</span> 的边缘密度函数为 <span class="tex-math tex-display">f_X(x)=\int_{-\infty}^{\infty}f(x,y)\,\mathrm{d}y=\frac{1}{\sqrt{\pi}}\mathrm{e}^{-x^2},</span> 从而， <span class="tex-math tex-display">f_{Y|X}(y|x)=\frac{f(x,y)}{f_X(x)}=\frac{1}{\sqrt{\pi}}\mathrm{e}^{-(x-y)^2},\qquad -\infty&lt;y&lt;\infty.</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（16 分）设二维随机向量 <span class="tex-math">(X,Y)</span> 服从二元正态分布 <span class="tex-math">N(\mu_1,\mu_2;\sigma_1^2,\sigma_2^2;\rho)</span>，其中 <span class="tex-math">\mu_1=\mu_2=1</span>，<span class="tex-math">\sigma_1^2=\sigma_2^2=0.5</span>，<span class="tex-math">\rho=0.5</span>。记 <span class="tex-math tex-display">Z=|X-Y|,\qquad U=\max(X,Y),\qquad V=\min(X,Y).</span> （1）求 <span class="tex-math">Z</span> 的密度函数 <span class="tex-math">f_Z(z)</span>；</p>
<p>（2）求数学期望 <span class="tex-math">\mathrm{E}(U+V)</span>；</p>
<p>（3）分别求数学期望 <span class="tex-math">\mathrm{E}U</span> 和 <span class="tex-math">\mathrm{E}V</span>。</p>
<p><strong>【解答】</strong> （1）（6 分）由 <span class="tex-math">\mathrm{E}(X-Y)=0</span>， <span class="tex-math tex-display">\begin{aligned}
\mathrm{Var}(X-Y)&amp;=\mathrm{Var}(X)+\mathrm{Var}(Y)-2\mathrm{Cov}(X,Y)\\
&amp;=0.5+0.5-2\times0.25=0.5,
\end{aligned}</span> 及二元正态分布的性质可知 <span class="tex-math">X-Y\sim N(0,0.5)</span>，从而 <span class="tex-math">Z=|X-Y|</span> 的密度函数为 <span class="tex-math tex-display">f_Z(z)=\frac{2}{\sqrt{\pi}}\mathrm{e}^{-z^2},\qquad z&gt;0.</span></p>
<p>（2）（4 分）易知，<span class="tex-math">\mathrm{E}(U+V)=\mathrm{E}(X+Y)=2</span>。</p>
<p>（3）（6 分）由 <span class="tex-math">\mathrm{E}U-\mathrm{E}V=\mathrm{E}Z=\frac{1}{\sqrt{\pi}}</span>，可知 <span class="tex-math">\mathrm{E}U=1+\frac{1}{2\sqrt{\pi}}</span>，<span class="tex-math">\mathrm{E}V=1-\frac{1}{2\sqrt{\pi}}</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（18 分）设总体 <span class="tex-math">X</span> 的密度函数为 <span class="tex-math tex-display">f(x)=\frac{2x}{a^2},\qquad 0\leq x\leq a,</span> 其中 <span class="tex-math">a&gt;0</span> 为未知参数，而 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 是来自该总体的一组简单随机样本。</p>
<p>（1）求 <span class="tex-math">a</span> 的矩估计量 <span class="tex-math">\hat a_1</span> 和极大似然估计量 <span class="tex-math">\hat a_2</span>；</p>
<p>（2）求 <span class="tex-math">p=\mathrm{P}(0&lt;X&lt;\sqrt{a})</span> 的极大似然估计量 <span class="tex-math">\hat p</span>；</p>
<p>（3）问 <span class="tex-math">\hat a_1</span> 和 <span class="tex-math">\hat a_2</span> 是否为无偏估计？若是，请证明你的结论；若不是，请修正之。</p>
<p><strong>【解答】</strong> （1）（6 分）矩估计量 <span class="tex-math">\hat a_1=\frac32\overline{X}</span>，极大似然估计量 <span class="tex-math">\hat a_2=X_{(n)}</span>；</p>
<p>（2）（4 分）由 <span class="tex-math">p=\frac1a</span> 知其极大似然估计量为 <span class="tex-math">\hat p=1/X_{(n)}</span>；</p>
<p>（3）（8 分）矩估计 <span class="tex-math">\hat a_1</span> 是无偏的，因 <span class="tex-math">\mathrm{E}(\hat a_1)=\frac32\mathrm{E}(\overline{X})=\frac32\mathrm{E}(X)=a</span>；而由 <span class="tex-math">X_{(n)}</span> 的密度函数为 <span class="tex-math tex-display">h(x)=n[F(x)]^{n-1}f(x)=\frac{2n}{a^{2n}}x^{2n-1},\qquad 0&lt;x&lt;a,</span> 知 <span class="tex-math">\mathrm{E}(\hat a_2)=\frac{2n}{2n+1}a</span>。故 <span class="tex-math">\hat a_2</span> 不是无偏估计，可修正为 <span class="tex-math">\hat a_2^*=\frac{2n+1}{2n}X_{(n)}</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（10 分）为了检验某种体育锻炼对减肥的效果，随机抽取了 <span class="tex-math">10</span> 名减肥者进行测试。在进行体育锻炼前后这些减肥者的体重（单位：千克）数据列表如下，问该体育锻炼方法对降低体重是否具有显著性（设人的体重服从正态分布，取显著性水平 <span class="tex-math">\alpha=0.05</span>）？</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">锻炼前体重</th>
<th style="text-align: center;">70</th>
<th style="text-align: center;">65</th>
<th style="text-align: center;">67</th>
<th style="text-align: center;">58</th>
<th style="text-align: center;">69</th>
<th style="text-align: center;">72</th>
<th style="text-align: center;">74</th>
<th style="text-align: center;">61</th>
<th style="text-align: center;">63</th>
<th style="text-align: center;">67</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">锻炼后体重</td>
<td style="text-align: center;">68</td>
<td style="text-align: center;">60</td>
<td style="text-align: center;">68</td>
<td style="text-align: center;">58</td>
<td style="text-align: center;">67</td>
<td style="text-align: center;">70</td>
<td style="text-align: center;">70</td>
<td style="text-align: center;">60</td>
<td style="text-align: center;">60</td>
<td style="text-align: center;">65</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> （10 分）成对数据。首先可算得相减之后，有 <span class="tex-math">\overline{X}=2</span>，<span class="tex-math">S^2=28/9</span>。故由 <span class="tex-math tex-display">t=\frac{\sqrt{n}\,\overline{X}}{S}=3.59&gt;t_9(0.05)=1.833,</span> 可拒绝原假设（<span class="tex-math">H_0</span>：锻炼前后体重无显著变化），即认为该体育锻炼方法对降低体重具有显著性。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（10 分）上海证券综合指数简称“上证指数”，反映了上海证券交易所上市股票价格的变动情况。自上证指数诞生的二十七年（1991 年 1 月至 2017 年 12 月）以来，所有月份上涨或下跌的情况如下：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">月份</th>
<th style="text-align: center;">一</th>
<th style="text-align: center;">二</th>
<th style="text-align: center;">三</th>
<th style="text-align: center;">四</th>
<th style="text-align: center;">五</th>
<th style="text-align: center;">六</th>
<th style="text-align: center;">七</th>
<th style="text-align: center;">八</th>
<th style="text-align: center;">九</th>
<th style="text-align: center;">十</th>
<th style="text-align: center;">十一</th>
<th style="text-align: center;">十二</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">上涨月数</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">21</td>
<td style="text-align: center;">16</td>
<td style="text-align: center;">15</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">13</td>
<td style="text-align: center;">15</td>
<td style="text-align: center;">11</td>
<td style="text-align: center;">13</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">13</td>
</tr>
<tr>
<td style="text-align: center;">下跌月数</td>
<td style="text-align: center;">13</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">11</td>
<td style="text-align: center;">12</td>
<td style="text-align: center;">13</td>
<td style="text-align: center;">13</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">12</td>
<td style="text-align: center;">16</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">14</td>
</tr>
</tbody>
</table>
</div>
<p>结合你所学的知识，我们能否认为上证指数的涨跌与月份有关？</p>
<p><strong>【解答】</strong> （10 分）列联表齐一性检验。两行的和分别为 <span class="tex-math">177</span> 和 <span class="tex-math">147</span>，每列之和均为 <span class="tex-math">27</span>。由此可算得 <span class="tex-math">\chi^2</span> 统计量的值为 <span class="tex-math">11.394&lt;\chi^2_{11}(0.05)=19.675</span>，故可认为“无充分证据表明上证指数的涨跌与月份有关”或“上证指数的涨跌与月份无关”。</p>
</dd>
</dl>
</div>

## 附录：上分位数表

<div class="exam-body" v-pre>
<p><span class="tex-math">u_{0.025}=1.96</span>，<span class="tex-math">u_{0.05}=1.645</span>；</p>
<p><span class="tex-math">t_8(0.025)=2.306</span>，<span class="tex-math">t_8(0.05)=1.86</span>，<span class="tex-math">t_9(0.025)=2.262</span>，<span class="tex-math">t_9(0.05)=1.833</span>；</p>
<p><span class="tex-math">\chi^2_{11}(0.05)=19.675</span>。</p>
</div>
