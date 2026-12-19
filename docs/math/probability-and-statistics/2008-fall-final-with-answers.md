---
title: "2008 年秋季学期概率论与数理统计期末试卷及参考解答"
---

# 2008 年秋季学期概率论与数理统计期末试卷及参考解答

<div class="exam-links">

[试题](/math/probability-and-statistics/2008-fall-final) / [答案](/math/probability-and-statistics/2008-fall-final-answers) / **试题+答案** · [下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2008-fall-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2008-fall-final/2008-fall-final.tex)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>（考期：2009 年 1 月 7 日，闭卷，可用计算器）</p>
</div>
</div>

## 一、填空与单项选择

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>连续掷一枚不均匀硬币（掷出正面的概率为 <span class="tex-math">p</span>），直至正反面都掷出为止，设 <span class="tex-math">X</span> 为所掷的次数，则 <span class="tex-math">X</span> 的分布律为（）</p>
<p><strong>【解答】</strong> <span class="tex-math">P(X=k)=p^{k-1}q+q^{k-1}p,\ (q=1-p,\ k=2,3,4\cdots)</span></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>设 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 独立，都服从 <span class="tex-math">N(0,1)</span>，则 <span class="tex-math">(X+Y)^2/(X-Y)^2</span> 的分布为（）</p>
<p><strong>【解答】</strong> <span class="tex-math">F_{1,1}</span></p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>设样本 <span class="tex-math">X_1,\cdots,X_n</span> 抽自正态总体 <span class="tex-math">N(\mu,\sigma^2)</span>，<span class="tex-math">\sigma^2</span> 未知，则 <span class="tex-math">\mu</span> 的 <span class="tex-math">(1-\alpha)</span> 置信区间为（）</p>
<p><strong>【解答】</strong> <span class="tex-math">\overline{X}\pm t_{\alpha/2}(n-1)\dfrac{s}{\sqrt n}</span></p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>设 <span class="tex-math">A</span>、<span class="tex-math">B</span>、<span class="tex-math">C</span> 两两独立，则 <span class="tex-math">A</span>、<span class="tex-math">B</span>、<span class="tex-math">C</span> 相互独立的充要条件为：</p>
<p><span class="opt" style="width:48%">(a) <span class="tex-math">A</span> 与 <span class="tex-math">BC</span> 独立</span><span class="opt" style="width:48%">(b) <span class="tex-math">AB</span> 与 <span class="tex-math">(A+B)</span> 独立</span></p>
<p><span class="opt" style="width:48%">(c) <span class="tex-math">AB</span> 与 <span class="tex-math">AC</span> 独立</span><span class="opt" style="width:48%">(d) <span class="tex-math">(A+B)</span> 与 <span class="tex-math">(A+C)</span> 独立</span></p>
<p><strong>【解答】</strong> a</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>若 <span class="tex-math">E(XY)=E(X)E(Y)</span>，则必有：</p>
<p><span class="opt" style="width:48%">(a) <span class="tex-math">\mathrm{Var}(XY)=\mathrm{Var}(X)\mathrm{Var}(Y)</span></span><span class="opt" style="width:48%">(b) <span class="tex-math">\mathrm{Var}(X+Y)=\mathrm{Var}(X)+\mathrm{Var}(Y)</span></span></p>
<p><span class="opt" style="width:48%">(c) <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 独立</span><span class="opt" style="width:48%">(d) <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 相关</span></p>
<p><strong>【解答】</strong> b</p>
</dd>
<dt><span>（6）</span></dt>
<dd>
<p>将一枚硬币连掷 <span class="tex-math">n</span> 次，以 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 表示出现正面和反面的次数，则 <span class="tex-math">\rho_{X,Y}=</span>（）。</p>
<p><strong>【解答】</strong> a<span class="exam-errata">（勘误：原答案疑误或识别错位，正确答案为 <span class="tex-math">-1</span>）</span></p>
</dd>
<dt><span>（7）</span></dt>
<dd>
<p><span class="tex-math">\hat\theta=\hat\theta(X_1,\cdots,X_n)</span> 为 <span class="tex-math">\theta</span> 的无偏估计，且 <span class="tex-math">\lim\limits_{n\to\infty}\mathrm{Var}(\hat\theta)=0</span>，则 <span class="tex-math">\frac{n+1}{n}\hat\theta</span> 为 <span class="tex-math">\theta</span> 的：</p>
<p>(a) 无偏估计 (b) 最小方差无偏估计 (c) 相合估计 (d) 以上皆错</p>
<p><strong>【解答】</strong> c</p>
</dd>
</dl>
<p>二、 现有 4 白 6 黑共 10 个球，从中随机取 2 球，已知其中有一个白球，则另一个球也是白球的概率为多少？</p>
<p><strong>【解答】</strong> <span class="tex-math">1/5</span></p>
<p>三、 设随机向量 <span class="tex-math">(X,Y)</span> 具有概率密度函数： <span class="tex-math tex-display">f(x,y)=\begin{cases}\dfrac67\Bigl(x^2+\dfrac{xy}{2}\Bigr), &amp; 0&lt;x&lt;1,\ 0&lt;y&lt;2,\\[1ex] 0, &amp; \text{others},\end{cases}</span> 试分别求 <span class="tex-math">X</span>、<span class="tex-math">Y</span> 的期望、方差及 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 的协方差和相关系数。</p>
<p><strong>【解答】</strong> <span class="tex-math">E(X)=5/7</span>，<span class="tex-math">E(Y)=8/7</span>，<span class="tex-math">\mathrm{Var}(X)=23/490</span>，<span class="tex-math">\mathrm{Var}(Y)=46/147</span>，<span class="tex-math">\mathrm{Cov}(X,Y)=-1/147</span>，<span class="tex-math">\rho_{X,Y}=-\dfrac{\sqrt{15}}{69}</span>。</p>
<p>四、 （利用中心极限定理求解）某灯泡厂生产的灯泡的平均寿命原为 2000 小时，标准差为 250 小时，经过工艺改革，使平均寿命提高到 2250 小时，标准差不变。为了确认这一改革成果，主管部门派人来检查，办法是：任意挑选若干只灯泡来检测，若其平均寿命值超过 2200 小时，则认可这一成果。问：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>若挑选 160 只灯泡来检查，则其平均寿命值超过 2200 小时的概率约为多少？</p>
<p><strong>【解答】</strong> <span class="tex-math">P(\overline{X}&gt;2200)\approx\Phi(2.53)\approx 0.9943</span></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>为了使检查通过的概率超过 0.997，问至少应检查多少只灯泡？</p>
<p><strong>【解答】</strong> <span class="tex-math">n\ge 189</span></p>
</dd>
</dl>
<p>五、 设样本 <span class="tex-math">X_1,\cdots,X_n</span> 抽自均匀分布 <span class="tex-math">R(\theta,0)</span>，<span class="tex-math">(\theta&lt;0)</span>：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试求 <span class="tex-math">\theta</span> 的矩估计 <span class="tex-math">\hat\theta</span> 和极大似然估计 <span class="tex-math">\theta^*</span>；</p>
<p><strong>【解答】</strong> <span class="tex-math">\hat\theta=2\overline{X}</span>，<span class="tex-math">\theta^*=X_{(1)}</span></p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">\hat\theta</span> 和 <span class="tex-math">\theta^*</span> 是否为 <span class="tex-math">\theta</span> 的无偏估计？若是请加以证明，若不是请加以修正。</p>
<p><strong>【解答】</strong> <span class="tex-math">\hat\theta=2\overline{X}=\tilde\theta_1</span> 无偏；<span class="tex-math">\theta^*=</span> 有偏，<span class="tex-math">E\theta^*=\dfrac{n}{n+1}\theta</span>，修正为 <span class="tex-math">\tilde\theta_2=\dfrac{n+1}{n}\theta^*=\dfrac{n+1}{n}X_{(1)}</span></p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>问(2)中所得的无偏估计，哪个更有效？</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm{Var}(\tilde\theta_1)=\dfrac1n\theta^2</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\dfrac{1}{3n}\theta^2</span>）</span>，<span class="tex-math">\mathrm{Var}(\tilde\theta_2)=\dfrac{1}{n(n+1)}\theta^2</span><span class="exam-errata">（勘误：应为 <span class="tex-math">\dfrac{1}{n(n+2)}\theta^2</span>）</span></p>
</dd>
</dl>
<p>六、 甲、乙、丙三个工厂生产同一种产品，产品质量分为 1、2、3 三个等级（分别代表高、中、低）。今从三个厂共抽得 300 件产品，逐一检测，的结果如下图所示：</p>
<p><span class="exam-illegible">[原卷字迹不清]</span>（原卷此处的数据表缺失）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试问这三个厂产品质量是否一致？<span class="tex-math">(\alpha=0.01)</span></p>
<p><strong>【解答】</strong> 拒绝原假设，认为三个厂产品质量不一致；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若不一致，试问哪个厂产品质量较优？哪个厂产品质量较劣？并请说明理由。</p>
<p><strong>【解答】</strong> 甲厂最优，丙厂最劣，乙厂居间，可分别计算三个厂产品质量的算术平均数，愈小者愈优。</p>
</dd>
</dl>
</div>
