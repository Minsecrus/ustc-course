---
title: "2006 年秋季学期概率论与数理统计期末试卷及参考解答"
---

# 2006 年秋季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2006-fall-final) / [答案](/math/probability-and-statistics/2006-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2006-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2006-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2006-fall-final/2006-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>有 12 个新的乒乓球，每次比赛时取出 3 个，用完之后再放回去。</p>
<p>（1）设第二次比赛时取到 <span class="tex-math">X</span> 个新球，试求 <span class="tex-math">X</span> 的分布律；</p>
<p>（2）若第三次比赛时取到 3 个新球，问第二次比赛时取出的 3 个球都是新球的概率是多少？</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">P(X=k)=\dfrac{\binom{9}{k}\binom{3}{3-k}}{\binom{12}{3}}</span>，<span class="tex-math">k=0,1,2,3</span>。</p>
<p>（2）Bayes formula <span class="tex-math">=0.23</span>。</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 独立，都服从指数分布，参数分别为 <span class="tex-math">\lambda</span> 与 <span class="tex-math">\mu</span>（<span class="tex-math">\lambda\ne\mu</span>），试求 <span class="tex-math">Z=X+Y</span> 的分布密度 <span class="tex-math">f_Z(z)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">f_Z(z)=\dfrac{\lambda\mu}{\lambda-\mu}\left(e^{-\mu z}-e^{-\lambda z}\right)</span>，<span class="tex-math">z&gt;0</span>。</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>设 <span class="tex-math">Y</span> 服从参数为 <span class="tex-math">\mu</span> 与 <span class="tex-math">\sigma^2</span> 的对数正态分布（即 <span class="tex-math">Y</span> 满足：<span class="tex-math">\ln Y\sim N(\mu,\sigma^2)</span>），试求 <span class="tex-math">Y</span> 的分布密度 <span class="tex-math">f_Y(y)</span> 及 <span class="tex-math">E(Y)</span> 与 <span class="tex-math">\operatorname{Var}(Y)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">f_Y(y)=\dfrac{1}{\sqrt{2\pi}\,\sigma y}\,e^{-\frac{(\ln y-\mu)^2}{2\sigma^2}}</span>，<span class="tex-math">y&gt;0</span>； <span class="tex-math">E(Y)=e^{\mu+\frac{\sigma^2}{2}}</span>； <span class="tex-math">\operatorname{Var}(Y)=\left(e^{\sigma^2}-1\right)e^{2\mu+\sigma^2}</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>某蛋糕店出售三种生日蛋糕，单价分别为 12 元、20 元和 40 元，售出这三种蛋糕的概率分别为 <span class="tex-math">0.3</span>，<span class="tex-math">0.2</span> 和 <span class="tex-math">0.5</span>。某日该店售出 300 个蛋糕，问：</p>
<p>（1）该日总收入超过 8000 元的概率约为多少？</p>
<p>（2）该日售出单价为 20 元的蛋糕超过 60 的概率约为多少？</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">E(X)=27.6</span>，<span class="tex-math">\operatorname{Var}(X)=161.44</span>，<span class="tex-math">P\left(\sum_{1}^{300}X_i&gt;8000\right)\approx\Phi(1.27)</span>。</p>
<p>（2）<span class="tex-math">Y\sim B(300,0.2)</span>，<span class="tex-math">P(Y&gt;60)\approx 0.5</span>。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>设样本 <span class="tex-math">X_1,\cdots,X_n</span> 抽自总体 <span class="tex-math">X</span>，其中： <span class="tex-math tex-display">X\sim f(x;\theta)=\begin{cases}
\dfrac{1}{2}e^{-\frac{x-\theta}{2}}, &amp; x\ge\theta,\\[4pt]
0, &amp; x&lt;\theta.
\end{cases}</span> (1) 试求 <span class="tex-math">\theta</span> 的矩估计 <span class="tex-math">\hat\theta</span> 和极大似然估计 <span class="tex-math">\theta^*</span>；</p>
<p>(2) 验证 <span class="tex-math">\hat\theta</span> 和 <span class="tex-math">\theta^*</span> 是否为 <span class="tex-math">\theta</span> 的无偏估计；若否，试将其修正为无偏估计。</p>
<p><strong>【解答】</strong> （1）<span class="tex-math">\hat\theta=\bar X-2</span>，<span class="tex-math">\theta^*=X_{(1)}</span>。</p>
<p>（2）<span class="tex-math">E\hat\theta=\theta</span>；<span class="tex-math">E\theta^*=\theta+\dfrac{2}{n}</span> 有偏，修正为 <span class="tex-math">\tilde\theta=X_{(1)}-\dfrac{2}{n}</span>。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>假设某台精盐包装机生产的袋装盐的净重服从正态分布，按照要求每袋盐的标准重量为 500 g，标准差不得超过 10 g。某天开工后，从装好的盐中随机抽取 10 袋，测得其净重（单位：g）为：510，495，478，487，501，493，528，504，503，504。试据此判断这时机器的工作是否正常。（<span class="tex-math">\alpha=0.05</span>）</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>某一作业中可能发生两类事故：A（起火）和 B（爆炸），而该作业有三种不同的原料可供选择：L、M 和 N。下面给出的是事故记录：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;">L</th>
<th style="text-align: center;">M</th>
<th style="text-align: center;">N</th>
<th style="text-align: center;">和</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">A</td>
<td style="text-align: center;">42</td>
<td style="text-align: center;">17</td>
<td style="text-align: center;">29</td>
<td style="text-align: center;">88</td>
</tr>
<tr>
<td style="text-align: center;">B</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">29</td>
<td style="text-align: center;">53</td>
</tr>
<tr>
<td style="text-align: center;">和</td>
<td style="text-align: center;">62</td>
<td style="text-align: center;">21</td>
<td style="text-align: center;">58</td>
<td style="text-align: center;">141</td>
</tr>
</tbody>
</table>
</div>
<p>试据此判断事故类型是否与原料的种类有关？（<span class="tex-math">\alpha=0.05</span>）</p>
</dd>
</dl>
</div>
