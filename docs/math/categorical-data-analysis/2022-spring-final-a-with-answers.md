---
title: "2022 年春季学期属性数据分析期末试卷（A 卷）及参考解答"
---

# 2022 年春季学期属性数据分析期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/math/categorical-data-analysis/2022-spring-final-a) / [答案](/math/categorical-data-analysis/2022-spring-final-a-answers) / **试题+答案** · [下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/categorical-data-analysis/pdf/2022-spring-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/categorical-data-analysis/latex/2022-spring-final-a/2022-spring-final-a.tex)

</div>

## 一、选择/填空题（每空 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>记 <span class="tex-math">\mu</span> 为响应变量的均值，<span class="tex-math">g</span> 为联系函数，<span class="tex-math">X_1</span> 和 <span class="tex-math">X_2</span> 为预测变量，考虑如下 3 个广义线性模型：<span class="tex-math">g(\mu) = \alpha + \beta_1 x_1</span>；<span class="tex-math">g(\mu) = \alpha + \beta_1 x_1 + \beta_2 x_2</span>；<span class="tex-math">g(\mu) = \alpha + \beta_1 x_1 + \beta_2 x_2 + \beta_{12} x_1 x_2</span>。则可以采用离差比较的模型共有<span class="blank"></span>对。</p>
<p><strong>【解答】</strong> <span class="tex-math">3</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设独立样本 <span class="tex-math">Y_1, \dots, Y_n</span> 分布为 <span class="tex-math">Y_i \sim B(n_i, \pi)</span>，<span class="tex-math">i = 1, \dots, n</span>，则 <span class="tex-math">\log\dfrac{\pi}{1-\pi}</span> 的极大似然估计是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\log\dfrac{\sum_{i=1}^n Y_i}{\sum_{i=1}^n n_i - \sum_{i=1}^n Y_i}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对数线性模型 <span class="tex-math">(XYZ, YW, XW)</span> 对应的逻辑模型（响应变量：<span class="tex-math">Y</span>）为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">(X*Z, W)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">Y_1, \dots, Y_n</span> 为独立同分布样本，其公共的数学期望和方差分别为 <span class="tex-math">\mu</span> 和 <span class="tex-math">\varphi\mu</span>，则 <span class="tex-math">W = \sum_{i=1}^n \dfrac{(Y_i - \bar{Y})^2}{\varphi\bar{Y}}</span> 的极限分布是<span class="blank"></span>，据此给出 <span class="tex-math">\varphi</span> 的一个估计量：<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\chi_{n-1}^2</span>，<span class="tex-math">\dfrac{\sum_{i=1}^n (Y_i - \bar{Y})^2}{(n-1)\bar{Y}}</span>。<span class="exam-note">（注：原参考答案注：该第（4）题假定计数数据 <span class="tex-math">Y_i</span> 发散到无穷而不是 <span class="tex-math">n</span> 发散到无穷；如认为 <span class="tex-math">n</span> 发散到无穷，结论合理也可得分。）</span></p>
</dd>
</dl>
<h2 class="unnumbered" id="二解答题5101520-分">二、解答题（<span class="tex-math">5+10+15+20</span> 分）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>我国已批准一些新冠病毒抗原检测试剂盒，其敏感度为 <span class="tex-math">75\%\sim 98\%</span>，特异度为 <span class="tex-math">95\%\sim 99\%</span>。由于我国疫情防控效果好，大部分地区的新冠病毒感染率低于 <span class="tex-math">10^{-6}</span>。请问这些试剂盒是否适用于我国大部分地区？简述理由。根据公开数据测算，最近朝鲜的新冠病毒感染率保守估计超过 <span class="tex-math">8\%</span>，请问这些试剂盒是否适用于朝鲜？简述理由。</p>
<p><strong>【解答】</strong> （5 分）以平均敏感度 <span class="tex-math">85\%</span> 及特异度 <span class="tex-math">97\%</span> 为例，在我国大部分地区，抗原检测呈阳性者确定感染新冠病毒的比例不高于 <span class="tex-math tex-display">\frac{0.85 \times 10^{-6}}{0.85 \times 10^{-6} + 0.03 \times (1 - 10^{-6})} \approx 2.8 \times 10^{-5}\text{（很小），}</span> 面对朝鲜地区这一比例至少为 <span class="tex-math tex-display">\frac{0.85 \times 0.08}{0.85 \times 0.08 + 0.03 \times 0.92} \approx 0.71\text{（很大），}</span> 故该试剂盒适用于朝鲜但不适用于中国。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设二元属性变量 <span class="tex-math">(X, Y)</span> 的 <span class="tex-math">n</span> 个 iid 样本计数构成一个 <span class="tex-math">I \times J</span> 列联表，其 <span class="tex-math">(i, j)</span> 元素记为 <span class="tex-math">n_{ij}</span>，相应概率为 <span class="tex-math">\pi_{ij}</span>。记 <span class="tex-math">\pi_{ij}</span> 在 <span class="tex-math">X</span> 与 <span class="tex-math">Y</span> 独立的假定之下的极大似然估计为 <span class="tex-math">\hat{p}_{ij}</span>，而无独立性假定的极大似然估计记为 <span class="tex-math">\hat{\pi}_{ij}</span>。</p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p>给出 <span class="tex-math">\hat{p}_{ij}</span> 和 <span class="tex-math">\hat{\pi}_{ij}</span> 的方差表达式；</p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p>证明 <span class="tex-math">\lim_{n\to\infty}\operatorname{var}(\sqrt{n}\hat{p}_{ij}) \le \lim_{n\to\infty}\operatorname{var}(\sqrt{n}\hat{\pi}_{ij})</span>；</p>
</dd>
<dt><span>c.</span></dt>
<dd>
<p>什么时候上式等号成立？</p>
</dd>
</dl>
<p><strong>【解答】</strong> 该题可假定独立性条件成立，如不假定该条件，结果合理也可得分。</p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p>（6 分）首先， <span class="tex-math tex-display">\hat{p}_{ij} = \frac{n_{i+}}{n}\frac{n_{+j}}{n},\qquad \hat{\pi}_{ij} = \frac{n_{ij}}{n},\qquad \pi_{ij} = \pi_{i+}\pi_{+j}\ \text{（独立性假定）.}</span> 注意到 <span class="tex-math tex-display">n_{i+} \sim \mathrm{B}(n, \pi_{i+}),\qquad n_{+j} \sim \mathrm{B}(n, \pi_{+j}),\qquad n_{ij} \sim \mathrm{B}(n, \pi_{ij}),</span> 因此 <span class="tex-math tex-display">\begin{gather*}
\operatorname{var}(n_{i+}) = n\pi_{i+}(1-\pi_{i+}),\qquad \operatorname{var}(n_{+j}) = n\pi_{+j}(1-\pi_{+j}), \\
\mathbb{E}n_{i+}^2 = n\pi_{i+}(1-\pi_{i+}) + (n\pi_{i+})^2,\qquad \mathbb{E}n_{+j}^2 = n\pi_{+j}(1-\pi_{+j}) + (n\pi_{+j})^2, \\
\operatorname{var}(\hat{p}_{ij}) = \frac{1}{n}\pi_{i+}\pi_{+j}\bigl[\pi_{i+}(1-\pi_{+j}) + \pi_{+j}(1-\pi_{i+})\bigr] + \frac{1}{n^2}\pi_{i+}(1-\pi_{i+})\pi_{+j}(1-\pi_{+j}).
\end{gather*}</span> 另外， <span class="tex-math tex-display">\operatorname{var}(\hat{\pi}_{ij}) = \frac{1}{n}\pi_{ij}(1-\pi_{ij}) = \frac{1}{n}\pi_{i+}\pi_{+j}(1-\pi_{i+}\pi_{+j}).</span></p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p>（3 分）由上两式知 <span class="tex-math tex-display">\therefore \lim_{n\to\infty}\operatorname{var}(\sqrt{n}\hat{\pi}_{ij}) - \lim_{n\to\infty}\operatorname{var}(\sqrt{n}\hat{p}_{ij}) = \pi_{i+}\pi_{+j}(1-\pi_{i+})(1-\pi_{+j}) \geqslant 0.</span></p>
</dd>
<dt><span>c.</span></dt>
<dd>
<p>（1 分）等号成立当且仅当 <span class="tex-math">\pi_{i+} = 0</span> 或 <span class="tex-math">1</span> 或 <span class="tex-math">\pi_{+j} = 0</span> 或 <span class="tex-math">1</span>。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设样本 <span class="tex-math">Y_1</span> 和 <span class="tex-math">Y_2</span> 独立且分别服从参数为 <span class="tex-math">\pi_1</span> 和 <span class="tex-math">\pi_2</span> 的泊松分布。</p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p>基于 <span class="tex-math">Y_1 \mid Y_1 + Y_2</span> 的条件分布推导假设检验问题 <span class="tex-math">H_0 : \pi_1 = \pi_2 \leftrightarrow H_1 : \pi_1 \ne \pi_2</span> 的 Wald 检验统计量；</p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p>推导 <span class="tex-math">\pi_1/\pi_2</span> 的近似置信系数为 <span class="tex-math">1-\alpha</span> 的 Wald 置信区间（提示：应用 <span class="tex-math">\delta</span> 法）。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 以下假定 <span class="tex-math">Y_1 + Y_2</span> 是给定的（非随机的）。</p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p>（5 分）首先， <span class="tex-math tex-display">Y_1 \mid Y_1 + Y_2 \sim B(Y_1 + Y_2, q),</span> 其中 <span class="tex-math">q = \dfrac{\pi_1}{\pi_1 + \pi_2}</span>，则 <span class="tex-math">H_0 : \pi_1 = \pi_2</span> 等价于 <span class="tex-math">H_0 : q = \dfrac{1}{2}</span>。Wald 检验统计量为 <span class="tex-math tex-display">W = \frac{\bigl(Y_1 - \frac{Y_1+Y_2}{2}\bigr)^2}{\frac{1}{4}/(Y_1+Y_2)} = \frac{(Y_1 - Y_2)^2}{Y_1 + Y_2}.</span> <span class="exam-errata">（勘误：分母应为 <span class="tex-math">\frac{1}{4}(Y_1+Y_2)</span>；另注：此处用原假设下 <span class="tex-math">q_0=1/2</span> 估计方差，严格而言是得分检验统计量，若用 <span class="tex-math">\hat{q}(1-\hat{q})</span> 则为标准 Wald 统计量）</span></p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p>（10 分）记 <span class="tex-math">\theta = \log\dfrac{\pi_1}{\pi_2} = \log\dfrac{q}{1-q}</span>，则 <span class="tex-math">\theta</span> 的 MLE 为 <span class="tex-math">\hat{\theta} = \log\dfrac{\hat{q}}{1-\hat{q}}</span>，其中 <span class="tex-math">\hat{q} = \dfrac{Y_1}{Y_1+Y_2}</span> 为 <span class="tex-math">q</span> 的 MLE，故由 <span class="tex-math">\delta</span> 法知（<span class="tex-math">\hat{q}</span> 的方差为 <span class="tex-math">q(1-q)/(Y_1+Y_2)</span>） <span class="tex-math tex-display">\begin{align*}
\hat{\theta} - \theta &amp;\sim AN\!\left(0, \frac{q(1-q)}{(Y_1+Y_2)}\frac{1}{[q(1-q)]^2}\right) \\
&amp;= AN\!\left(0, \frac{1}{(Y_1+Y_2)q(1-q)}\right),
\end{align*}</span> <span class="tex-math">\therefore \hat{\theta} - \theta</span> 的渐近方差近似为 <span class="tex-math tex-display">\begin{align*}
\frac{1}{(Y_1+Y_2)\hat{q}(1-\hat{q})} &amp;= \frac{1}{(Y_1+Y_2)Y_1 Y_2/(Y_1+Y_2)^2} \\
&amp;= \frac{1}{Y_1} + \frac{1}{Y_2},
\end{align*}</span> <span class="tex-math">\therefore \theta</span> 的 <span class="tex-math">(1-\alpha)</span> Wald CI 为 <span class="tex-math tex-display">\hat{\theta} \pm u_{\alpha/2}\sqrt{\frac{1}{Y_1} + \frac{1}{Y_2}} = \log\frac{Y_1}{Y_2} \pm \sqrt{\frac{1}{Y_1} + \frac{1}{Y_2}},</span> <span class="exam-errata">（勘误：右端 <span class="tex-math">\pm</span> 后漏写 <span class="tex-math">u_{\alpha/2}</span>）</span></p>
<p><span class="tex-math">\therefore \dfrac{\pi_1}{\pi_2} = \mathrm{e}^{\theta}</span> 的 <span class="tex-math">(1-\alpha)</span> Wald CI 为 <span class="tex-math tex-display">\frac{Y_1}{Y_2}\mathrm{e}^{\pm u_{\alpha/2}\sqrt{\frac{1}{Y_1}+\frac{1}{Y_2}}}.</span></p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>考虑二元总体 <span class="tex-math">(X, Y)</span>（<span class="tex-math">X, Y = 1</span> 或 <span class="tex-math">2</span>）抽得的 <span class="tex-math">n</span> 个简单样本 <span class="tex-math">(X_i, Y_i)</span>，<span class="tex-math">i = 1, \dots, n</span>，其相应的配对列联表数据记为 <span class="tex-math">n_{jk} = \#(X_i = j, Y_i = k)</span>，记 <span class="tex-math">\pi_{jk} = P(X = j, Y = k)</span>，<span class="tex-math">n^* = n_{12} + n_{21}</span>，<span class="tex-math">r = \pi_{12} + \pi_{21}</span>，<span class="tex-math">q = \pi_{12}/(\pi_{12} + \pi_{21})</span>。</p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p>写出基于 <span class="tex-math">q</span> 的充分统计量 <span class="tex-math">(n_{12}, n_{21})</span> 的似然函数 <span class="tex-math">L(q, r)</span>；</p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p>基于 <span class="tex-math">L(q, r)</span>，求检验问题 <span class="tex-math">H_0 : q = 1/2 \leftrightarrow H_0 : q \ne 1/2</span><span class="exam-errata">（勘误：原文第二个 <span class="tex-math">H_0</span> 应为 <span class="tex-math">H_1</span>（或 <span class="tex-math">H_a</span>））</span> 的得分检验统计量（注：<span class="tex-math">r</span> 为冗余参数）；</p>
</dd>
<dt><span>c.</span></dt>
<dd>
<p>给出上述得分检验统计量的 P 值表达式，求该 P 值的零极限分布。</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p>（5 分）<span class="tex-math">\because</span> 完全数据似然函数为 <span class="tex-math tex-display">\begin{align*}
L(\pi_{11}, \pi_{12}, \pi_{21}, \pi_{22}) &amp;= \pi_{11}^{n_{11}} \pi_{12}^{n_{12}} \pi_{21}^{n_{21}} \pi_{22}^{n_{22}} \\
&amp;= \pi_{11}^{n_{11}} \pi_{22}^{n_{22}} (1-q)^{n_{12}} [r(1-q)]^{n_{21}} \\
&amp;= \pi_{11}^{n_{11}} \pi_{22}^{n_{22}} r^{n_{12}+n_{21}} q^{n_{12}} (1-q)^{n_{21}},
\end{align*}</span> <span class="exam-errata">（勘误：第二行 <span class="tex-math">(1-q)^{n_{12}}</span> 应为 <span class="tex-math">(rq)^{n_{12}}</span>）</span></p>
<p><span class="tex-math">\therefore</span> 由因子分解定理知 <span class="tex-math">(n_{12}, n_{21})</span> 是关于 <span class="tex-math">q</span> 的充分统计量。</p>
<p>又 <span class="tex-math">\because (n_{12}, n_{21}, n_{11}+n_{22}) \sim M\bigl(n, (\pi_{12}, \pi_{21}, \pi_{11}+\pi_{22})\bigr)</span>，</p>
<p><span class="tex-math">\therefore (n_{12}, n_{21})</span> 的似然函数是 <span class="tex-math tex-display">L(q, r)(1-r)^{n_{11}+n_{22}} r^{n_{12}+n_{21}} q^{n_{12}} (1-q)^{n_{21}}.</span> <span class="exam-errata">（勘误：原文 <span class="tex-math">L(q, r)</span> 后漏写等号 <span class="tex-math">=</span>）</span></p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p>（10 分）对数似然函数的一、二阶导数为 <span class="tex-math tex-display">\begin{align*}
\dot{\ell}_1(q, r) &amp;= \frac{\partial}{\partial q}\log L(q, r) = \frac{n_{12}}{q} - \frac{n_{21}}{(1-q)}, \\
\dot{\ell}_2(q, r) &amp;= \frac{\partial}{\partial r}\log L(q, r) = \frac{n^*}{r} - \frac{n-n^*}{1-r}, \\
\ddot{\ell}_{11}(q, r) &amp;= -\left[\frac{n_{12}}{q^2} + \frac{n_{21}}{(1-q)^2}\right], \\
\ddot{\ell}_{12}(q, r) &amp;= \ddot{\ell}_{21}(q, r) = 0, \\
\ddot{\ell}_{22}(q, r) &amp;= -\left[\frac{n^*}{r^2} + \frac{n-n^*}{(1-r)^2}\right],
\end{align*}</span> <span class="tex-math">\therefore H_0 : q = \frac{1}{2} \leftrightarrow H_a : q \ne \frac{1}{2}</span> 的得分检验统计量为 <span class="tex-math tex-display">\begin{align*}
S &amp;= -\frac{\bigl[\dot{\ell}_1(\frac{1}{2}, \hat{r})\bigr]^2}{\ddot{\ell}_{11}(\frac{1}{2}, \hat{r}) - \ddot{\ell}_{12}(\frac{1}{2}, \hat{r})\ddot{\ell}_{21}(\frac{1}{2}, \hat{r})/\ddot{\ell}_{22}(\frac{1}{2}, \hat{r})} \\
&amp;= \frac{[2(n_{12} - n_{21})]^2}{4(n_{12} + n_{21})} \\
&amp;= \frac{(n_{12} - n_{21})^2}{n_{12} + n_{21}}.
\end{align*}</span></p>
</dd>
<dt><span>c.</span></dt>
<dd>
<p>（5 分）因为 <span class="tex-math">S</span> 的零极限分布为 <span class="tex-math">\chi_1^2</span>，故检验的 p-值为 <span class="tex-math">1 - F(S)</span>，其中 <span class="tex-math">F</span> 为 <span class="tex-math">\chi_1^2</span> 的分布函数，记 p-值 <span class="tex-math">1 - F(S)</span> 的分布函数为 <span class="tex-math">F^*(x)</span>。则对 <span class="tex-math">x \in [0, 1]</span>， <span class="tex-math tex-display">\begin{align*}
F^*(x) &amp;= P(1 - F(S) \leqslant x) = P\bigl(S \geqslant F^{-1}(1-x)\bigr) \\
&amp;\to 1 - F\bigl(F^{-1}(1-x)\bigr) = x;
\end{align*}</span> 而当 <span class="tex-math">x &lt; 0</span> 时，<span class="tex-math">F^*(x) = 0</span>；当 <span class="tex-math">x &gt; 1</span> 时，<span class="tex-math">F^*(x) = 1</span>。故 p-值的零极限分布为均匀分布 <span class="tex-math">U(0, 1)</span>。</p>
</dd>
</dl>
</dd>
</dl>
</div>
