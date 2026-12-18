---
title: "2006 年春季学期概率论与数理统计期末试卷及参考解答"
---

# 2006 年春季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2006-spring-final) / [答案](/math/probability-and-statistics/2006-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2006-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2006-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2006-spring-final/2006-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（考期：2006 年 7 月 3 日，闭卷，可用计算器）</p>
</div>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>在空战中甲机先向乙机开火，击落乙机的概率为 0.2；若乙机未被击落，就进行还击，击落甲机的概率为 0.3；若甲机未被击落，则再进攻乙机，击落乙机的概率为 0.4。试求在这三回合中：</p>
<p>（1）乙机被击落的概率是多少？</p>
<p>（2）若乙机被击落，则它在第一回合中被击落的概率是多少？</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">0.2+0.8\times0.7\times0.4=0.424</span>；</p>
<p>（2）<span class="tex-math">0.2/0.424=0.472</span>。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>设 <span class="tex-math">X_1\sim\begin{pmatrix}-1, &amp; 0, &amp; 1\\ 0.25, &amp; 0.5, &amp; 0.25\end{pmatrix}</span>，<span class="tex-math">X_2\sim\begin{pmatrix}0, &amp; 1\\ 0.5, &amp; 0.5\end{pmatrix}</span>，且 <span class="tex-math">P\{X_1X_2=0\}=1</span>。试求：</p>
<p>（1）试求 <span class="tex-math">(X_1,X_2)</span> 的分布；</p>
<p>（2）<span class="tex-math">X_1</span> 与 <span class="tex-math">X_2</span> 是否独立？为什么？</p>
<p>（3）<span class="tex-math">X_1</span> 与 <span class="tex-math">X_2</span> 是否不相关？为什么？</p>
<p><strong>【解答】</strong> （1）略；（2）不独立；（3）不相关。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 相互独立，都服从指数分布，参数分别为 <span class="tex-math">\lambda</span> 与 <span class="tex-math">\mu</span>（<span class="tex-math">\lambda\neq\mu</span>），试求 <span class="tex-math">Z</span> 的概率密度 <span class="tex-math">f_Z(z)</span>，其中：（1）<span class="tex-math">Z=X+Y</span>；（2）<span class="tex-math">Z=X-Y</span>。</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">f_Z(z)=\dfrac{\lambda\mu}{\lambda-\mu}\left(\mathrm{e}^{-\mu z}-\mathrm{e}^{-\lambda z}\right),\ z\geq 0</span>；</p>
<p>（2）<span class="tex-math">f_Z(z)=\begin{cases}\dfrac{\lambda\mu}{\lambda+\mu}\mathrm{e}^{-\lambda z}, &amp; z\geq 0,\\[2ex] \dfrac{\lambda\mu}{\lambda+\mu}\mathrm{e}^{\mu z}, &amp; z&lt;0.\end{cases}</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>设样本 <span class="tex-math">X_1,\cdots,X_n</span> 抽自总体 <span class="tex-math">X</span>，<span class="tex-math">X</span> 服从 <span class="tex-math">(\theta,\theta+1)</span> 上的均匀分布：</p>
<p>（1）试求 <span class="tex-math">\theta</span> 的矩估计 <span class="tex-math">\hat\theta</span> 和极大似然估计 <span class="tex-math">\theta^*</span>；</p>
<p>（2）证明 <span class="tex-math">\hat\theta_1=\bar X-\dfrac12</span> 与 <span class="tex-math">\hat\theta_2=X_{(n)}-\dfrac{n}{n+1}</span> 均为 <span class="tex-math">\theta</span> 的无偏估计；</p>
<p>（3）<span class="tex-math">\hat\theta_1</span> 和 <span class="tex-math">\hat\theta_2</span> 哪个更有效？</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">\hat\theta=\bar X-\dfrac12</span>，<span class="tex-math">\theta^*\in\left[X_{(n)}-1,\,X_{(1)}\right]</span>；</p>
<p>（2）略；</p>
<p>（3）<span class="tex-math">\operatorname{Var}(\hat\theta_1)=\dfrac{1}{12n}</span>，<span class="tex-math">\operatorname{Var}(\hat\theta_2)=\dfrac{n}{(n+1)^2(n+2)}</span>，<span class="tex-math">n\leq 7</span>，<span class="tex-math">\hat\theta_1</span> 有效；<span class="tex-math">n\geq 8</span>，<span class="tex-math">\hat\theta_2</span> 有效。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>设样本 <span class="tex-math">X_1,\cdots,X_n</span> 抽自正态总体 <span class="tex-math">N(\mu,\sigma^2)</span>，问在下列三个统计量中： <span class="tex-math tex-display">S_1^2=\frac{1}{n-1}\sum_{1}^{n}(X_i-\bar X)^2,\quad
S_2^2=\frac{1}{n}\sum_{1}^{n}(X_i-\bar X)^2,\quad
S_3^2=\frac{1}{n+1}\sum_{1}^{n}(X_i-\bar X)^2</span> 谁是 <span class="tex-math">\sigma^2</span> 的无偏估计？谁对 <span class="tex-math">\sigma^2</span> 的均方误差 <span class="tex-math">E\left(S_i^2-\sigma^2\right)^2</span> 最小？请证明你的结论。</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">S_1^2=\dfrac{1}{n-1}\sum_{1}^{n}(X_i-\bar X)^2</span> 为无偏估计量；（2）均方误差排序 <span class="tex-math">S_3^2&lt;S_2^2&lt;S_1^2</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>某校组织学生参加英文词汇训练，并在年初与年底（即训练前与训后）各举行一次阅读考试，以考察训练的效果。现随机抽取 10 名同学，将其年初与年底的考试成绩记录如下：</p>
<p>（1）假定两次考分之差服从正态分布，试由此判断词汇训练是否有显著效果？（在 <span class="tex-math">\alpha=0.05</span> 的水平下检验）</p>
<p>（2）若上述两组数据并非抽自相同的 10 名同学，而是分别从两次考分中各随机抽取 10 人，并假定两次考分分别服从正态分布（二总体独立），方差未知但相等，试据以判断词汇训练是否有显著效果？（在 <span class="tex-math">\alpha=0.05</span> 的水平下检验）</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">学生</th>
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
<td style="text-align: center;">年初成绩</td>
<td style="text-align: center;">64</td>
<td style="text-align: center;">43</td>
<td style="text-align: center;">84</td>
<td style="text-align: center;">72</td>
<td style="text-align: center;">52</td>
<td style="text-align: center;">93</td>
<td style="text-align: center;">77</td>
<td style="text-align: center;">58</td>
<td style="text-align: center;">69</td>
<td style="text-align: center;">91</td>
</tr>
<tr>
<td style="text-align: center;">年底成绩</td>
<td style="text-align: center;">72</td>
<td style="text-align: center;">50</td>
<td style="text-align: center;">86</td>
<td style="text-align: center;">80</td>
<td style="text-align: center;">50</td>
<td style="text-align: center;">90</td>
<td style="text-align: center;">78</td>
<td style="text-align: center;">57</td>
<td style="text-align: center;">72</td>
<td style="text-align: center;">95</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> （1）成对数据检验，拒绝原假设；（2）两样本 <span class="tex-math">t</span> 检验，无法拒绝原假设。</p>
</dd>
</dl>
</div>
