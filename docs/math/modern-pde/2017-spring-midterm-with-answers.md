---
title: "2017 年春季学期微分方程 II 期中试卷及参考解答"
---

# 2017 年春季学期微分方程 II 期中试卷及参考解答

<div class="exam-links">

[试题](/math/modern-pde/2017-spring-midterm) / [答案](/math/modern-pde/2017-spring-midterm-answers) / **试题+答案** · [下载 PDF（128 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2017-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2017-spring-midterm/2017-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明以下不等式：（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">1 &lt; p, p' &lt; +\infty</span>，<span class="tex-math">p^{-1} + (p')^{-1} = 1</span>. 证明：对任意正数 <span class="tex-math">a, b</span>，成立不等式 <span class="tex-math tex-display">ab \le \frac{a^p}{p} + \frac{b^{p'}}{p'}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">1 \le p, p' \le +\infty</span>，<span class="tex-math">p^{-1} + (p')^{-1} = 1</span>. <span class="tex-math">f \in L^p(U)</span>，<span class="tex-math">g \in L^{p'}(U)</span>. 证明： <span class="tex-math tex-display">\int_U |fg|\,\mathrm{d}x \le \|f\|_{L^p(U)}\|g\|_{L^{p'}(U)}.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明：</strong>(1) 注意到函数 <span class="tex-math">f(x) = \mathrm{e}^x</span> 是 <span class="tex-math">\mathbb{R}^n</span><span class="exam-errata">（勘误：原文写作 <span class="tex-math">\mathbb{R}^n</span>，应为 <span class="tex-math">\mathbb{R}</span>）</span>上的凸函数，那么有如下不等式： <span class="tex-math tex-display">ab = \mathrm{e}^{\log a + \log b} = \mathrm{e}^{\frac{1}{p}\log a^p + \frac{1}{p'}\log b^{p'}} \le \frac{1}{p}\mathrm{e}^{\log a^p} + \frac{1}{p'}\mathrm{e}^{\log b^{p'}} = \frac{a^p}{p} + \frac{b^{p'}}{p'}.</span></p>
<p>(2) 若 <span class="tex-math">p, p'</span> 中有一个是 <span class="tex-math">1</span> 一个是 <span class="tex-math">+\infty</span>，那么结论是显然的.</p>
<p>若 <span class="tex-math">\|f\|_p, \|g\|_{p'}</span> 中有一个是 <span class="tex-math">0</span>，那么说明该函数几乎处处为 <span class="tex-math">0</span>，从而原不等式两边都是 <span class="tex-math">0</span>，显然成立.</p>
<p>若 <span class="tex-math">1 &lt; p, p' &lt; +\infty</span>，不妨设 <span class="tex-math">\|f\|_p = \|g\|_{p'} = 1</span>（否则考虑 <span class="tex-math">\frac{f}{\|f\|_p}, \frac{g}{\|g\|_{p'}}</span>）. 那么由 (1)，就有： <span class="tex-math tex-display">|fg| \le \frac{|f|^p}{p} + \frac{|g|^{p'}}{p'}.</span> 两边积分即可. <span class="tex-math">\square</span></p>
<p><strong>评分标准：</strong>每一问 <span class="tex-math">10</span> 分. 第二问若只考虑了 <span class="tex-math">p, p'</span> 中有一个是 <span class="tex-math">1</span> 有一个是 <span class="tex-math">\infty</span>，酌情得 <span class="tex-math">1</span>–<span class="tex-math">2</span> 分. 第二问没有考虑 <span class="tex-math">\|f\|_p, \|g\|_{p'}</span> 中有一个是 <span class="tex-math">0</span> 的情况，扣 <span class="tex-math">1</span> 分.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">f : U \to \mathbb{R}</span> 是局部可积函数，证明以下光滑子的性质：（45分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">f^\varepsilon\in C^\infty(U_\varepsilon)</span>；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p><span class="tex-math">f^\varepsilon\to f</span> a.e. as <span class="tex-math">\varepsilon\to 0</span>；</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>若 <span class="tex-math">f \in C(U)</span>，则对任意 <span class="tex-math">V \subset\subset U</span>，在 <span class="tex-math">V</span> 上成立 <span class="tex-math">f^\varepsilon</span> 一致收敛于 <span class="tex-math">f</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明：</strong></p>
<p>(1) 首先证明一阶偏导数存在，计算差商如下：</p>
<p>固定任一点 <span class="tex-math">x \in U_\varepsilon</span>，任取 <span class="tex-math">i \in \{1, \cdots, n\}</span>. 那么对 <span class="tex-math">|h|</span> 充分小，<span class="tex-math">x + he_i \in U_\varepsilon</span>. 对某些 <span class="tex-math">V \subset\subset U</span>，有 <span class="tex-math tex-display">\begin{align*}
  \frac{f^\varepsilon(x + he_i) - f^\varepsilon(x)}{h}
  &amp;= \frac{1}{\varepsilon^n} \int_U \frac{1}{h}\left(\eta\left(\frac{x + he_i - y}{\varepsilon}\right) - \eta\left(\frac{x - y}{\varepsilon}\right)\right) f(y)\,\mathrm{d}y \\
  &amp;= \frac{1}{\varepsilon^n} \int_V \frac{1}{h}\left(\eta\left(\frac{x + he_i - y}{\varepsilon}\right) - \eta\left(\frac{x - y}{\varepsilon}\right)\right) f(y)\,\mathrm{d}y.
\end{align*}</span> 注意到，对任意 <span class="tex-math">y \in V</span>， <span class="tex-math tex-display">\frac{1}{h}\left(\eta\left(\frac{x + he_i - y}{\varepsilon}\right) - \eta\left(\frac{x - y}{\varepsilon}\right)\right) \to \frac{1}{\varepsilon}\partial_i \eta\left(\frac{x - y}{\varepsilon}\right) = \varepsilon^n \partial_i \eta_\varepsilon(x - y).</span> 又因为被积函数 <span class="tex-math tex-display">\left|\frac{1}{h}\left(\eta\left(\frac{x + he_i - y}{\varepsilon}\right) - \eta\left(\frac{x - y}{\varepsilon}\right)\right) f(y)\right| \le \frac{1}{\varepsilon}\|D\eta\|_{L^\infty}|f| \in L^1(V).</span> 那么由控制收敛定理，就有 <span class="tex-math tex-display">\partial_i f^\varepsilon(x) = \lim_{h \to 0} \frac{f^\varepsilon(x + he_i) - f(x)}{h} \;\exists = \int_U \partial_i \eta_\varepsilon(x - y) f(y)\,\mathrm{d}y = (\partial_i \eta_\varepsilon* f)(x).</span> <span class="exam-errata">（勘误：分子第二项漏写上标 <span class="tex-math">\varepsilon</span>，应为 <span class="tex-math">f^\varepsilon(x)</span>）</span></p>
<p>又因为，上述表达式表明 <span class="tex-math">f^\varepsilon</span> 的各个一阶偏导数存在<strong>且连续</strong>，所以 <span class="tex-math">f^\varepsilon\in C^1(U_\varepsilon)</span>. 类似可得，任意阶偏导 <span class="tex-math">\partial^\alpha f^\varepsilon</span> 在 <span class="tex-math">U_\varepsilon</span> 中存在且连续，所以 <span class="tex-math">f^\varepsilon\in C^\infty(U_\varepsilon)</span>.</p>
<p>(2) 直接计算可得，对任意 <span class="tex-math">x \in U</span><span class="exam-errata">（勘误：此处应为 <span class="tex-math">x \in U_\varepsilon</span>，以保证 <span class="tex-math">B(x,\varepsilon) \subset U</span>）</span>. <span class="tex-math tex-display">\begin{align*}
  |f^\varepsilon(x) - f(x)|
  &amp;= \left|\int_{B(x,\varepsilon)} \eta_\varepsilon(x - y)(f(y) - f(x))\,\mathrm{d}y\right| \\
  &amp;\le \frac{1}{\varepsilon^n} \int_{B(x,\varepsilon)} \eta\left(\frac{x - y}{\varepsilon}\right)|f(y) - f(x)|\,\mathrm{d}y \\
  &amp;\le C\frac{1}{|B(x,\varepsilon)|} \int_{B(x,\varepsilon)} |f(x) - f(y)|\,\mathrm{d}y.
\end{align*}</span> 据 Lebesgue 微分定理，对 a.e. <span class="tex-math">x \in U</span>，当 <span class="tex-math">\varepsilon\to 0</span> 时，都有上式 <span class="tex-math">\to 0</span>.</p>
<p>(3) 若 <span class="tex-math">f \in C(U)</span>，那么 <span class="tex-math">f</span> 在 <span class="tex-math">U</span> 的任意紧子集 <span class="tex-math">V</span> 上一致连续. 于是，对任意 <span class="tex-math">\delta &gt; 0</span>，存在 <span class="tex-math">\eta &gt; 0</span>，使得对任意 <span class="tex-math">|x - y| &lt; \eta</span>，都有 <span class="tex-math">|f(x) - f(y)| &lt; \delta</span> (<span class="tex-math">\forall x, y \in V</span>). 于是 (2) 中的积分 <span class="tex-math">\le C\delta</span>. 令 <span class="tex-math">\delta \to 0</span> 即有 <span class="tex-math">f^\varepsilon</span> 在 <span class="tex-math">V</span> 上一致收敛于 <span class="tex-math">f</span>.<span class="exam-errata">（勘误：当 <span class="tex-math">x \in V</span>、<span class="tex-math">y \in B(x,\varepsilon)</span> 时 <span class="tex-math">y</span> 未必属于 <span class="tex-math">V</span>，严格论证应取稍大的紧子集 <span class="tex-math">W \subset U</span> 使 <span class="tex-math">V \subset W^\circ</span>，在 <span class="tex-math">W</span> 上应用一致连续性，并取 <span class="tex-math">0 &lt; \varepsilon&lt; \min\{\eta, \operatorname{dist}(V, \partial W)\}</span> 得 <span class="tex-math">\sup_{x \in V}|f^\varepsilon(x) - f(x)| \le C\delta</span>）</span> <span class="tex-math">\square</span></p>
<p><strong>评分标准：</strong>每一问 <span class="tex-math">15</span> 分.</p>
<p>(1) 计算出差商的积分表达式，<span class="tex-math">4</span> 分. 控制收敛定理条件验证，<span class="tex-math">4</span> 分. 偏导数存在且连续（没写连续，扣 <span class="tex-math">1</span> 分）导出可微性，<span class="tex-math">5</span> 分. 最后的“类似可得”，<span class="tex-math">2</span> 分. 共 <span class="tex-math">15</span> 分. 注意，直接写由被积函数一致收敛于导函数而不验证控制收敛定理条件的话，必须要写明是在被积的那个小球上一致收敛，这是因为 <span class="tex-math">U</span> 不是有界集，只有一致收敛而没用控制收敛定理是不能得出积分收敛的. 如果直接写了 <span class="tex-math">\partial^\alpha f^\varepsilon= \partial^\alpha \eta_\varepsilon* f</span>，至多得 <span class="tex-math">6</span> 分，因为原题要我们证明的就是这个.</p>
<p>(2) 证明 <span class="tex-math">|f^\varepsilon- f|</span> 能被积分平均控制，<span class="tex-math">10</span> 分. 用 Lebesgue 微分定理，<span class="tex-math">5</span> 分. 共 <span class="tex-math">15</span> 分.</p>
<p>(3) <span class="tex-math">f</span> 在任一紧子集上一致连续，<span class="tex-math">5</span> 分. 积分式一致趋于 <span class="tex-math">0</span>，<span class="tex-math">10</span> 分. 共 <span class="tex-math">15</span> 分.</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设可积函数 <span class="tex-math">f \in W^{1,\infty}(\mathbb{R}^n)</span>，<span class="tex-math">f^\varepsilon</span> 是 <span class="tex-math">f</span> 的光滑化函数（定义见试卷第一页）<span class="exam-note">（注：此处指原试题卷第一页，未附于本参考解答中）</span>.（25分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：当 <span class="tex-math">\varepsilon\to 0^+</span> 时，<span class="tex-math">f^\varepsilon</span> 在 <span class="tex-math">\mathbb{R}^n</span> 上一致收敛.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 (1) 中一致收敛的极限函数为 <span class="tex-math">F(x)</span>，证明：<span class="tex-math">F(x)</span> 是 <span class="tex-math">\mathbb{R}^n</span> 中的 Lipschitz 连续函数. 即存在 <span class="tex-math">L &gt; 0</span>，使得对于任何 <span class="tex-math">x, y \in \mathbb{R}^n</span>，成立 <span class="tex-math tex-display">|F(x) - F(y)| \le L|x - y|.</span></p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明：</strong></p>
<p>(1) 对任意 <span class="tex-math">\varepsilon, \delta &gt; 0</span>，直接计算： <span class="tex-math tex-display">\begin{align*}
  |f^\varepsilon(x) - f^\delta(x)|
  &amp;= \left|\frac{1}{\varepsilon^n} \int_{B(0,\varepsilon)} \eta\left(\frac{y}{\varepsilon}\right) f(x - y)\,\mathrm{d}y \; \frac{1}{\delta^n} \int_{B(0,\delta)} \eta\left(\frac{y}{\delta}\right) f(x - y)\,\mathrm{d}y\right| \\
  &amp;= \left|\int_{B(0,1)} \eta(y)\bigl(f(x - \varepsilon y) - f(x - \delta y)\bigr)\,\mathrm{d}y\right| \\
  &amp;\le \int_{B(0,1)} \bigl|\eta(y)\bigl(f(x - \varepsilon y) - f(x - \delta y)\bigr)\bigr|\,\mathrm{d}y.
\end{align*}</span> <span class="exam-errata">（勘误：第一行两积分之间漏写减号“<span class="tex-math">-</span>”）</span></p>
<p>由于 <span class="tex-math">f \in W^{1,\infty}(\mathbb{R}^n)</span>，所以 <span class="tex-math">f \in W^{1,p}_{\mathrm{loc}}(\mathbb{R}^n)</span>. 因此在 <span class="tex-math">\mathbb{R}^n</span> 的任一紧子集上，存在 Hölder 连续函数 <span class="tex-math">f^* = f</span> a.e. 代入上式即有 <span class="tex-math tex-display">|f^\varepsilon(x) - f^\delta(x)| \le \int_{B(0,1)} \bigl|\eta(y)\bigl(f^*(x - \varepsilon y) - f^*(x - \delta y)\bigr)\bigr|\,\mathrm{d}y.</span> 注意到，上面的积分式中的被积函数有控制函数 <span class="tex-math">2\|f\|_{L^\infty} \in L^1(B(0,1))</span>，那么由控制收敛定理，就有 <span class="tex-math tex-display">|f^\varepsilon(x) - f^\delta(x)| \to 0 \quad \text{as } \varepsilon, \delta \to 0</span> 一致地成立.<span class="exam-errata">（勘误：此处有三处疏漏：(i) 引用 Morrey 嵌入需注明取 <span class="tex-math">p &gt; n</span>；(ii) 被积函数的控制函数漏写 <span class="tex-math">\eta(y)</span>（或 <span class="tex-math">\|\eta\|_{L^\infty}</span>），应为 <span class="tex-math">2\|f\|_{L^\infty}\eta(y)</span>；(iii) 仅在任一紧子集上取 Hölder 连续代表元并用控制收敛定理，只能推出逐点收敛，不足以证明在全空间 <span class="tex-math">\mathbb{R}^n</span> 上一致收敛；实际上 <span class="tex-math">f \in W^{1,\infty}(\mathbb{R}^n)</span> 有全局 Lipschitz 连续代表元 <span class="tex-math">f^*</span>，从而 <span class="tex-math">|f^*(x - \varepsilon y) - f^*(x - \delta y)| \le \|Df\|_{L^\infty}|\varepsilon- \delta||y|</span>，直接给出全空间上的一致估计 <span class="tex-math">|f^\varepsilon(x) - f^\delta(x)| \le \|Df\|_{L^\infty}|\varepsilon- \delta|</span>）</span></p>
<p>(2) 根据三角不等式，对任意 <span class="tex-math">x \neq y</span>，有 <span class="tex-math tex-display">|F(x) - F(y)| \le |f^\varepsilon(x) - F(x)| + |f^\varepsilon(y) - F(y)| + |f^\varepsilon(x) - f^\varepsilon(y)|.</span> 因为 <span class="tex-math">f^\varepsilon(x)</span> 一致收敛于 <span class="tex-math">F(x)</span>，所以 <span class="tex-math">F(x)</span> 是连续函数. 而且，此时要证 <span class="tex-math">F</span> 是 Lipschitz 函数，只要证明 <span class="tex-math">f^\varepsilon</span> 是 Lipschitz 函数<span class="exam-note">（注：严格应为关于 <span class="tex-math">\varepsilon</span> 一致 Lipschitz，即下式中的常数与 <span class="tex-math">\varepsilon</span> 无关）</span>.</p>
<p>对任意 <span class="tex-math">x \neq y</span>，有 <span class="tex-math tex-display">|f^\varepsilon(x) - f^\varepsilon(y)| = \left|\int_0^1 Df^\varepsilon(tx + (1 - t)y) \cdot (x - y)\,\mathrm{d}t\right| \le \|Df^\varepsilon\|_{L^\infty}|x - y|.</span> 而 <span class="tex-math">\|Df^\varepsilon\|_{L^\infty} \le \|Df\|_{L^\infty}\|\eta_\varepsilon\|_{L^1} = \|Df\|_{L^\infty}</span>. 所以 <span class="tex-math">\|f^\varepsilon(x) - f^\varepsilon(y)\| \le \|Df\|_{L^\infty}|x - y|</span><span class="exam-errata">（勘误：左边范数符号误写，应为 <span class="tex-math">|f^\varepsilon(x) - f^\varepsilon(y)|</span>）</span>. 所以 <span class="tex-math">f^\varepsilon</span> 是 Lipschitz 函数，Lipschitz 常数是 <span class="tex-math">\|Df\|_{L^\infty}</span>. 进而 <span class="tex-math">|F(x) - F(y)| \le \|Df\|_{L^\infty}|x - y|</span>. 证毕.</p>
<p><strong>评分标准：</strong>本题满分 <span class="tex-math">25</span> 分，第一问 <span class="tex-math">15</span> 分，第二问 <span class="tex-math">10</span> 分.</p>
<p>(1) 第一问算出 <span class="tex-math">|f^\varepsilon- f^\delta|</span> 的估计式，<span class="tex-math">6</span> 分. 利用 Morrey 嵌入把 <span class="tex-math">f</span> 换成 <span class="tex-math">f^*</span>，<span class="tex-math">4</span> 分. 控制收敛定理条件验证，<span class="tex-math">3</span> 分. 得出结论，<span class="tex-math">2</span> 分.</p>
<p>(2) 第二问证明 <span class="tex-math">|f^\varepsilon(x) - f^\varepsilon(y)| \le \|Df^\varepsilon\|_{L^\infty}|x - y|</span>，<span class="tex-math">3</span> 分. <span class="tex-math">\|Df^\varepsilon\|_{L^\infty} \le \|Df\|_{L^\infty}</span>，<span class="tex-math">4</span> 分. 证明 <span class="tex-math">F</span> 是 Lipschitz 函数，<span class="tex-math">3</span> 分.</p>
<p><strong>Remark:</strong> 第一问正确验证 Ascoli–Arzelà 引理条件，证明存在子列一致收敛，得 <span class="tex-math">7</span> 分. 本题不能对 <span class="tex-math">f</span> 用中值定理. 第一问用了的，扣 <span class="tex-math">12</span> 分. 第二问用了的，扣 <span class="tex-math">7</span> 分. 第一问正确证明 a.e. 收敛的，得 <span class="tex-math">7</span> 分. 因为 <span class="tex-math">f</span> 不是连续函数，所以第一问使用第二题 (3) 的，扣 <span class="tex-math">10</span>–<span class="tex-math">12</span> 分. 另外，<span class="tex-math">L^\infty</span> 函数不能由紧支集光滑函数依 <span class="tex-math">L^\infty</span> 范数逼近. 以及，用 <span class="tex-math">L^1</span> 逼近的，中间有一个积分不能做到收敛（注意被积变量！）. 本题不能得出 <span class="tex-math">F</span> 是光滑函数或可微函数，因为这需要导数也一致收敛. 因此本题第二问对 <span class="tex-math">F</span> 用中值定理的，第二问扣 <span class="tex-math">7</span> 分. 注意，中值定理不能直接使用，因为中值定理只对一维成立，所以要么使用“有限增量定理”，要么所取的中值在 <span class="tex-math">x, y</span> 的连线上（这一点，数学分析课本上已经明确提出）.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设 <span class="tex-math">U</span> 是有界连通开集，边界 <span class="tex-math">\partial U \in C^1</span>. 假设 <span class="tex-math">1 \le p \le \infty</span>，函数 <span class="tex-math">u \in W^{1,p}(U)</span>.（20分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>若 <span class="tex-math">Du = 0</span> a.e. in <span class="tex-math">U</span>，证明：存在常数 <span class="tex-math">C</span>，使得 <span class="tex-math">u = C</span> a.e. in <span class="tex-math">U</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明存在仅依赖于 <span class="tex-math">n, p, U</span> 的正常数 <span class="tex-math">C</span>，使得 <span class="tex-math tex-display">\|u - (u)_U\|_{L^p(U)} \le C\|Du\|_{L^p(U)}.</span> 这里 <span class="tex-math">(u)_U := \frac{1}{|U|}\int_U u(x)\,\mathrm{d}x</span>.</p>
</dd>
</dl>
<p><strong>【解答】</strong> <strong>证明：</strong>(1) 设 <span class="tex-math">u^\varepsilon:= \eta_\varepsilon* u \in C^\infty(U_\varepsilon)</span>. 则 <span class="tex-math">Du^\varepsilon= Du * \eta_\varepsilon= 0</span>，所以存在常数 <span class="tex-math">C_\varepsilon</span>，使得 <span class="tex-math">u^\varepsilon= C_\varepsilon</span> in <span class="tex-math">U_\varepsilon</span>.</p>
<p>又因为 <span class="tex-math">C_\varepsilon= \|u^\varepsilon\|_p \le \|u\|_p\|\eta_\varepsilon\|_1 = \|u\|_p</span>，所以 <span class="tex-math">\{C_\varepsilon\}</span> 是一致有界数列，所以存在收敛子列 <span class="tex-math">C_{\varepsilon_i} \to C \in \mathbb{R}</span>. 因为 <span class="tex-math">\|u^\varepsilon- u\|_p \to 0</span>，<span class="tex-math">\|C_\varepsilon- C\|_p \to 0</span>，<span class="tex-math">u^\varepsilon= C_\varepsilon</span>，所以在 <span class="tex-math">U</span> 的任一紧子集上成立 <span class="tex-math">u = C</span> a.e.，进而结论成立.<span class="exam-errata">（勘误：此处有三处疏漏：(i) <span class="tex-math">U</span> 连通不保证 <span class="tex-math">U_\varepsilon</span> 连通，应先取连通开集 <span class="tex-math">V \subset\subset U</span>（或任意紧连通子集）并在 <span class="tex-math">\varepsilon&lt; \operatorname{dist}(V, \partial U)</span> 上得出 <span class="tex-math">u^\varepsilon= C_\varepsilon</span>；(ii) <span class="tex-math">C_\varepsilon</span> 未必非负，且当 <span class="tex-math">p &lt; \infty</span> 时常数函数的 <span class="tex-math">L^p(U_\varepsilon)</span> 范数为 <span class="tex-math">|C_\varepsilon|\,|U_\varepsilon|^{1/p}</span>，应写作 <span class="tex-math">|C_\varepsilon|\,|U_\varepsilon|^{1/p} = \|u^\varepsilon\|_{L^p(U_\varepsilon)} \le \|u\|_{L^p(U)}</span>（<span class="tex-math">p = \infty</span> 时为 <span class="tex-math">|C_\varepsilon| \le \|u\|_{L^\infty(U)}</span>）；(iii) 当 <span class="tex-math">p = \infty</span> 时一般无 <span class="tex-math">\|u^\varepsilon- u\|_{L^\infty} \to 0</span>，应改为利用 <span class="tex-math">u^\varepsilon\to u</span> a.e.（或因 <span class="tex-math">U</span> 有界故 <span class="tex-math">u \in W^{1,1}(U)</span>））</span></p>
<p>(2) 反证法，假设结论不成立，那么对任意正整数 <span class="tex-math">k</span>，存在函数 <span class="tex-math">u_k \in W^{1,p}(U)</span>，使得 <span class="tex-math tex-display">\|u_k - (u_k)_U\|_{L^p(U)} &gt; k\|Du_k\|_{L^p(U)}.</span> 令 <span class="tex-math tex-display">v_k = \frac{u_k - (u_k)_U}{\|u_k - (u_k)_U\|_{L^p(U)}}.</span> 那么 <span class="tex-math tex-display">(v_k)_U = 0, \quad \|v_k\|_{L^p(U)} = 1, \quad \|Dv_k\|_{L^p(U)} &lt; \frac{1}{k}.</span> 所以 <span class="tex-math">\{v_k\}</span> 是 <span class="tex-math">W^{1,p}(U)</span> 中的有界序列，进而由 <span class="tex-math">W^{1,p}(U) \subset\subset L^p(U)</span>，存在子列 <span class="tex-math">v_{k_j}</span> 依 <span class="tex-math">L^p</span> 范数收敛于某个 <span class="tex-math">L^p</span> 函数 <span class="tex-math">v</span>. 因此，<span class="tex-math">(v)_U = 0</span>，<span class="tex-math">\|v\|_{L^p(U)} = 1</span>.</p>
<p>下面证明弱导数 <span class="tex-math">Dv</span> 存在且几乎处处为 <span class="tex-math">0</span>. 为此，对任意 <span class="tex-math">\phi \in C_c^\infty(U)</span>，有 <span class="tex-math tex-display">\int_U v \partial_i \phi\,\mathrm{d}x = \lim_{j \to \infty} \int_U v_{k_j} \partial_i \phi\,\mathrm{d}x = -\lim_{j \to \infty} \int_U \partial_i v_{k_j} \phi\,\mathrm{d}x \le \lim_{j \to \infty} \|Dv_{k_j}\|_p\|\phi\|_{p'} = 0.</span> <span class="exam-errata">（勘误：此处应取绝对值证明 <span class="tex-math">\left|\int_U v \partial_i \phi\,\mathrm{d}x\right| \le 0</span>，才能推出 <span class="tex-math">\int_U v \partial_i \phi\,\mathrm{d}x = 0</span>（亦可对 <span class="tex-math">-\phi</span> 同样应用该不等式））</span></p>
<p>这样才得出 <span class="tex-math">Dv = 0</span> a.e. 从而 <span class="tex-math">v \in W^{1,p}(U)</span>. 此时再据 (1) 知，<span class="tex-math">v</span> a.e. 是常数，从而必然等于其积分平均值，所以 <span class="tex-math">v = 0</span> a.e.，这和 <span class="tex-math">\|v\|_p = 1</span> 矛盾.</p>
<p><strong>评分标准：</strong>本题共 <span class="tex-math">20</span> 分，每小问 <span class="tex-math">10</span> 分.</p>
<p>(1) 第一问证明 <span class="tex-math">u^\varepsilon= C_\varepsilon</span>，<span class="tex-math">4</span> 分. 证明 <span class="tex-math">\{C_\varepsilon\}</span> 是一致有界数列，<span class="tex-math">4</span> 分. 最后的收敛性 argument，<span class="tex-math">2</span> 分. 当然，这一问可以不取子列，但一定需要利用 <span class="tex-math">u^\varepsilon</span> 几乎处处收敛于 <span class="tex-math">u</span>. 如果只写了 <span class="tex-math">u^\varepsilon= C</span>，扣 <span class="tex-math">7</span> 分.</p>
<p>(2) 反证法，作归一化后得到 <span class="tex-math">(v_k)_U = 0</span>，<span class="tex-math">\|v_k\|_{L^p(U)} = 1</span>，<span class="tex-math">\|Dv_k\|_{L^p(U)} &lt; \frac{1}{k}</span>. 得 <span class="tex-math">2</span> 分. 紧嵌入得到 <span class="tex-math">L^p</span> 收敛子序列，<span class="tex-math">3</span> 分，证明 <span class="tex-math">Dv</span> 存在且几乎处处等于 <span class="tex-math">0</span>，<span class="tex-math">3</span> 分. 利用 (1) 导出矛盾，得 <span class="tex-math">2</span> 分. 注意，本题不能由 <span class="tex-math">\|Dv_{k_j}\|_p \to 0</span> 得出 <span class="tex-math">Dv = 0</span> a.e.，因为 <span class="tex-math">Dv</span> 的存在性没有被证明. 即便 <span class="tex-math">Dv_{k_j}</span> 真的能收敛于某个 <span class="tex-math">L^p</span> 函数 <span class="tex-math">w</span>，那么也不一定有 <span class="tex-math">w = Dv</span> a.e.</p>
<p>(3) 此题如果第一问使用第二问的结论，那么必须用其它方法绕过第一问，并正确证明第二问. 事实上的确有其它方法，直接将不等式左边 <span class="tex-math">p</span> 次方，先用光滑函数逼近，再用广义 Minkowski 不等式和中值定理，最后取极限证明. 考试中，只有两位同学利用该方法正确地证明了第二问. 如果用第二问证明第一问，但第二问又没有证出来的，扣 <span class="tex-math">17</span> 分以上.</p>
</dd>
</dl>
</div>
