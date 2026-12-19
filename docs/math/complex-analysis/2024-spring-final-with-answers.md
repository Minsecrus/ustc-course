---
title: "2024 年春季学期复分析期末试卷及参考解答"
---

# 2024 年春季学期复分析期末试卷及参考解答

<div class="exam-links">

[试题](/math/complex-analysis/2024-spring-final) / [答案](/math/complex-analysis/2024-spring-final-answers) / **试题+答案** · [下载 PDF（98 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/complex-analysis/pdf/2024-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/complex-analysis/latex/2024-spring-final/2024-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设 <span class="tex-math">f(z) = \dfrac{1}{(1-z)(2-z)}</span>.（15分）</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">f(z)</span> 在 <span class="tex-math">z = 0</span> 处的 Taylor 级数，并求其收敛半径；</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>求 <span class="tex-math">f(z)</span> 在 <span class="tex-math">1 &lt; |z| &lt; 2</span> 中的 Laurent 展开式.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{align*}
    f(z) &amp;= \frac{1}{1-z} - \frac{1}{2-z} \\
         &amp;= \sum_{n=0}^{\infty} z^n - \frac{1}{2}\sum_{n=0}^{\infty} \left(\frac{z}{2}\right)^n
          = \sum_{n=0}^{\infty} \left(1 - \frac{1}{2^{n+1}}\right) z^n.
\end{align*}</span> 收敛半径 <span class="tex-math tex-display">R = \left(\limsup_{n\to\infty} \sqrt[n]{1 - \frac{1}{2^{n+1}}}\right)^{\frac{1}{n}} = 1</span> <span class="exam-errata">（勘误：外层指数误作 <span class="tex-math">\frac{1}{n}</span>，应为 <span class="tex-math">-1</span>；或用 Taylor 展开定理分析半径）</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>当 <span class="tex-math">1 &lt; |z| &lt; 2</span> 时， <span class="tex-math tex-display">\begin{align*}
    f(z) &amp;= \frac{1}{z}\cdot\frac{1}{\frac{1}{z} - 1} - \frac{1}{2}\cdot\frac{1}{1 - \frac{z}{2}} \\
         &amp;= -\frac{1}{z}\sum_{n=0}^{\infty}\left(\frac{1}{z}\right)^n - \frac{1}{2}\sum_{n=0}^{\infty}\left(\frac{z}{2}\right)^n \\
         &amp;= -\sum_{n=0}^{\infty}\frac{z^n}{2^{n+1}} - \sum_{n=1}^{\infty}\frac{1}{z^n}.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>计算下列积分.（15分）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">(1) <span class="tex-math">\displaystyle\int_{|z|=1} \frac{\mathrm{e}^z + 1}{\sin z} \,\mathrm{d}z</span></td>
<td style="text-align: left;">(2) <span class="tex-math">\displaystyle\int_{0}^{+\infty} \frac{x^\alpha}{1 + x^2} \,\mathrm{d}x \quad (-1 &lt; \alpha &lt; 1)</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\dfrac{\mathrm{e}^z + 1}{\sin z}</span> 在 <span class="tex-math">B(0,1)</span> 内有唯一极点 <span class="tex-math">z = 0</span>，一阶，所以 <span class="tex-math tex-display">\operatorname{Res}\!\left(\frac{\mathrm{e}^z + 1}{\sin z},\, 0\right)
    = \left.\frac{\mathrm{e}^z + 1}{\cos z}\right|_{z=0} = 2.</span> <span class="tex-math tex-display">\Rightarrow \int_{|z|=1} \frac{\mathrm{e}^z + 1}{\sin z} \,\mathrm{d}z
    \xlongequal[\text{留数 thm.}]{} 2\pi\mathrm{i}\operatorname{Res} = 4\pi\mathrm{i}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/complex-analysis/2024-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<div class="minipage">
<p>选取 <span class="tex-math">f(z) = \dfrac{z^\alpha}{1+z^2}</span>，其中 <span class="tex-math">z^\alpha</span> 为在 <span class="tex-math">\mathbb{C}\setminus [0,+\infty)</span> 上选取，且在正实轴上岸取正值的单值分支，则在正实轴下岸有 <span class="tex-math tex-display">f(x) = \frac{\mathrm{e}^{\alpha(\log x + 2\pi\mathrm{i})}}{1+x^2} = \mathrm{e}^{2\alpha\pi\mathrm{i}}\frac{x^\alpha}{1+x^2}.</span> 故 <span class="tex-math">\displaystyle\int_{\gamma_2} f = -\mathrm{e}^{2\alpha\pi\mathrm{i}}\int_\rho^R \frac{x^\alpha}{1+x^2}\,\mathrm{d}x</span>.</p>
</div>
<p>另一方面， <span class="tex-math tex-display">\begin{align*}
    \left|\int_{\gamma_R} f\right| &amp;\le \frac{R^\alpha}{R^2 - 1} \cdot 2\pi R \to 0, \qquad \text{as } R \to +\infty, \\
    \left|\int_{\gamma_\rho} f\right| &amp;\le \frac{\rho^\alpha}{1 - \rho^2} \cdot 2\pi \rho \to 0, \qquad \text{as } \rho \to 0^+.
\end{align*}</span> 而 <span class="tex-math">f</span> 在 <span class="tex-math">\Omega</span> 内共有两个单极点 <span class="tex-math">z = \pm\mathrm{i}</span>，且 <span class="tex-math tex-display">\operatorname{Res}(f(z), \pm\mathrm{i}) = \left.\frac{z^\alpha}{2z}\right|_{z=\pm\mathrm{i}} =
    \begin{cases}
      \dfrac{1}{2\mathrm{i}}\mathrm{e}^{\alpha\cdot\frac{\pi\mathrm{i}}{2}} = \dfrac{\mathrm{e}^{\frac{\pi\alpha\mathrm{i}}{2}}}{2\mathrm{i}}, &amp; +\mathrm{i}, \\[12pt]
      \dfrac{1}{-2\mathrm{i}}\mathrm{e}^{\alpha\cdot\frac{3\pi\mathrm{i}}{2}} = \dfrac{\mathrm{i}}{2}\mathrm{e}^{\frac{3\pi\alpha\mathrm{i}}{2}}, &amp; -\mathrm{i}.
    \end{cases}</span> 故 <span class="tex-math tex-display">\begin{align*}
    \left(1 - \mathrm{e}^{2\alpha\pi\mathrm{i}}\right)\int_0^\infty \frac{x^\alpha}{1+x^2}\,\mathrm{d}x
    &amp;= \pi\left(\mathrm{e}^{\frac{\alpha\pi\mathrm{i}}{2}} - \mathrm{e}^{\frac{3\alpha\pi\mathrm{i}}{2}}\right) \\
    \Rightarrow \int_0^\infty \frac{x^\alpha}{1+x^2}\,\mathrm{d}x
    &amp;= \pi\frac{\mathrm{e}^{-\frac{\alpha\pi\mathrm{i}}{2}} - \mathrm{e}^{\frac{\alpha\pi\mathrm{i}}{2}}}{\mathrm{e}^{-\alpha\pi\mathrm{i}} - \mathrm{e}^{\alpha\pi\mathrm{i}}}
     = \boxed{\frac{\pi}{2\cos\frac{\alpha\pi}{2}}}.
\end{align*}</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>将 <span class="tex-math">|z - 1| &lt; 2</span> 和 <span class="tex-math">|z + 1| &lt; 2</span> 的公共部分共形地映为上半平面.（10分）</p>
<p><strong>【解答】</strong> 逐步共形映射过程如下图所示：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/complex-analysis/2024-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>所以 <span class="tex-math tex-display">w = \sqrt{\left(\frac{z+\sqrt{3}\mathrm{i}}{z-\sqrt{3}\mathrm{i}}\right)^3}\qquad (\sqrt{-1} = \mathrm{i}).</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求 <span class="tex-math">f(z) = \dfrac{\mathrm{e}^{\frac{1}{z}}}{\mathrm{e}^z + 1}</span> 的所有奇点，并指出其类型.（10分）</p>
<p><strong>【解答】</strong> 可能奇点：<span class="tex-math">z = 0,\; (2k+1)\pi\mathrm{i}\;(k \in \mathbb{Z}),\; \infty</span>.</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">\mathrm{e}^{\frac{1}{z}}</span> 在 <span class="tex-math">z = 0</span> 处无极限 <span class="tex-math">\Rightarrow</span> 本性奇点.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">(2k+1)\pi\mathrm{i}</span> 处，一阶极点.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>［<span class="tex-math">\infty</span>：非孤立.］<span class="tex-math">\star</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>设 <span class="tex-math">f</span> 为整函数，且存在正整数 <span class="tex-math">N</span>，使得当 <span class="tex-math">z</span> 充分大时恒有 <span class="tex-math">|f(z)| \ge |z|^N</span>. 证明：<span class="tex-math">f</span> 是次数不低于 <span class="tex-math">N</span> 的多项式.（10分）</p>
<p><strong>【解答】</strong> <span class="tex-math">g(z) = \dfrac{1}{f(z)}</span> 为 <span class="tex-math">\mathbb{C}</span> 上的亚纯函数，且 <span class="tex-math">|g(z)| \le |z|^{-N}\;(\text{as } |z| &gt; R)</span>， <span class="tex-math tex-display">\Rightarrow g \text{ 的极点位于 } \overline{B(0, R)} \text{ 内} \Rightarrow \text{有限，设为 } z_1, \dots, z_n.</span> 则 <span class="tex-math">h(z) = g(z)\displaystyle\prod_{k=1}^{n}(z - z_k)</span> 为整函数，且 <span class="tex-math tex-display">|h(z)| \le 2|z|^{n-N} \quad (\text{as } |z| \text{ 充分大}).</span> <span class="tex-math tex-display">h \text{ 整} \xRightarrow[\text{3.5 作业}]{} h \text{ 多项式}
  \Rightarrow g(z) = \frac{h(z)}{\prod (z - z_k)} \text{ 有理}
  \Rightarrow f(z) = \frac{1}{g(z)} \text{ 有理，但 } f \text{ 整} \Rightarrow f \text{ 为多项式.}</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>证明：幂级数 <span class="tex-math">\displaystyle\sum_{n=0}^{\infty} z^{2^n}</span> 的收敛圆周上每一点都是全纯开拓意义下的奇点.（10分）</p>
<p><strong>【解答】</strong> 只须证奇点集稠密. 更进一步，来证 <span class="tex-math">\left\{\mathrm{e}^{\mathrm{i}\frac{k}{2^m}\pi} : k \in \mathbb{Z},\; m \in \mathbb{Z}\right\}</span> 是奇点集. 注意到 <span class="tex-math tex-display">\begin{align*}
  \sum_{n=0}^{\infty} \left(\mathrm{e}^{\mathrm{i}\frac{k}{2^m}\pi} z\right)^{2^n}
  &amp;= \sum_{n=0}^{\infty} \mathrm{e}^{\mathrm{i}\frac{k}{2^{m-n}}\pi} z^{2^n} \\
  &amp;= \sum_{n \le m} \mathrm{e}^{\mathrm{i}\frac{k}{2^{m-n}}\pi} z^{2^n} + \sum_{n &gt; m} z^{2^n}.
\end{align*}</span> 由书上定理，<span class="tex-math">1</span> 是 <span class="tex-math">\displaystyle\sum_n \left(\mathrm{e}^{\mathrm{i}\frac{k}{2^m}\pi} z\right)^{2^n}</span> 的奇点，从而 <span class="tex-math">\mathrm{e}^{\mathrm{i}\frac{k}{2^m}\pi}</span> 是 <span class="tex-math">\displaystyle\sum z^{2^n}</span> 的奇点.</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <span class="tex-math">f : B(0,1) \to B(0,1)</span> 为全纯函数. 若存在 <span class="tex-math">a \in B(0,1)</span> 满足 <span class="tex-math">f(a) = a,\; f'(a) = 1</span>. 证明：对任意 <span class="tex-math">z \in B(0,1)</span>，<span class="tex-math">f(z) = z</span>.（10分）</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">\varphi_a(z) = \dfrac{a - z}{1 - \bar{a}z}</span>. 考虑 <span class="tex-math">g \triangleq \varphi_a^{-1} \circ f \circ \varphi_a</span>. 则 <span class="tex-math">g : B(0,1) \to B(0,1)</span> 全纯，<span class="tex-math">g(0) = 0</span> 且 <span class="tex-math">g'(0) = 1</span>. <span class="tex-math tex-display">\xRightarrow[\text{Schwarz}]{}\; g = \mathbf{1}_{\mathbb{D}}
  \;\Rightarrow\; f = \varphi_a \circ g \circ \varphi_a^{-1} = \mathbf{1}_{\mathbb{D}}.</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>设 <span class="tex-math">D</span> 为平面区域，<span class="tex-math">f</span> 为 <span class="tex-math">D</span> 上的全纯函数，<span class="tex-math">z_0</span> 为 <span class="tex-math">f</span> 的 <span class="tex-math">m</span> 阶零点（<span class="tex-math">m \ge 1</span>）. 证明：存在 <span class="tex-math">z_0</span> 的邻域 <span class="tex-math">U \subset D</span> 及 <span class="tex-math">U</span> 上的单叶全纯函数 <span class="tex-math">g</span> 使得当 <span class="tex-math">z \in U</span> 时，<span class="tex-math">f(z) = g(z)^m</span>.（10分）</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">f</span> 在 <span class="tex-math">B(z_0, r)</span> 内的 Taylor 展开为 <span class="tex-math">f(z) = \displaystyle\sum_{k=m}^{\infty} a_k (z - z_0)^k</span>，其中 <span class="tex-math">a_m \ne 0</span>. 考虑 <span class="tex-math">h(z) \triangleq \displaystyle\sum_{k=0}^{\infty} a_{k+m} {(z - z_0)}^k</span>，则 <span class="tex-math">h \in H(B(z_0, r))</span>，且 <span class="tex-math">f(z) = z^m h(z)</span><span class="exam-errata">（勘误：应为 <span class="tex-math">(z - z_0)^m h(z)</span>）</span>。 因为 <span class="tex-math">h(z_0) = a_m \ne 0</span>，所以 <span class="tex-math">\exists\, r_1 &gt; 0</span>，s.t. <span class="tex-math">h</span> 在 <span class="tex-math">B(z_0, r_1)</span> 内恒不为 <span class="tex-math">0</span> <span class="tex-math tex-display">\Rightarrow \exists\, F \in H(B(z_0, r_1)),\;\text{s.t.}\; F(z)^m = h(z)
  \Rightarrow f(z) = \big((z - z_0) F(z)\big)^m.</span> 取 <span class="tex-math">g(z) = (z - z_0) F(z)</span>，则 <span class="tex-math">g'(z_0) = F(z_0) = (h(z_0))^{\frac{1}{m}} \ne 0 \Rightarrow g</span> 在 <span class="tex-math">z_0</span> 的一个邻域 <span class="tex-math">U</span> 内单叶.</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>证明：不存在全纯函数 <span class="tex-math">f : \mathbb{C}\setminus \{0\} \to \mathbb{C}</span> 满足对任意 <span class="tex-math">z \in \mathbb{C}\setminus \{0\}</span>，<span class="tex-math">|f(z)| \ge \dfrac{1}{\sqrt{|z|}}</span>.（10分）</p>
<p><strong>【解答】</strong> <span class="tex-math">|f(z)| \ge \dfrac{1}{\sqrt{|z|}} \Rightarrow f</span> 在 <span class="tex-math">\mathbb{C}\setminus \{0\}</span> 内恒非零， <span class="tex-math tex-display">\begin{align*}
  &amp;\Rightarrow \frac{1}{f} \in H(\mathbb{C}\setminus \{0\}), \text{ 且 } \left|\frac{1}{f(z)}\right| \le \sqrt{|z|} \\
  &amp;\xRightarrow[\text{可去奇点 thm}]{} \frac{1}{f} \text{ 以 } z = 0 \text{ 为可去奇点} \\
  &amp;\Rightarrow \frac{1}{f} \text{ 可以延拓为整函数 } g,\; \text{with } |g| \le \sqrt{|z|} \\
  &amp;\Rightarrow g \text{ 为常数} \Rightarrow f \text{ 为常数，但与 } |f| \ge \frac{1}{\sqrt{|z|}} \text{ 矛盾！}
\end{align*}</span></p>
</dd>
</dl>
</div>
