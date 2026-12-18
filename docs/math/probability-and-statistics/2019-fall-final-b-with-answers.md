---
title: "2019 年秋季学期概率论与数理统计（B）期末试卷及参考解答"
---

# 2019 年秋季学期概率论与数理统计（B）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/probability-and-statistics/2019-fall-final-b) / [答案](/math/probability-and-statistics/2019-fall-final-b-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/pdf/2019-fall-final-b-with-answers.pdf) · [⬇️ 下载 PDF（110 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/probability-and-statistics/pdf/2019-fall-final-b-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/probability-and-statistics/latex/2019-fall-final-b/2019-fall-final-b.tex)

</div>

## 一、（30分，每小题3分）填空题或单选题，答案可以直接写在试卷上.

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathrm{P}(A)=\mathrm{P}(B)=0.4</span>，且 <span class="tex-math">\mathrm{P}(B|A)+\mathrm{P}(\overline{B}|\overline{A})=1</span>，则 <span class="tex-math">\mathrm{P}(AB)=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">0.16</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>甲乙二人抛掷一枚均匀的硬币，甲抛了 101 次，乙抛了 100 次，则甲抛出的正面次数比乙多的概率是<span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">0.5</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>设随机变量 <span class="tex-math">X</span> 的密度函数为 <span class="tex-math">f(x)=\frac{2}{\pi}\sqrt{1-x^2}</span>，<span class="tex-math">x\in(-1,1)</span>. 对任意 <span class="tex-math">x\in(-1,1)</span>，若在条件 <span class="tex-math">X=x</span> 下，随机变量 <span class="tex-math">Y</span> 的条件分布律为 <span class="tex-math tex-display">\mathrm{P}\bigl(Y=-\sqrt{1-x^2}\bigr)=\mathrm{P}\bigl(Y=\sqrt{1-x^2}\bigr)=1/2,</span> 则 <span class="tex-math">Y</span> <span class="blank"></span> 连续型随机变量，<span class="tex-math">(X,Y)</span> <span class="blank"></span> 连续型随机向量.（）</p>
<p>(A) 是，是 (B) 是，不是 (C) 不是，是 (D) 不是，不是</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>在单位圆盘 <span class="tex-math">\{(x,y):x^2+y^2\le 1\}</span> 上随机取两个点，以随机变量 <span class="tex-math">X</span> 表示它们之间的距离，则 <span class="tex-math">\mathrm{E}(X^2)=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">1</span></p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 为一列独立同分布的随机变量，且均服从参数为 <span class="tex-math">\lambda&gt;0</span> 的指数分布. 记 <span class="tex-math">\overline{X}=\frac{1}{n}\sum_{i=1}^n X_i</span> 且 <span class="tex-math">\Phi(x)</span> 为标准正态分布函数，则对任意 <span class="tex-math">x\in\mathbb{R}</span>，有（）</p>
<p>(A) <span class="tex-math">\displaystyle\lim_{n\to\infty}\mathrm{P}\Bigl(\frac{\sqrt{n}}{\lambda}(\overline{X}-\lambda)\le x\Bigr)=\Phi(x)</span> (B) <span class="tex-math">\displaystyle\lim_{n\to\infty}\mathrm{P}\Bigl(\sqrt{\frac{n}{\lambda}}(\overline{X}-\lambda)\le x\Bigr)=\Phi(x)</span></p>
<p>(C) <span class="tex-math">\displaystyle\lim_{n\to\infty}\mathrm{P}\bigl(\sqrt{n}(\lambda\overline{X}-1)\le x\bigr)=\Phi(x)</span> (D) <span class="tex-math">\displaystyle\lim_{n\to\infty}\mathrm{P}\Bigl(\sqrt{n\lambda}\Bigl(\overline{X}-\frac{1}{\lambda}\Bigr)\le x\Bigr)=\Phi(x)</span></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 是来自标准正态总体的简单随机样本，且 <span class="tex-math">1\le m&lt;n</span>，则当常数 <span class="tex-math">c=</span><span class="blank"></span> 时，统计量 <span class="tex-math">c\,\bigl(\sum_{i=1}^m X_i\bigr)^2\big/\sum_{i=m+1}^n X_i^2</span> 服从 <span class="tex-math">F</span> 分布.</p>
<p><strong>【解答】</strong> <span class="tex-math">\dfrac{n-m}{m}</span></p>
</dd>
<dt><span>(7)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 是来自正态总体 <span class="tex-math">N(\mu,\sigma^2)</span> 的简单随机样本，其中 <span class="tex-math">\mu</span> 为已知常数，记 <span class="tex-math">\overline{X}</span> 和 <span class="tex-math">S^2</span> 分别为样本均值和样本方差，则下列统计量中与 <span class="tex-math">\overline{X}</span> 不独立的是（）</p>
<p>(A) 样本标准差 <span class="tex-math">S</span> (B) <span class="tex-math">\frac{1}{n}\sum_{i=1}^n(X_i-\overline{X})^2</span> (C) <span class="tex-math">\frac{1}{n}\sum_{i=1}^n(X_i-\mu)^2</span> (D) <span class="tex-math">X_1-X_2</span></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>(8)</span></dt>
<dd>
<p>设 <span class="tex-math">X_1,X_2,X_3</span> 是来自正态总体 <span class="tex-math">N(\mu,\sigma^2)</span> 的简单随机样本，则下列统计量中，（）为 <span class="tex-math">\mu</span> 的无偏估计且方差最小.</p>
<p>(A) <span class="tex-math">\frac{1}{2}X_1+\frac{1}{3}X_2+\frac{1}{6}X_3</span> (B) <span class="tex-math">\frac{1}{3}X_1+\frac{1}{3}X_2+\frac{1}{3}X_3</span></p>
<p>(C) <span class="tex-math">\frac{1}{5}X_1+\frac{2}{5}X_2+\frac{2}{5}X_3</span> (D) <span class="tex-math">\frac{1}{7}X_1+\frac{2}{7}X_2+\frac{3}{7}X_3</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>(9)</span></dt>
<dd>
<p>对一正态总体 <span class="tex-math">N(\mu,100)</span> 的均值 <span class="tex-math">\mu</span> 求置信水平为 95% 的置信区间，若要求其区间长度不大于 4，则样本容量 <span class="tex-math">n</span> 至少应取<span class="blank"></span>.</p>
<p><strong>【解答】</strong> 97（若答 96 也算对）</p>
</dd>
<dt><span>(10)</span></dt>
<dd>
<p>假设检验中，在显著性水平 <span class="tex-math">\alpha=0.05</span> 下若原假设 <span class="tex-math">H_0</span> 被接受，这说明（）</p>
<p>(A) 有充分的理由表明 <span class="tex-math">H_0</span> 是正确的 (B) 没有充分的理由表明 <span class="tex-math">H_0</span> 是错误的</p>
<p>(C) 有充分的理由表明 <span class="tex-math">H_1</span> 是错误的 (D) 没有充分的理由表明 <span class="tex-math">H_1</span> 是正确的</p>
<p><strong>【解答】</strong> B</p>
</dd>
</dl>
</div>

## 二、（20分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">X_1,X_2,\cdots,X_n</span> 为一列独立的随机变量，且均服从 <span class="tex-math">U(0,1)</span> 分布. 记 <span class="tex-math tex-display">Y=\min\{X_1,X_2,\cdots,X_n\},\quad Z=\max\{X_1,X_2,\cdots,X_n\}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试证明：对任意常数 <span class="tex-math">0&lt;y,z&lt;1</span>，有 <span class="tex-math tex-display">\mathrm{P}(Y\le y,Z\le z)=\begin{cases}
z^n-(z-y)^n, &amp; y&lt;z;\\
z^n, &amp; y\ge z.
\end{cases}</span></p>
<p><strong>【解答】</strong> 当 <span class="tex-math">0&lt;y,z&lt;1</span> 时，由 <span class="tex-math">X_1,\cdots,X_n</span> 独立同分布可知 <span class="tex-math tex-display">\begin{align*}
\mathrm{P}(Y\le y,Z\le z)&amp;=\mathrm{P}(Z\le z)-\mathrm{P}(Y&gt;y,Z\le z)\\
&amp;=\mathrm{P}(X_1\le z,\cdots,X_n\le z)-\mathrm{P}(y&lt;X_1\le z,\cdots,y&lt;X_n\le z)\\
&amp;=[\mathrm{P}(X_1\le z)]^n-[\mathrm{P}(y&lt;X_1\le z)]^n.
\end{align*}</span> 再由 <span class="tex-math">X_1\sim U(0,1)</span> 即知 <span class="tex-math tex-display">\mathrm{P}(Y\le y,Z\le z)=\begin{cases}
z^n-(z-y)^n, &amp; y&lt;z;\\
z^n, &amp; y\ge z.
\end{cases}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用上述结果，试求随机变量 <span class="tex-math">Y</span> 和 <span class="tex-math">Z</span> 的联合密度函数 <span class="tex-math">f(y,z)</span>.</p>
<p><strong>【解答】</strong> 注意到联合密度函数 <span class="tex-math">f(y,z)</span> 的取值范围是 <span class="tex-math">0&lt;y&lt;z&lt;1</span>，将 (1) 中联合分布函数 <span class="tex-math">\mathrm{P}(Y\le y,Z\le z)</span> 对变量 <span class="tex-math">y</span> 和 <span class="tex-math">z</span> 求一阶偏导数，即得 <span class="tex-math tex-display">f(y,z)=n(n-1)(z-y)^{n-2},\quad 0&lt;y&lt;z&lt;1.</span> （如果上述表达式正确，但没有说明取值范围为 <span class="tex-math">0&lt;y&lt;z&lt;1</span>，扣 1–2 分.）</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>在 <span class="tex-math">Y=y</span> 条件下 <span class="tex-math">(0&lt;y&lt;1)</span>，试求 <span class="tex-math">Z</span> 的条件密度函数 <span class="tex-math">f_{Z|Y}(z|y)</span>.</p>
<p><strong>【解答】</strong> 由 (2) 可知，随机变量 <span class="tex-math">Y</span> 的密度函数为 <span class="tex-math tex-display">f_Y(y)=\int_y^1 f(y,z)\,\mathrm{d}z=n(1-y)^{n-1},\quad 0&lt;y&lt;1.</span> 从而 <span class="tex-math tex-display">f_{Z|Y}(z|y)=\frac{f(y,z)}{f_Y(y)}=\frac{(n-1)(z-y)^{n-2}}{(1-y)^{n-1}},\quad y&lt;z&lt;1.</span> （如果上述表达式正确，但没有说明取值范围为 <span class="tex-math">y&lt;z&lt;1</span>，扣 1–2 分.）</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若 <span class="tex-math">n=2</span>，试求 <span class="tex-math">Y</span> 和 <span class="tex-math">Z</span> 的协方差 <span class="tex-math">\mathrm{Cov}(Y,Z)</span>.</p>
<p><strong>【解答】</strong> 当 <span class="tex-math">n=2</span> 时，随机变量 <span class="tex-math">Y</span> 的密度函数为 <span class="tex-math">f_Y(y)=2(1-y)</span>，<span class="tex-math">0&lt;y&lt;1</span>，故 <span class="tex-math tex-display">\mathrm{E}Y=\int_0^1 2y(1-y)\,\mathrm{d}y=\frac{1}{3}.</span> 类似地，可求得随机变量 <span class="tex-math">Z</span> 的密度函数为 <span class="tex-math">f_Z(z)=2z</span>，<span class="tex-math">0&lt;z&lt;1</span>，及 <span class="tex-math">\mathrm{E}Z=\frac{2}{3}</span>. 此外，由于此时联合密度函数退化为 <span class="tex-math">f(y,z)=2</span>，<span class="tex-math">0&lt;y&lt;z&lt;1</span>，我们有 <span class="tex-math tex-display">\mathrm{E}[YZ]=\int_0^1\int_y^1 2yz\,\mathrm{d}z\,\mathrm{d}y=\frac{1}{4}.</span> 所以， <span class="tex-math tex-display">\mathrm{Cov}(Y,Z)=\mathrm{E}[YZ]-\mathrm{E}Y\cdot\mathrm{E}Z=\frac{1}{4}-\frac{1}{3}\cdot\frac{2}{3}=\frac{1}{36}.</span></p>
</dd>
</dl>
</div>

## 三、（15分）

<div class="exam-body" v-pre>
<p>设随机变量 <span class="tex-math">X,Y</span> 和 <span class="tex-math">Z</span> 相互独立，且均服从参数为 1 的指数分布. 记 <span class="tex-math tex-display">U=\frac{X}{X+Y},\quad V=\frac{X+Y}{X+Y+Z},\quad W=X+Y+Z.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>计算随机向量 <span class="tex-math">(U,V,W)</span> 的联合密度函数.</p>
<p><strong>【解答】</strong> 由 <span class="tex-math tex-display">u=\frac{x}{x+y},\quad v=\frac{x+y}{x+y+z},\quad w=x+y+z,</span> 可得 <span class="tex-math">x=uvw</span>，<span class="tex-math">y=(1-u)vw</span>，<span class="tex-math">z=(1-v)w</span>，从而 Jacobi 行列式 <span class="tex-math tex-display">J=\begin{vmatrix}
vw &amp; uw &amp; uv\\
-vw &amp; (1-u)w &amp; (1-u)w\\
0 &amp; -w &amp; 1-v
\end{vmatrix}=vw^2.</span> （第 2 行第 3 列元素 <span class="tex-math">(1-u)w</span> 原文如此.）</p>
<p>由 <span class="tex-math">(X,Y,Z)</span> 的联合密度函数 <span class="tex-math">f(x,y,z)=\mathrm{e}^{-(x+y+z)}</span>，<span class="tex-math">x,y,z&gt;0</span>，及密度变换公式可得所求随机向量 <span class="tex-math">(U,V,W)</span> 的联合密度函数为 <span class="tex-math tex-display">p(u,v,w)=vw^2\mathrm{e}^{-w},\quad 0&lt;u,v&lt;1,\ w&gt;0.</span> （如果上述表达式正确，但没有说明取值范围，扣 1–2 分.）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>随机变量 <span class="tex-math">U,V</span> 和 <span class="tex-math">W</span> 是否相互独立？请证明你的结论.</p>
<p><strong>【解答】</strong> 随机变量 <span class="tex-math">U,V</span> 和 <span class="tex-math">W</span> 相互独立. 事实上，由上述联合密度函数可以分解为 <span class="tex-math tex-display">p(u,v,w)=p_U(u)p_V(v)p_W(w)</span> 即知该结论成立，其中 <span class="tex-math tex-display">p_U(u)=1,\ 0&lt;u&lt;1;\qquad p_V(v)=2v,\ 0&lt;v&lt;1;\qquad p_W(w)=\frac{1}{2}w^2\mathrm{e}^{-w},\ w&gt;0.</span></p>
</dd>
</dl>
</div>

## 四、（15分）

<div class="exam-body" v-pre>
<p>设某种元件的使用寿命 <span class="tex-math">T</span> 的分布函数为 <span class="tex-math tex-display">F(t)=\begin{cases}
1-\exp\bigl\{-\bigl(\frac{t}{\theta}\bigr)^m\bigr\}, &amp; t\ge 0;\\
0, &amp; t&lt;0,
\end{cases}</span> 其中 <span class="tex-math">m&gt;0</span> 为已知参数，而 <span class="tex-math">\theta&gt;0</span> 为未知参数. 随机取 <span class="tex-math">n</span> 个这种元件，测得它们的寿命分别为 <span class="tex-math">T_1,T_2,\cdots,T_n</span>. 记 <span class="tex-math">g(\theta)=\theta^m</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>试求 <span class="tex-math">g(\theta)</span> 的极大似然估计 <span class="tex-math">\hat{g}(T_1,T_2,\cdots,T_n)</span>.</p>
<p><strong>【解答】</strong> 由总体 <span class="tex-math">T</span> 的概率密度函数为 <span class="tex-math">f(t)=\frac{mt^{m-1}}{\theta^m}\exp\{-(\frac{t}{\theta})^m\}</span>，<span class="tex-math">t\ge 0</span>，故似然函数为 <span class="tex-math tex-display">L(\theta)=\frac{m^n}{\theta^{mn}}\prod_{i=1}^n t_i^{m-1}\exp\Bigl\{-\Bigl(\frac{t_i}{\theta}\Bigr)^m\Bigr\}.</span> 对其取对数，得对数似然函数为 <span class="tex-math tex-display">l(\theta)=\ln L(\theta)=C-n\ln(\theta^m)-\frac{1}{\theta^m}\sum_{i=1}^n t_i^m.</span> 将上式对 <span class="tex-math">\theta^m</span> 求导数，并令其等于 0，可得（也可对 <span class="tex-math">\theta</span> 求导，结果相同） <span class="tex-math tex-display">\frac{\mathrm{d}l(\theta)}{\mathrm{d}(\theta^m)}=-\frac{n}{\theta^m}+\frac{1}{\theta^{2m}}\sum_{i=1}^n t_i^m=0.</span> 解之即可得所求极大似然估计量为 <span class="tex-math tex-display">\hat{g}(T_1,T_2,\cdots,T_n)=\frac{1}{n}\sum_{i=1}^n T_i^m.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>上述估计是否为无偏估计？请证明你的结论.</p>
<p><strong>【解答】</strong> 由 <span class="tex-math tex-display">\begin{align*}
\mathrm{E}[\hat{g}(T_1,T_2,\cdots,T_n)]&amp;=\frac{1}{n}\sum_{i=1}^n\mathrm{E}[T_i^m]=\mathrm{E}[T^m]\\
&amp;=\int_0^{\infty}\frac{mt^{2m-1}}{\theta^m}\exp\Bigl\{-\Bigl(\frac{t}{\theta}\Bigr)^m\Bigr\}\,\mathrm{d}t=\theta^m\int_0^{\infty}x\mathrm{e}^{-x}\,\mathrm{d}x=\theta^m,
\end{align*}</span> 可知，<span class="tex-math">\hat{g}(T_1,T_2,\cdots,T_n)</span> 是 <span class="tex-math">g(\theta)</span> 的一个无偏估计.</p>
</dd>
</dl>
</div>

## 五、（12分）

<div class="exam-body" v-pre>
<p>经大量调查，已知一般健康成年男子每分钟脉搏的次数服从正态分布 <span class="tex-math">N(72,6^2)</span>. 现测得 16 例成年男子慢性铅中毒患者的脉搏平均 67 次/分钟，标准差为 7 次/分钟. 问在显著性水平 0.05 下，这群患者每分钟脉搏的次数（假设也服从正态分布）和正常人有无显著性差异？（要求对均值和方差都进行检验.）</p>
<p><strong>【解答】</strong> (1) 均值的检验. <span class="tex-math">H_0:\mu=72 \quad\longleftrightarrow\quad H_1:\mu\ne 72</span>. 由 <span class="tex-math">t</span> 检验统计量 <span class="tex-math tex-display">t=\frac{\sqrt{n}(\overline{X}-\mu_0)}{S}=\frac{\sqrt{16}(67-72)}{7}=-2.857,</span> 可知 <span class="tex-math">|t|&gt;t_{15}(0.025)=2.131</span>，故应拒绝原假设，即认为患者每分钟脉搏的平均次数与正常人有显著性差异.</p>
<p>(2) 方差的检验. <span class="tex-math">H_0:\sigma^2=6^2 \quad\longleftrightarrow\quad H_1:\sigma^2\ne 6^2</span>. 由 <span class="tex-math">\chi^2</span> 检验统计量 <span class="tex-math tex-display">\chi^2=\frac{(n-1)S^2}{\sigma_0^2}=\frac{15\cdot 7^2}{6^2}=20.417,</span> 可知 <span class="tex-math">\chi^2_{15}(0.975)=6.262&lt;\chi^2&lt;\chi^2_{15}(0.025)=27.488</span>，故应接受原假设，即认为患者每分钟脉搏次数的方差与正常人相同. 结合均值和方差两个方面，我们最终可认为患者每分钟脉搏的次数与正常人有显著性差异.</p>
<p>（注：如果先进行方差的检验，认定方差可以等于 <span class="tex-math">6^2</span>，然后利用一样本 <span class="tex-math">u</span> 检验也算正确答案，均值的检验结果与上面相同.）</p>
</div>

## 六、（8分）

<div class="exam-body" v-pre>
<p>中国科学技术大学 2019 级本科新生入学考试中，某学院两个班级的英语科目各档成绩（从低到高）人数如下表所示：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">档次</th>
<th style="text-align: center;">I</th>
<th style="text-align: center;">II</th>
<th style="text-align: center;">III</th>
<th style="text-align: center;">IV</th>
<th style="text-align: center;">V</th>
<th style="text-align: center;">VI</th>
<th style="text-align: center;">合计</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">一班</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">27</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">65</td>
</tr>
<tr>
<td style="text-align: center;">二班</td>
<td style="text-align: center;">15</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">65</td>
</tr>
</tbody>
</table>
</div>
<p>我们能否认为这两个班级的英语水平大致相当？显著性水平设为 <span class="tex-math">\alpha=0.05</span>.</p>
<p><strong>【解答】</strong> 拟合优度联列表齐一性检验. 原假设为两个班级的英语水平相当，而其检验统计量为 <span class="tex-math tex-display">\chi^2=\sum_{i=1}^{2}\sum_{j=1}^{6}\frac{(nn_{ij}-n_{i\cdot}n_{\cdot j})^2}{nn_{i\cdot}n_{\cdot j}}.</span> 代入数据计算可知，<span class="tex-math">\chi^2=3.1922&lt;\chi^2_5(0.05)=11.071</span>，故在显著性水平 <span class="tex-math">\alpha=0.05</span> 下我们不能拒绝原假设，即可认为两个班级的英语水平相当.</p>
</div>

### 附录

<div class="exam-body" v-pre>
<p><span class="tex-math">\Phi(1.645)=0.95</span>，<span class="tex-math">\Phi(1.96)=0.975</span>；</p>
<p><span class="tex-math">t_{15}(0.025)=2.131</span>，<span class="tex-math">t_{15}(0.05)=1.753</span>，<span class="tex-math">t_{16}(0.025)=2.12</span>，<span class="tex-math">t_{16}(0.05)=1.746</span>；</p>
<p><span class="tex-math">\chi^2_5(0.95)=1.145</span>，<span class="tex-math">\chi^2_5(0.05)=11.071</span>，<span class="tex-math">\chi^2_{15}(0.975)=6.262</span>，<span class="tex-math">\chi^2_{15}(0.025)=27.488</span>.</p>
</div>
