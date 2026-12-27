---
pageClass: material-page
title: "微分几何（H）第九次作业"
---

# 微分几何（H）第九次作业

<div class="exam-links">

[全部资料](/materials/) · [微分几何](/math/differential-geometry/) · [下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/guides/pdf/geometry.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/guides/geometry.tex)

</div>

> **专题练习**　曲面上的标架、测地挠率和测地圆盘的周长与面积。 据作业附页重排，部分题目与期末回忆版重合。

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：这组作业附在<a href="../math/differential-geometry/2024-fall-final-h">2024 年秋季期末回忆版</a>之后。第二题中测地挠率的定义与第（i）问矩阵中的符号有出入，请留意法向量导数的符号。）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>回忆悬链面有如下的参数表示 <span class="tex-math tex-display">r(u, v) = (\cosh u \cos v, \cosh u \sin v, u), \quad u \in \mathbb{R}, \quad v \in (0, 2\pi).</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>求悬链面上经线（即 <span class="tex-math">u</span>-线）和纬线（即 <span class="tex-math">v</span>-线）的测地曲率；经线和纬线是否为测地线？</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>设曲线 <span class="tex-math">C \colon r(s) = r(u(s), v(s))</span> 为悬链面上一条测地线，与经线的夹角为 <span class="tex-math">\theta(s)</span>（定向为从 <span class="tex-math">r_u</span> 到 <span class="tex-math">r'(s)</span>，即若有 <span class="tex-math">(r_u, r'(s), \mathbf{n}) &gt; 0</span>，则 <span class="tex-math">\theta(s) &gt; 0</span>）。试判断 <span class="tex-math">\cosh u(s) \sin \theta(s)</span> 沿着曲线 <span class="tex-math">C</span> 是否为常数，并说明理由。</p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>给定一般的旋转面 <span class="tex-math tex-display">r(u, v) = (f(u)\cos v, f(u)\sin v, g(u)), \quad f &gt; 0, \quad u \in \mathbb{R}, \quad v \in (0, 2\pi).</span> 考虑其上一条测地线 <span class="tex-math">C \colon r(s) = r(u(s), v(s))</span>，与经线的夹角为 <span class="tex-math">\theta(s)</span>。试判断 <span class="tex-math">f(u(s)) \sin \theta(s)</span> 沿着曲线 <span class="tex-math">C</span> 是否为常数，并说明理由。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">M</span> 为 <span class="tex-math">\mathbb{E}^3</span> 中正则曲面，<span class="tex-math">\alpha(s) = r(u(s), v(s))</span> 为 <span class="tex-math">M</span> 上一条正则曲线，<span class="tex-math">s</span> 为弧长参数。记 <span class="tex-math">\mathbf{t}(s) = \alpha'(s)</span> 为曲线的切向量，<span class="tex-math">\mathbf{h}(s) \in T_{\alpha(s)}M</span> 为曲面在 <span class="tex-math">\alpha(s)</span> 点处与 <span class="tex-math">\mathbf{t}(s)</span> 正交的单位切向量，且 <span class="tex-math">\{\mathbf{t}(s), \mathbf{h}(s)\}</span> 与曲面的定向相同，即 <span class="tex-math">\mathbf{t}(s) \wedge \mathbf{h}(s) = \mathbf{n}(s)</span>，其中 <span class="tex-math">\mathbf{n}(s)</span> 为曲面 <span class="tex-math">M</span> 在 <span class="tex-math">\alpha(s)</span> 处的单位法向量。定义曲线 <span class="tex-math">\alpha(s) \subset M</span> 在 <span class="tex-math">\alpha(s)</span> 处的测地挠率为 <span class="tex-math tex-display">\tau_g(s) = \left\langle \frac{\mathrm{d}\mathbf{n}}{\mathrm{d}s}, \mathbf{h}(s) \right\rangle.</span></p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明 <span class="tex-math tex-display">\frac{\mathrm{d}}{\mathrm{d}s}
            \begin{pmatrix}
                \mathbf{t} \\ \mathbf{h} \\ \mathbf{n}
            \end{pmatrix}
            =
            \begin{pmatrix}
                0 &amp; k_g &amp; k_n \\
                -k_g &amp; 0 &amp; \tau_g \\
                -k_n &amp; -\tau_g &amp; 0
            \end{pmatrix}
            \begin{pmatrix}
                \mathbf{t} \\ \mathbf{h} \\ \mathbf{n}
            \end{pmatrix}.</span></p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>记 <span class="tex-math">\mathcal{W}_s \colon T_{\alpha(s)}M \to T_{\alpha(s)}M</span> 为曲面在 <span class="tex-math">\alpha(s)</span> 点处 Weingarten 变换，说明 <span class="tex-math tex-display">\frac{\mathrm{d}\mathbf{n}}{\mathrm{d}s} = -\mathcal{W}_s\left(\frac{\mathrm{d}\alpha}{\mathrm{d}s}\right).</span></p>
</dd>
<dt><span>(iii)</span></dt>
<dd>
<p>设 <span class="tex-math">\kappa_1(s), \kappa_2(s)</span> 为曲面在 <span class="tex-math">\alpha(s)</span> 点处的主曲率，<span class="tex-math">e_1(s), e_2(s)</span> 为对应的单位正交主方向，且 <span class="tex-math">\{e_1, e_2, \mathbf{n}\}</span> 为正定向（即 <span class="tex-math">\mathbf{n} = e_1 \wedge e_2</span>）。若 <span class="tex-math">e_1</span> 与 <span class="tex-math">\mathbf{t}</span> 的夹角为 <span class="tex-math">\varphi</span>（定向为从 <span class="tex-math">e_1</span> 到 <span class="tex-math">\mathbf{t}</span>，即若有 <span class="tex-math">(e_1, \mathbf{t}, \mathbf{n}) &gt; 0</span>，则 <span class="tex-math">\varphi &gt; 0</span>），证明 <span class="tex-math tex-display">\tau_g = (\kappa_1 - \kappa_2)\cos\varphi\sin\varphi.</span></p>
</dd>
<dt><span>(iv)</span></dt>
<dd>
<p>证明曲线 <span class="tex-math">\alpha(s)</span> 为曲面 <span class="tex-math">M</span> 上的曲率线当且仅当其测地挠率 <span class="tex-math">\tau_g</span> 恒为零。</p>
</dd>
<dt><span>(v)</span></dt>
<dd>
<p>设 <span class="tex-math">e_1(s), \mathbf{t}(s)</span> 为沿着曲线 <span class="tex-math">\alpha(s)</span> 的光滑切向量场，定义如 (iii)。证明 <span class="tex-math tex-display">\left\langle \frac{D\mathbf{t}}{\mathrm{d}s}, \mathbf{n} \wedge \mathbf{t} \right\rangle - \left\langle \frac{De_1}{\mathrm{d}s}, \mathbf{n} \wedge e_1 \right\rangle = \frac{\mathrm{d}\varphi}{\mathrm{d}s}.</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>设 <span class="tex-math">r = r(\rho, \theta)</span> 为正则曲面 <span class="tex-math">M</span> 在 <span class="tex-math">p \in M</span> 点附近的测地极坐标系，其中 <span class="tex-math">\rho &lt; \varepsilon_0</span>，<span class="tex-math">\varepsilon_0</span> 充分小。对 <span class="tex-math">t \in (0, \varepsilon_0)</span>，记 <span class="tex-math">S_t(p)</span> 为以 <span class="tex-math">p</span> 点为心、半径为 <span class="tex-math">t</span> 的测地圆；其包围的区域 <span class="tex-math">B_t(p)</span> 称为半径为 <span class="tex-math">t</span> 的测地圆盘。设 <span class="tex-math">L_t, A_t</span> 分别为 <span class="tex-math">S_t(p)</span> 的周长和 <span class="tex-math">B_t(p)</span> 的面积。</p>
<dl class="exam-list">
<dt><span>(i)</span></dt>
<dd>
<p>证明当 <span class="tex-math">t</span> 很小时，有下式成立 <span class="tex-math tex-display">\begin{align*}
            L_t &amp;= 2\pi t - \frac{\pi}{3} t^3 K(p) + o(t^4), \\
            A_t &amp;= \pi t^2 - \frac{\pi}{12} t^4 K(p) + o(t^4),
\end{align*}</span> 以及 <span class="tex-math tex-display">4\pi A_t - L_t^2 = \pi^2 t^4 K(p) + o(t^4),</span> 其中 <span class="tex-math">K(p)</span> 为曲面在 <span class="tex-math">p</span> 点处的高斯曲率，<span class="tex-math">o(t^4)</span> 为无穷小量，即 <span class="tex-math">\lim_{t \to 0} o(t^4)/t^4 = 0</span>。 （提示：考虑 <span class="tex-math">\sqrt{G}</span> 的泰勒展开。）</p>
</dd>
<dt><span>(ii)</span></dt>
<dd>
<p>若曲面 <span class="tex-math">M</span> 具有常高斯曲率 <span class="tex-math">K \equiv 0, 1,\text{ or }-1</span>，请分别计算如下函数 <span class="tex-math tex-display">f(t) := 4\pi A_t - L_t^2 - K A_t^2</span> 的取值。</p>
</dd>
</dl>
</dd>
</dl>
</div>
