---
title: "2024 年秋季学期微分几何（H）期末试卷（回忆版）"
---

# 2024 年秋季学期微分几何（H）期末试卷（回忆版）

<div class="exam-links">

阅读：**试题** / [答案](/math/differential-geometry/2024-fall-final-h-answers) / [试题+答案](/math/differential-geometry/2024-fall-final-h-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/pdf/2024-fall-final-h.pdf) · [⬇️ 下载 PDF（74 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/differential-geometry/pdf/2024-fall-final-h.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/latex/2024-fall-final-h/2024-fall-final-h.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/differential-geometry/raw/2024-fall-final-h.pdf)

</div>

<div class="exam-body" v-pre>
<p>说明：这个没有原卷拍照，只有回忆版。大部分题目背景是作业题/往年试题，经整理者从答案和记忆中恢复而来，可能有所偏差。由于时间久远，分数分布已经忘却。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>[24分]</strong> 按下列要求作答。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设曲线 <span class="tex-math">\vec{r}(t)</span> 的曲率为 <span class="tex-math">\kappa(t)</span>，挠率为 <span class="tex-math">\tau(t)</span>。问：曲线 <span class="tex-math">\vec{r}(-t)</span> 的曲率和挠率为多少？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>判断对错。</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>是否存在球 <span class="tex-math">\mathbb{S}^2</span> 与平面的（局部）等距变换？</p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p><span class="tex-math">\mathbb{S}^2</span> 上一向量沿大圆方向平行移动一周后与原向量重合。</p>
</dd>
<dt><span>(c).</span></dt>
<dd>
<p>（忘记了。）</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>从下面四个定理中选取一个叙述。</p>
<dl class="exam-list">
<dt><span>(a).</span></dt>
<dd>
<p>Liebmann 定理；</p>
</dd>
<dt><span>(b).</span></dt>
<dd>
<p>Hadamard 定理；</p>
</dd>
<dt><span>(c).</span></dt>
<dd>
<p>Cohn-Vossen 定理；</p>
</dd>
<dt><span>(d).</span></dt>
<dd>
<p>Hilbert 定理。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>[16分]</strong> 设 <span class="tex-math">M</span> 为 <span class="tex-math">\mathbb{E}^3</span> 中正则曲面，<span class="tex-math">\alpha(s) = r(u(s), v(s))</span> 为 <span class="tex-math">M</span> 上一条正则曲线，<span class="tex-math">s</span> 为弧长参数。记 <span class="tex-math">\mathbf{t}(s) = \alpha'(s)</span> 为曲线的切向量，<span class="tex-math">\mathbf{h}(s) \in T_{\alpha(s)}M</span> 为曲面在 <span class="tex-math">\alpha(s)</span> 点处与 <span class="tex-math">\mathbf{t}(s)</span> 正交的单位切向量，且 <span class="tex-math">\{\mathbf{t}(s), \mathbf{h}(s)\}</span> 与曲面的定向相同，即 <span class="tex-math">\mathbf{t}(s) \wedge \mathbf{h}(s) = \mathbf{n}(s)</span>，其中 <span class="tex-math">\mathbf{n}(s)</span> 为曲面 <span class="tex-math">M</span> 在 <span class="tex-math">\alpha(s)</span> 处的单位法向量。定义曲线 <span class="tex-math">\alpha(s) \subset M</span> 在 <span class="tex-math">\alpha(s)</span> 处的测地挠率为 <span class="tex-math tex-display">\tau_g(s) = \left\langle \frac{\mathrm{d}\mathbf{n}}{\mathrm{d}s}, \mathbf{h}(s) \right\rangle.</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明：曲线 <span class="tex-math">\alpha(s)</span> 为曲面 <span class="tex-math">M</span> 上的曲率线，当且仅当其测地挠率 <span class="tex-math">\tau_g</span> 恒为零。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明：直纹面 <span class="tex-math">\widetilde{r}(s, t) = \alpha(s) + t\vec{n}(s)</span> 可展当且仅当 <span class="tex-math">\alpha(s)</span> 为曲率线。</p>
</dd>
</dl>
<p><strong>注：</strong>本题实为第九次作业题。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>[20分]</strong> 设 <span class="tex-math">D \subseteq \mathbb{R}^2</span> 为一欧氏区域，<span class="tex-math">\phi \colon D \to \left(0, \frac{\pi}{2}\right)</span> 为一光滑函数。定义： <span class="tex-math tex-display">\begin{align*}
    I &amp;= \cos^2 \phi \,\mathrm{d}u \otimes \mathrm{d}u + \sin^2 \phi \,\mathrm{d}v \otimes \mathrm{d}v, \\
    II &amp;= \sin \phi \cos \phi (\mathrm{d}u \otimes \mathrm{d}u - \mathrm{d}v \otimes \mathrm{d}v),
\end{align*}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设存在正则曲面片 <span class="tex-math">r \colon D \to \mathbb{R}^3</span> 以 <span class="tex-math">I, II</span> 为其第一、第二基本形式。求其在正交活动标架 <span class="tex-math tex-display">\vec{e}_1 = \frac{\vec{r}_u}{\cos \phi}, \qquad \vec{e}_2 = \frac{\vec{r}_v}{\sin \phi}</span> 下的五个微分 <span class="tex-math">1</span>-形式： <span class="tex-math tex-display">\omega^1, \omega^2, \omega_1^3, \omega_1^2, \omega_2^3.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给出存在正则曲面片 <span class="tex-math">r \colon D \to \mathbb{R}^3</span> 以以上 <span class="tex-math">I, II</span> 为其第一、第二基本形式的充要条件。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若存在这样的曲面片，求其高斯曲率。</p>
</dd>
</dl>
<p><strong>注：</strong>本题实为 23 年期末最后一题。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>[15分]</strong> 设 <span class="tex-math">r = r(\rho, \theta)</span> 为正则曲面 <span class="tex-math">M</span> 在 <span class="tex-math">p \in M</span> 点附近的测地极坐标系，其中 <span class="tex-math">\rho &lt; \varepsilon_0</span>，<span class="tex-math">\varepsilon_0</span> 充分小。对 <span class="tex-math">t \in (0, \varepsilon_0)</span>，记 <span class="tex-math">S_t(p)</span> 为以 <span class="tex-math">p</span> 点为心、半径为 <span class="tex-math">t</span> 的测地圆；其包围的区域 <span class="tex-math">B_t(p)</span> 称为半径为 <span class="tex-math">t</span> 的测地圆盘。设 <span class="tex-math">A_t</span> 为 <span class="tex-math">B_t(p)</span> 的面积。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>计算 <span class="tex-math">\sqrt{G}</span> 到 <span class="tex-math">o(\rho^3)</span> 的 Taylor 展开。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>证明：当 <span class="tex-math">t</span> 很小时成立 <span class="tex-math tex-display">A_t = \pi t^2 - \frac{\pi}{12} t^4 K(p) + o(t^4).</span></p>
</dd>
</dl>
<p><strong>注：</strong>本题实为第九次作业题。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><strong>[25分]</strong> 考虑旋转曲面 <span class="tex-math tex-display">r(u, v) = (f(u)\cos v, f(u)\sin v, u), \quad f &gt; 0, \quad u \in \mathbb{R},\; v \in (0, 2\pi).</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>纬圆 <span class="tex-math">u = u_0</span> 为测地线当且仅当 <span class="tex-math">f'(u_0) = 0</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑悬链线，此时 <span class="tex-math">f(u) = \cosh u</span>。计算主曲率、高斯曲率和渐进方向。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>证明：悬链线上存在唯一闭测地线。</p>
</dd>
</dl>
<p><strong>注：</strong>本题背景类似第九题。</p>
</dd>
</dl>
</div>
