---
title: "2007 年春季学期概率论与数理统计期末试卷及参考解答"
---

# 2007 年春季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2007-spring-final) / [答案](/math/probability-and-statistics/2007-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2007-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（72 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2007-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2007-spring-final/2007-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（考期：2007 年 7 月 13 日，闭卷，可用计算器）</p>
</div>
</div>

## 一、（18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>举例说明：一般而言，<span class="tex-math">P(B\mid A)+P(B\mid\overline{A})=1</span> 和 <span class="tex-math">P(B\mid A)+P(\overline{B}\mid\overline{A})=1</span> 不成立；</p>
<p><strong>【解答】</strong> 例如取：<span class="tex-math">\Omega=\{1,2,3,4,5,6\}</span>，<span class="tex-math">A=\{1,3,5\}</span>，<span class="tex-math">B=\{3,5\}</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>举例说明：随机变量 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 不独立，但 <span class="tex-math">X^2</span> 和 <span class="tex-math">Y^2</span> 独立；</p>
<p><strong>【解答】</strong> 如：<span class="tex-math">P\{X=-1\}=1-p</span>，<span class="tex-math">P\{X=1\}=p</span>，<span class="tex-math">0&lt;p&lt;1</span>，<span class="tex-math">Y</span> 为任意随机变量；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>设 <span class="tex-math">A_1,A_2,A_3,A_4</span> 相互独立，且 <span class="tex-math">P(A_i)=\frac13\ (i=1,2,3,4)</span>，则 <span class="tex-math tex-display">P\Bigl(\bigcup_{i=1}^{4}A_i\Bigr)=\text{（\qquad\qquad）；}</span></p>
<p><strong>【解答】</strong> <span class="tex-math">P\Bigl(\bigcup\limits_{i=1}^{4}A_i\Bigr)=1-P\Bigl(\bigcap\limits_{i=1}^{4}\overline{A_i}\Bigr)=1-(2/3)^4=65/81</span>；</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 独立，且 <span class="tex-math">E(X)=E(Y)=0</span>，<span class="tex-math">\mathrm{Var}(X)=\mathrm{Var}(Y)=1</span>。若命 <span class="tex-math">W=X-Y</span>，则 <span class="tex-math">Y</span> 与 <span class="tex-math">W</span> 的相关系数是（）；</p>
<p><strong>【解答】</strong> <span class="tex-math">-1/2</span>；</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>判断正误：设 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 都是正态随机变量，则 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 的联合分布由 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 的边缘分布唯一确定（）；</p>
<p><strong>【解答】</strong> 误；</p>
</dd>
<dt><span>（6）</span></dt>
<dd>
<p>判断正误：在假设检验中，我们要检验两个正态总体均值差 <span class="tex-math">\mu_1-\mu_2=\delta</span> 是否为零，则 <span class="tex-math">\overline{X}-\overline{Y}-\delta</span> 是统计量（）。</p>
<p><strong>【解答】</strong> 误。</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>有 100 个零件，其中 90 个为一等品，10 个为二等品。从中随机取出 2 个，安装在一台设备上。若 2 个零件中恰有 <span class="tex-math">k</span> 个二等品 <span class="tex-math">(k=0,1,2)</span>，则该设备的使用寿命服从参数为 <span class="tex-math">\lambda=k+1</span> 的指数分布。若已知该设备寿命超过 1，试求安装的 2 个零件均为一等品的概率。</p>
<p><strong>【解答】</strong> <span class="tex-math">89e^2/(89e^2+20e+1)</span>。</p>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>设 r.v. <span class="tex-math">X\sim f(x)=6x(1-x)</span>，<span class="tex-math">(0\le x\le 1)</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>验证 <span class="tex-math">f(x)</span> 是概率密度函数并画出其图形；</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\int_0^1 6x(1-x)\,dx=1</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求出 <span class="tex-math">X</span> 的概率分布函数；</p>
<p><strong>【解答】</strong> <span class="tex-math">F(x)=\begin{cases}1, &amp; x&gt;1,\\ 3x^2-2x^3, &amp; 0\le x\le 1,\\ 0, &amp; x&lt;0;\end{cases}</span></p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>确定满足 <span class="tex-math">P(X&lt;b)=P(X&gt;3b/2)</span> 的数 <span class="tex-math">b</span>，<span class="tex-math">(0&lt;b&lt;1)</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">b=2/5</span>；</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>计算 <span class="tex-math">P\bigl\{X\le \frac12 \bigm| \frac13&lt;X&lt;\frac23\bigr\}</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">1/2</span>。</p>
</dd>
</dl>
</div>

## 四、（7 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">(X,Y)</span> 服从 <span class="tex-math">D=\{(x,y)\mid -1\le x\le 1,\ 0\le y\le 1\}</span> 上的均匀分布，试求 <span class="tex-math">Z=\dfrac{Y}{3X}</span> 的概率密度函数 <span class="tex-math">f_Z(z)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">f_Z(z)=\begin{cases}1/(12z^2), &amp; |z|&gt;1/3,\\ 3/4, &amp; |z|\le 1/3.\end{cases}</span></p>
</div>

## 五、（30 分）

<div class="exam-body" v-pre>
<p>设样本 <span class="tex-math">(X_1,X_2,\cdots,X_n)</span> 抽自总体 <span class="tex-math">X</span>，<span class="tex-math">X</span> 服从三点分布： <span class="tex-math tex-display">P(X=-1)=p,\quad P(X=0)=1-3p,\quad P(X=1)=2p.</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试分别用样本一阶和二阶原点矩来估计未知参数 <span class="tex-math">p</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\hat p_1=\overline{X}</span>，<span class="tex-math">\hat p_2=(1/3)\overline{X^2}</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>证明这两个估计都是无偏估计；</p>
<p><strong>【解答】</strong> <span class="tex-math">E(\hat p_1)=E(\hat p_2)=p</span>；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>问这两个无偏估计，哪个更有效（即哪个方差更小）？</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm{Var}(\hat p_1)=\dfrac{p(3-p)}{n}</span>，<span class="tex-math">\mathrm{Var}(\hat p_2)=\dfrac{p(\frac13-p)}{n}</span>，<span class="tex-math">(0&lt;p&lt;1/3)</span>，故 <span class="tex-math">\hat p_2</span> 更有效。</p>
</dd>
</dl>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<p>为了解甲、乙二企业职工工资水平，分别从二企业各随机抽取若干名职工调查，得如下数据（单位：元）：</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: left;">甲企业：</td>
<td style="text-align: left;">750，1060，750，1820，1140，1050，1000</td>
</tr>
<tr>
<td style="text-align: left;">乙企业：</td>
<td style="text-align: left;">1000，1900，900，1800，1200，1700，1950，1200</td>
</tr>
</tbody>
</table>
</div>
<p>设二企业职工工资分别服从正态分布 <span class="tex-math">N(\mu_1,\sigma^2)</span> 和 <span class="tex-math">N(\mu_2,\sigma^2)</span>，二总体独立且均值、方差皆未知。试根据以上数据判断：甲企业职工平均工资是否低于乙企业职工平均工资？（分别在 <span class="tex-math">\alpha=0.05</span> 和 <span class="tex-math">\alpha=0.01</span> 两种水平下检验）</p>
<p><strong>【解答】</strong> <span class="tex-math">H_0:\mu_1\ge\mu_2 \Leftrightarrow H_1:\mu_1&lt;\mu_2</span>，算得：<span class="tex-math">\bar x\approx 1081.43</span>，<span class="tex-math">\bar y=1456.25</span>，<span class="tex-math">S_T\approx 396.5111</span>，代入计算统计量值得： <span class="tex-math tex-display">\begin{gather*}
\frac{\bar x-\bar y}{S_T\sqrt{\frac{1}{n_1}+\frac{1}{n_2}}}\approx -1.8265&lt;-1.7709=-t_{0.05}(13)\text{，拒绝 }H_0\text{；}\\
\frac{\bar x-\bar y}{S_T\sqrt{\frac{1}{n_1}+\frac{1}{n_2}}}\approx -1.8265&gt;-2.6503=-t_{0.01}(13)\text{，无法拒绝 }H_0\text{。}
\end{gather*}</span></p>
<p>（参考数据：<span class="tex-math">t</span> 分布上侧分位点 <span class="tex-math">t_\alpha(n)</span>）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">\alpha</span> / <span class="tex-math">n</span></th>
<th style="text-align: center;">13</th>
<th style="text-align: center;">14</th>
<th style="text-align: center;">15</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0.005</td>
<td style="text-align: center;">3.0123</td>
<td style="text-align: center;">2.9769</td>
<td style="text-align: center;">2.9467</td>
</tr>
<tr>
<td style="text-align: center;">0.01</td>
<td style="text-align: center;">2.6503</td>
<td style="text-align: center;">2.6245</td>
<td style="text-align: center;">2.6025</td>
</tr>
<tr>
<td style="text-align: center;">0.025</td>
<td style="text-align: center;">2.1604</td>
<td style="text-align: center;">2.1448</td>
<td style="text-align: center;">2.1315</td>
</tr>
<tr>
<td style="text-align: center;">0.05</td>
<td style="text-align: center;">1.7709</td>
<td style="text-align: center;">1.7613</td>
<td style="text-align: center;">1.7531</td>
</tr>
</tbody>
</table>
</div>
</div>
