---
title: "2021 年春季学期微分方程 II（H）期中试卷及参考解答"
---

# 2021 年春季学期微分方程 II（H）期中试卷及参考解答

<div class="exam-links">

[试题](/math/modern-pde/2021-spring-midterm-h) / [答案](/math/modern-pde/2021-spring-midterm-h-answers) / **试题+答案** · [下载 PDF（86 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/modern-pde/pdf/2021-spring-midterm-h-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/modern-pde/latex/2021-spring-midterm-h/2021-spring-midterm-h.tex)

</div>

<div class="exam-body" v-pre>
<p>说明：在试卷正文中，我们始终假定 <span class="tex-math">\Omega\subset\mathbb{R}^n</span> 为有界集且具有 <span class="tex-math">C^1</span> 的边界 <span class="tex-math">\partial\Omega</span>．</p>
<dl class="exam-list">
<dt><span>15 分</span></dt>
<dd>
<p>Recall that for <span class="tex-math">u\in C^1(\bar\Omega)</span> the Gauss-Green theorem states that <span class="tex-math tex-display">\int_\Omega \frac{\partial u}{\partial x_i}dx=\int_{\partial\Omega}u(\nu\cdot e_i)d\sigma, \tag{1}</span> where <span class="tex-math">\nu</span> denotes the unit outward normal to <span class="tex-math">\partial\Omega</span>, <span class="tex-math">e_i</span> denotes the <span class="tex-math">i</span>th coordinate vector of <span class="tex-math">\mathbb{R}^n</span> and <span class="tex-math">d\sigma</span> is the area element on <span class="tex-math">\partial\Omega</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Show that for any <span class="tex-math">u\in W^{1,p}(\Omega)</span>, <span class="tex-math">v\in W^{1,q}(\Omega)</span>, where <span class="tex-math">1&lt;p,q&lt;\infty</span> with <span class="tex-math">\frac1p+\frac1q=1</span>, we have the following Green’s formula <span class="tex-math tex-display">\int_\Omega u\frac{\partial v}{\partial x_i}dx=-\int_\Omega \frac{\partial u}{\partial x_i}v\,dx+\int_{\partial\Omega}uv(\nu\cdot e_i)d\sigma \tag{2}</span> where the value of <span class="tex-math">u,v</span> on the boundary <span class="tex-math">\partial\Omega</span> is viewed as the Trace of <span class="tex-math">u</span> and <span class="tex-math">v</span>.</p>
<p><strong>【解答】</strong> Firstly, for <span class="tex-math">u,v\in C^1(\bar\Omega)</span>, we apply (1) to <span class="tex-math">uv</span> and obtain (2). Then for <span class="tex-math">u\in W^{1,p}(\Omega)</span>, <span class="tex-math">v\in W^{1,q}(\Omega)</span>, there exist <span class="tex-math">u_m,v_\ell\in C^\infty(\bar\Omega)</span> such that <span class="tex-math tex-display">\begin{align*}
u_m &amp;\to u, &amp;&amp;\text{in } W^{1,p}(\Omega),\\
v_\ell &amp;\to v, &amp;&amp;\text{in } W^{1,q}(\Omega).
\end{align*}</span> For each <span class="tex-math">u_m,v_\ell\in C^\infty(\bar\Omega)</span>, there holds <span class="tex-math tex-display">\int_\Omega u_m\frac{\partial v_\ell}{\partial x_i}dx=-\int_\Omega \frac{\partial u_m}{\partial x_i}v_\ell\,dx+\int_{\partial\Omega}u_mv_\ell(\nu\cdot e_i)d\sigma. \tag{4}</span> Let <span class="tex-math">m,\ell\to\infty</span>. We have <span class="tex-math tex-display">\begin{align*}
&amp;\left|\int_\Omega \frac{\partial u_m}{\partial x_i}v_\ell\,dx-\int_\Omega \frac{\partial u}{\partial x_i}v\,dx\right|
\le \int_\Omega\left|\frac{\partial u_m}{\partial x_i}-\frac{\partial u}{\partial x_i}\right||v_\ell|dx+\int_\Omega\left|\frac{\partial u}{\partial x_i}(v_\ell-v)\right|dx\\
&amp;\qquad\le \|u_{m,x_i}-u_{x_i}\|_{L^p(\Omega)}\|v_\ell\|_{L^q(\Omega)}+\|u_{x_i}\|_{L^p(\Omega)}\|v_\ell-v\|_{L^q(\Omega)}\\
&amp;\qquad\to 0,\qquad \text{as } m,\ell\to\infty.
\end{align*}</span> Similarly, <span class="tex-math tex-display">\int_\Omega u_m\frac{\partial v_\ell}{\partial x_i}dx\quad\to\quad\int_\Omega u\frac{\partial v}{\partial x_i}dx</span> as <span class="tex-math">m,\ell\to\infty</span>. For the last term of (4), by Hölder inequality and Trace inequality <span class="tex-math tex-display">\begin{align*}
&amp;\left|\int_{\partial\Omega}u_mv_\ell(\nu\cdot e_i)d\sigma-\int_{\partial\Omega}uv(\nu\cdot e_i)d\sigma\right|\le\int_{\partial\Omega}|u_mv_\ell-uv|d\sigma\\
&amp;\le\int_{\partial\Omega}\left(|u_m||v_\ell-v|+|u_m-u||v|\right)d\sigma\\
&amp;\le\|Tu_m\|_{L^p(\partial\Omega)}\|Tv_\ell-Tv\|_{L^q(\partial\Omega)}+\|Tu_m-Tu\|_{L^p(\partial\Omega)}\|Tv\|_{L^q(\partial\Omega)}\\
&amp;\le C\|u_m\|_{W^{1,p}(\Omega)}\|v_\ell-v\|_{W^{1,q}(\Omega)}+C\|u_m-u\|_{W^{1,p}(\Omega)}\|v\|_{W^{1,q}(\Omega)}\\
&amp;\to 0
\end{align*}</span> as <span class="tex-math">m,\ell\to\infty</span>. Therefore, letting <span class="tex-math">m,\ell\to\infty</span> in (4) we obtain (2) for <span class="tex-math">u\in W^{1,p}(\Omega)</span>, <span class="tex-math">v\in W^{1,q}(\Omega)</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Similarly, we have <span class="tex-math tex-display">\int_\Omega u\Delta v\,dx=-\int_\Omega\langle Du,Dv\rangle dx+\int_{\partial\Omega}u\frac{\partial v}{\partial\nu}d\sigma \tag{3}</span> for any <span class="tex-math">u,v\in H^2(\Omega)</span>.</p>
<p><strong>【解答】</strong> For <span class="tex-math">u,v\in H^2(\Omega)</span>, we have <span class="tex-math">v_{x_i}=\frac{\partial v}{\partial x_i}\in H^1(\Omega)</span>. Then the trace of <span class="tex-math">v_{x_i}</span> on <span class="tex-math">\partial\Omega</span> is well defined and belongs to <span class="tex-math">L^2(\partial\Omega)</span>. Replacing <span class="tex-math">v</span> by <span class="tex-math">v_{x_i}</span> in (2), we have <span class="tex-math tex-display">\int_\Omega u\frac{\partial^2 v}{\partial x_i^2}dx=-\int_\Omega\frac{\partial u}{\partial x_i}\frac{\partial v}{\partial x_i}dx+\int_{\partial\Omega}u\frac{\partial v}{\partial x_i}(\nu\cdot e_i)d\sigma. \tag{5}</span> Then (3) follows from taking the sum of <span class="tex-math">i</span> from <span class="tex-math">1</span> to <span class="tex-math">n</span> in (5) and noting that <span class="tex-math tex-display">\frac{\partial v}{\partial\nu}=\langle Dv,\nu\rangle=\Big\langle\sum_{i=1}^n\frac{\partial v}{\partial x_i}e_i,\nu\Big\rangle.</span></p>
</dd>
</dl>
</dd>
<dt><span>15 分</span></dt>
<dd>
<p>For <span class="tex-math">2\le p&lt;\infty</span>, apply the Green’s formula (2) to prove the interpolation inequality <span class="tex-math tex-display">\|Du\|^2_{L^p(\Omega)}\le C\|u\|_{L^p(\Omega)}\|D^2u\|_{L^p(\Omega)} \tag{6}</span> for <span class="tex-math">u\in W^{2,p}_0(\Omega)</span>, where <span class="tex-math">C&gt;0</span> is a constant independent of <span class="tex-math">u</span>.</p>
<p><strong>【解答】</strong> For <span class="tex-math">u\in W^{2,p}_0(\Omega)</span>, where <span class="tex-math">2\le p&lt;\infty</span>, we have <span class="tex-math">Du\in L^p(\Omega)</span> and <span class="tex-math">Du|Du|^{p-2}\in L^q(\Omega)</span> where <span class="tex-math">\frac1p+\frac1q=1</span>. Apply Green’s formula (2), we have <span class="tex-math tex-display">\begin{align*}
\int_\Omega|Du|^pdx&amp;=\sum_{i=1}^n\int_\Omega\langle u_{x_i},u_{x_i}|Du|^{p-2}\rangle dx\\
&amp;=-\sum_{i=1}^n\int_\Omega uD_{x_i}\left(u_{x_i}|Du|^{p-2}\right)dx+\int_{\partial\Omega}uu_{x_i}|Du|^{p-2}(\nu\cdot e_i)d\sigma. \tag{7}
\end{align*}</span> The second term on the right hand side of (7) vanishes since <span class="tex-math">u\in W^{2,p}_0(\Omega)</span> implies that the Trace of <span class="tex-math">u</span> vanishes on the boundary <span class="tex-math">\partial\Omega</span> and the trace inequality implies <span class="tex-math tex-display">\begin{align*}
\left|\int_{\partial\Omega}uu_{x_i}|Du|^{p-2}(\nu\cdot e_i)d\sigma\right|&amp;\le\int_{\partial\Omega}|u||Du|^{p-1}d\sigma\\
&amp;\le\|Tu\|_{L^p(\partial\Omega)}\|T(Du)\|^{p-1}_{L^p(\partial\Omega)}\\
&amp;\le C\|Tu\|_{L^p(\partial\Omega)}\|u\|^{p-1}_{W^{2,p}(\Omega)}=0. \tag{8}
\end{align*}</span> On the other hand, for <span class="tex-math">u\in W^{2,p}_0(\Omega)</span> we have（similar with Evans 书第 5 章习题 18） <span class="tex-math tex-display">\begin{align*}
\sum_{i=1}^nD_{x_i}\left(u_{x_i}|Du|^{p-2}\right)&amp;=\Delta u|Du|^{p-2}+(p-2)\sum_{i=1}^nu_{x_i}|Du|^{p-3}D_{x_i}|Du|\\
&amp;=\Delta u|Du|^{p-2}+(p-2)\sum_{i=1}^nu_{x_i}|Du|^{p-4}\langle Du,D_{x_i}Du\rangle \tag{9}
\end{align*}</span> Using (8), (9) and applying the generalized Hölder inequality to (7) imply that <span class="tex-math tex-display">\begin{align*}
\int_\Omega|Du|^pdx&amp;\le C\int_\Omega|u||D^2u||Du|^{p-2}dx\\
&amp;\le C\left(\int_\Omega|u|^pdx\right)^{1/p}\left(\int_\Omega|Du|^pdx\right)^{1/p}\left(\int_\Omega|Du|^pdx\right)^{\frac{p-2}{p}}
\end{align*}</span> <span class="exam-errata">（勘误：上式第二个因子原文作 <span class="tex-math">|Du|^p</span>，应为 <span class="tex-math">|D^2 u|^p</span>）</span> which is equivalent to (6).</p>
</dd>
<dt><span>15 分</span></dt>
<dd>
<p>Show that <span class="tex-math">H^1(\mathbb{R}^n)=H^1_0(\mathbb{R}^n)</span>.</p>
<p><strong>【解答】</strong> Let <span class="tex-math">\xi\in C^\infty(\mathbb{R}_+)</span> be a cut-off function satisfying (see e.g., §5.5 in Evans) <span class="tex-math tex-display">\xi(t)\equiv1\ \ \text{if } 0\le t\le1,\qquad \xi(t)=0\ \text{if } t\ge2,\qquad 0\le\xi\le1</span> and the derivative <span class="tex-math">|\xi'(t)|\le C</span>. Let <span class="tex-math">u\in H^1(\mathbb{R}^n)</span>.</p>
<p><u>Step 1.</u> We consider <span class="tex-math">u^{(R)}(x)=u(x)\xi(|x|/R)</span>, which vanishes on <span class="tex-math">\{|x|&gt;2R\}</span> and still belongs to <span class="tex-math">H^1(\mathbb{R}^n)</span>. Leibniz’s formula implies <span class="tex-math tex-display">u^{(R)}_{x_i}(x)=u_{x_i}(x)\xi\Big(\frac{|x|}{R}\Big)+u(x)\xi'\Big(\frac{|x|}{R}\Big)\frac{x_i}{|x|R}.</span> <span class="tex-math tex-display">\begin{align*}
\|u^{(R)}-u\|^2_{H^1(\mathbb{R}^n)}&amp;=\int_{\mathbb{R}^n}|u^{(R)}-u|^2dx+\sum_{i=1}^n\int_{\mathbb{R}^n}|u^{(R)}_{x_i}-u_{x_i}|^2dx\\
&amp;=\int_{|x|&gt;R}|u^{(R)}-u|^2dx+\sum_{i=1}^n\int_{|x|&gt;R}|u^{(R)}_{x_i}-u_{x_i}|^2dx\\
&amp;\le C\int_{|x|&gt;R}\left(|u|^2+|Du|^2\right)dx\ \to\ 0
\end{align*}</span> as <span class="tex-math">R\to\infty</span> since <span class="tex-math">u\in H^1(\mathbb{R}^n)</span>.</p>
<p><u>Step 2.</u> Next, we consider mollification of <span class="tex-math">u^{(R)}(x)</span>: <span class="tex-math tex-display">u^{(R)}_\varepsilon(x)=[\eta_\varepsilon*u^{(R)}](x),</span> where <span class="tex-math">\eta_\varepsilon</span> is the mollifier (see Appendix C.5 of Evans book). Then 定理 1 in §5.3 of Evans book implies that <span class="tex-math">u^{(R)}_\varepsilon(x)\in C^\infty_c(\mathbb{R}^n)</span> and converges to <span class="tex-math">u^{(R)}(x)</span> as <span class="tex-math">\varepsilon\to0</span> in <span class="tex-math">H^1(V)</span> for any compact subset <span class="tex-math">V\subset\subset\mathbb{R}^n</span>.</p>
<p>For any small <span class="tex-math">\delta&gt;0</span>, we first choose a large <span class="tex-math">k\in\mathbb{N}</span> such that <span class="tex-math">\|u^{(k)}-u\|_{H^1}&lt;\delta/2</span>, then choose a small <span class="tex-math">\varepsilon=\varepsilon(k)</span> such that <span class="tex-math">\|u^{(k)}_{\varepsilon(k)}-u^{(k)}\|_{H^1}&lt;\delta/2</span>. Then <span class="tex-math">u_k(x):=u^{(k)}_{\varepsilon(k)}(x)\in C^\infty_c(\mathbb{R}^n)</span> is a sequence of functions in <span class="tex-math">C^\infty_c(\mathbb{R}^n)</span> converging to <span class="tex-math">u\in H^1(\mathbb{R}^n)</span>. By definition, this means that <span class="tex-math">H^1(\mathbb{R}^n)=H^1_0(\mathbb{R}^n)</span>.</p>
<p><u>注：</u>也可先做磨光，再取截断，即 Step 2 与 Step 1 次序可交换．</p>
</dd>
<dt><span>20 分</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>叙述 Sobolev inequality for <span class="tex-math">p&gt;n</span>.</p>
<p><strong>【解答】</strong> Let <span class="tex-math">\Omega</span> be a bounded open set with a <span class="tex-math">C^1</span> boundary <span class="tex-math">\partial\Omega</span>. Assume <span class="tex-math">u\in W^{1,p}(\Omega)</span> for <span class="tex-math">n&gt;p</span><span class="exam-errata">（勘误：原文作 <span class="tex-math">n&gt;p</span>，应为 <span class="tex-math">p&gt;n</span>）</span>. Then <span class="tex-math">u</span> has a continuous version, still denoted by <span class="tex-math">u</span>, satisfying <span class="tex-math tex-display">\|u\|_{C^{0,\gamma}(\bar\Omega)}\le C\|u\|_{W^{1,p}(\Omega)}</span> for some constant <span class="tex-math">C=C(n,p,\Omega)</span>, where <span class="tex-math">\gamma=1-n/p</span>.</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>叙述 Rellich-Kondrachov Compactness Theorem 定理内容</p>
<p><strong>【解答】</strong> Let <span class="tex-math">\Omega</span> be a bounded open set with a <span class="tex-math">C^1</span> boundary <span class="tex-math">\partial\Omega</span>. Suppose <span class="tex-math">1\le p&lt;n</span>. Then <span class="tex-math">W^{1,p}(\Omega)\subset\subset L^q(\Omega)</span> for each <span class="tex-math">1\le q&lt;p^*</span>.</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>Applying the fact <span class="tex-math">W^{1,p}(\Omega)\subset\subset L^p(\Omega)</span>, <span class="tex-math">1\le p\le\infty</span> to show <span class="tex-math">W^{2,p}(\Omega)\subset\subset W^{1,p}(\Omega)</span>.</p>
<p><strong>【解答】</strong> Let <span class="tex-math">\{u_m\}_{m=1}^\infty</span> be a bounded sequence in <span class="tex-math">W^{2,p}(\Omega)</span>. We need to show that a subsequence <span class="tex-math">\{u_{m_j}\}_{j=1}^\infty\subset\{u_m\}_{m=1}^\infty</span> converges to a function <span class="tex-math">u</span> in <span class="tex-math">W^{1,p}(\Omega)</span>. Since both <span class="tex-math">\{u_m\}_{m=1}^\infty</span> and <span class="tex-math">\{D^\alpha u_m\}_{m=1}^\infty</span> are bounded in <span class="tex-math">W^{1,p}(\Omega)</span>, where <span class="tex-math">\alpha</span> is a multi-index with <span class="tex-math">|\alpha|=1</span>, the compactness of <span class="tex-math">W^{1,p}(\Omega)\subset\subset L^p(\Omega)</span> implies that, after passing to a subsequence, <span class="tex-math tex-display">\begin{align*}
u_m&amp;\to u, &amp;&amp;\text{in } L^p(\Omega)\\
D^\alpha u_m&amp;\to v_\alpha, &amp;&amp;\text{in } L^p(\Omega)
\end{align*}</span> as <span class="tex-math">m\to\infty</span>. We claim that <span class="tex-math">v_\alpha</span> is the weak derivative of <span class="tex-math">u</span>. Indeed, for each test function <span class="tex-math">\phi\in C^\infty_c(\Omega)</span>, we have <span class="tex-math tex-display">\int_\Omega u_mD^\alpha\phi\,dx=-\int_\Omega D^\alpha u_m\phi</span> for each <span class="tex-math">m=1,2,\cdots</span>. Letting <span class="tex-math">m\to\infty</span> yields that <span class="tex-math tex-display">\int_\Omega uD^\alpha\phi\,dx=-\int_\Omega v_\alpha\phi.</span> So we conclude that <span class="tex-math">v_\alpha=D^\alpha u</span> is the weak derivative of <span class="tex-math">u</span>. In particular, we have that (after passing to a subsequence) <span class="tex-math">u_m\to u</span> in <span class="tex-math">W^{1,p}(\Omega)</span>.</p>
</dd>
</dl>
</dd>
<dt><span>15 分</span></dt>
<dd>
<p>Show that there exists a constant <span class="tex-math">C&gt;0</span> depending on <span class="tex-math">\Omega</span>, <span class="tex-math">n</span> and <span class="tex-math">1\le p&lt;\infty</span> such that <span class="tex-math tex-display">\|u\|_{W^{1,p}(\Omega)}\le C\left(\|Du\|_{L^p(\Omega)}+\|Tu\|_{L^p(\partial\Omega)}\right)</span> for any <span class="tex-math">u\in W^{1,p}(\Omega)</span>, where <span class="tex-math">T:W^{1,p}(\Omega)\to L^p(\partial\Omega)</span> denotes the trace operator.</p>
<p><strong>【解答】</strong> We argue by contradiction. Were the stated estimate false, for each integer <span class="tex-math">k=1,\cdots</span>, there would exist a function <span class="tex-math">u_k\in W^{1,p}(\Omega)</span> satisfying <span class="tex-math tex-display">\|u_k\|_{W^{1,p}(\Omega)}\ge k\left(\|Du_k\|_{L^p(\Omega)}+\|Tu_k\|_{L^p(\partial\Omega)}\right).</span> We normalize <span class="tex-math">u_k</span> by considering <span class="tex-math">v_k=u_k(\|u_k\|_{W^{1,p}(\Omega)})^{-1}</span>. Then <span class="tex-math tex-display">\|v_k\|_{W^{1,p}(\Omega)}=1,\quad \|Dv_k\|_{L^p(\Omega)}\le1/k\to0,\quad \|Tv_k\|_{L^p(\partial\Omega)}\le1/k\to0 \tag{10}</span> <u>Step 1.</u> The compactness of <span class="tex-math">W^{1,p}(\Omega)\subset\subset L^p(\Omega)</span> implies that there exists a subsequence <span class="tex-math">\{v_{k_j}\}_{j=1}^\infty</span> of <span class="tex-math">\{v_k\}_{k=1}^\infty</span> and a function <span class="tex-math">v\in L^p(\Omega)</span> such that <span class="tex-math tex-display">v_{k_j}\to v\qquad\text{in } L^p(\Omega).</span> Moreover, for each <span class="tex-math">\phi\in C^\infty_c(\Omega)</span>, <span class="tex-math tex-display">\int_\Omega v\phi_{x_i}dx=\lim_{k_j\to\infty}\int_\Omega v_{k_j}\phi_{x_i}dx=-\lim_{k_j\to\infty}\int_\Omega v_{k_j,x_i}\phi\,dx=0.</span> Consequently <span class="tex-math">v\in W^{1,p}(\Omega)</span> with <span class="tex-math">Dv=0</span> a.e. and <span class="tex-math tex-display">\begin{align*}
\|v\|^p_{L^p(\Omega)}&amp;=\lim_{k_j\to\infty}\|v_{k_j}\|^p_{L^p(\Omega)}\\
&amp;=\lim_{k_j\to\infty}\left(\|v_k\|^p_{W^{1,p}(\Omega)}-\int_\Omega|Dv_k|^pdx\right)=1.
\end{align*}</span> <u>Step 2.</u> On the other hand, <span class="tex-math tex-display">\begin{align*}
\|Tv-Tv_{k_j}\|^p_{L^p(\partial\Omega)}&amp;\le C\|v-v_{k_j}\|^p_{W^{1,p}(\Omega)}\\
&amp;=C\left(\|v-v_{k_j}\|^p_{L^p(\Omega)}+\|Dv-Dv_{k_j}\|^p_{L^p(\Omega)}\right)\\
&amp;=C\left(\|v-v_{k_j}\|^p_{L^p(\Omega)}+\|Dv_{k_j}\|^p_{L^p(\Omega)}\right)\\
&amp;\to0,\qquad\text{as } k_j\to\infty.
\end{align*}</span> This together with the third inequality of (10) implies that <span class="tex-math">Tv=0</span>. Since <span class="tex-math">v\in W^{1,p}(\Omega)</span> and <span class="tex-math">\partial\Omega</span> is <span class="tex-math">C^1</span>, <span class="tex-math">Tv=0</span> implies that <span class="tex-math">v\in W^{1,p}_0(\Omega)</span>. Then by Poincaré inequality we have <span class="tex-math">\|v\|_{L^p(\Omega)}\le C\|Dv\|_{L^p(\Omega)}=0</span>, contradicting with <span class="tex-math">\|v\|_{L^p(\Omega)}=1</span>.</p>
</dd>
<dt><span>15 分</span></dt>
<dd>
<p>Consider the bilinear form <span class="tex-math tex-display">B[u,v]=\int_\Omega\left(\sum_{i,j=1}^na^{ij}u_{x_i}v_{x_j}+\sum_{i=1}^nb^iu_{x_i}v+cuv\right)dx</span> for <span class="tex-math">u,v\in H^1_0(\Omega)</span>, where <span class="tex-math">a^{ij},b^i,c\in L^\infty(\Omega)</span>, <span class="tex-math">a^{ij}=a^{ji}</span> and <span class="tex-math">(a^{ij}(x))\ge\theta I&gt;0</span> a.e. <span class="tex-math">x\in\Omega</span>. Prove that there exist constants <span class="tex-math">\alpha,\beta&gt;0</span> and <span class="tex-math">\gamma\ge0</span> such that <span class="tex-math tex-display">\begin{align*}
|B[u,v]|&amp;\le\alpha\|u\|_{H^1_0(\Omega)}\|v\|_{H^1_0(\Omega)}, \qquad\text{(11)}\\
\beta\|u\|^2_{H^1_0(\Omega)}&amp;\le B[u,u]+\gamma\|u\|^2_{L^2(\Omega)}. \qquad\text{(12)}
\end{align*}</span> for all <span class="tex-math">u,v\in H^1_0(\Omega)</span>.</p>
<p><strong>【解答】</strong> See Theorem 2 in §6.2 of Evans book</p>
</dd>
<dt><span>15 分</span></dt>
<dd>
<p>Let <span class="tex-math tex-display">Lu=-\sum_{i,j=1}^n\left(a^{ij}(x)u_{x_i}\right)_{x_j}+c(x)u, \tag{13}</span> where <span class="tex-math">a^{ij},c\in L^\infty(\Omega)</span>, <span class="tex-math">a^{ij}=a^{ji}</span> and <span class="tex-math">(a^{ij}(x))\ge\theta I&gt;0</span> a.e. <span class="tex-math">x\in\Omega</span>.</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>Show that there exists a constant <span class="tex-math">\mu\ge0</span> such that for each <span class="tex-math">f\in H^{-1}(\Omega)</span> and <span class="tex-math">g\in H^1(\Omega)</span>, the boundary-value problem <span class="tex-math tex-display">\begin{cases}
Lu=f &amp; \text{in } \Omega\\
u=g &amp; \text{on } \Omega,
\end{cases} \tag{14}</span> <span class="exam-errata">（勘误：式 (14) 边界条件原文作 on <span class="tex-math">\Omega</span>，应为 on <span class="tex-math">\partial\Omega</span>）</span> has a unique weak solution <span class="tex-math">u\in H^1(\Omega)</span>, provided that <span class="tex-math">c(x)\ge-\mu</span>, <span class="tex-math">x\in\Omega</span>.</p>
<p><strong>【解答】</strong> <u>Step 1.</u> Let <span class="tex-math tex-display">B[u,v]=\int_\Omega\left(\sum_{i,j=1}^na^{ij}u_{x_i}v_{x_j}+cuv\right)dx</span> be the bilinear form w.r.t the operator (13). From the proof of (12), we see that <span class="tex-math tex-display">\theta\|Du\|^2_{L^2}\le B[u,u]-\int_\Omega c(x)u^2dx</span> If <span class="tex-math">c(x)\ge0</span>, then <span class="tex-math">\theta\|Du\|^2_{L^2}\le B[u,u]</span>. If <span class="tex-math">\mu_0=-\inf_{x\in\Omega}c(x)&gt;0</span>, then <span class="tex-math tex-display">\begin{align*}
\theta\|Du\|^2_{L^2}&amp;\le B[u,u]-\int_\Omega c(x)u^2dx\\
&amp;\le B[u,u]+\mu_0\|u\|^2_{L^2}\\
&amp;\le B[u,u]+\mu_0c_0\|Du\|^2_{L^2},
\end{align*}</span> where we used the Poincaré inequality <span class="tex-math tex-display">\|u\|_{L^2(\Omega)}\le c_0\|Du\|_{L^2(\Omega)} \tag{15}</span> for <span class="tex-math">u\in H^1_0(\Omega)</span>. When <span class="tex-math">\mu_0</span> satisfies <span class="tex-math">\theta&gt;\mu_0c_0</span>, then <span class="tex-math tex-display">B[u,u]\ \ge\ (\theta-\mu_0c_0)\|Du\|^2_{L^2}\ \ge\ \frac{\theta-\mu_0c_0}{1+c_0}\|u\|^2_{H^1_0(\Omega)}.</span> Therefore, for any constant <span class="tex-math">\mu</span> satisfying <span class="tex-math">\theta&gt;\mu c_0</span>, the bilinear form <span class="tex-math">B[u,v]</span> satisfies the condition of Lax-Milgram theorem, provided that <span class="tex-math">c(x)\ge-\mu</span>.</p>
<p><u>Step 2.</u> Let <span class="tex-math">\tilde u=u-g</span>. The problem (14) is equivalent to <span class="tex-math tex-display">\begin{cases}
L\tilde u=f-Lg &amp; \text{in } \Omega\\
\tilde u=0 &amp; \text{on } \Omega.
\end{cases} \tag{16}</span> <span class="exam-errata">（勘误：式 (16) 边界条件原文作 on <span class="tex-math">\Omega</span>，应为 on <span class="tex-math">\partial\Omega</span>）</span> Note that <span class="tex-math">f-Lg\in H^{-1}(\Omega)</span>. The Lax-Milgram theorem implies that there exists a unique weak solution <span class="tex-math">\tilde u\in H^1_0(\Omega)</span> to the problem (16). In particular, <span class="tex-math">u=\tilde u+g\in H^1(\Omega)</span> is the unique weak solution to the problem (14).</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>Show that the solution <span class="tex-math">u\in H^1(\Omega)</span> in (a) satisfies <span class="tex-math tex-display">\|u\|_{H^1(\Omega)}\le C\left(\|g\|_{H^1(\Omega)}+\|f\|_{H^{-1}(\Omega)}\right).</span></p>
<p><strong>【解答】</strong> From the energy estimate in (a), <span class="tex-math tex-display">\begin{align*}
\frac{\theta-\mu c_0}{1+c_0}\|\tilde u\|^2_{H^1}&amp;\le B[\tilde u,\tilde u]=\langle f-Lg,\tilde u\rangle\\
&amp;\le\|f-Lg\|_{H^{-1}(\Omega)}\|\tilde u\|_{H^1_0}\\
&amp;\le C\left(\|f\|_{H^{-1}}+\|g\|_{H^1}\right)\|\tilde u\|_{H^1_0}.
\end{align*}</span> This implies that <span class="tex-math tex-display">\|u\|_{H^1}=\|\tilde u+g\|_{H^1}\le C\left(\|f\|_{H^{-1}}+\|g\|_{H^1}\right).</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
