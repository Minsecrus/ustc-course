---
title: "2023 年微分方程概论期末试卷（回忆版）及参考解答"
---

# 2023 年微分方程概论期末试卷（回忆版）及参考解答

<div class="exam-links">

[试题](/math/intro-differential-equations/2023-final) / [答案](/math/intro-differential-equations/2023-final-answers) / **试题+答案** · [下载 PDF（130 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/intro-differential-equations/pdf/2023-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/intro-differential-equations/latex/2023-final/2023-final.tex)

</div>

## 一、

<div class="exam-body" v-pre>
<p>Peano 存在定理 <span class="tex-math">+\,\varepsilon-\delta</span> 语言叙述解对初值的连续依赖性。<span class="exam-recall-note">（回忆版注：原回忆版仅记录考点概要，无完整题干）</span></p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</div>

## 二、

<div class="exam-body" v-pre>
<p>计算。<span class="exam-recall-note">（回忆版注：原回忆版仅记录题型，无具体题目）</span></p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</div>

## 三、

<div class="exam-body" v-pre>
<p>三阶矩阵常系数微分方程组的初值问题。<span class="exam-recall-note">（回忆版注：原回忆版仅记录考点概要，无完整题干）</span></p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</div>

## 四、

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\frac{\mathrm{d}^2\varphi}{\mathrm{d}t^2} + \frac{\mu}{m}\frac{\mathrm{d}\varphi}{\mathrm{d}t} + \frac{g}{l}\sin\varphi = 0</span> 其中 <span class="tex-math">l</span> 为绳长，<span class="tex-math">m</span> 为质量，<span class="tex-math">g</span> 为重力加速度，<span class="tex-math">\mu</span> 为阻力系数。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">\mu = 0</span> 时画出方程的相图；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">\mu \ge 0</span> 时讨论方程零解的稳定性。</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）也就是说 <span class="tex-math">\dfrac{\mathrm{d}^2\varphi}{\mathrm{d}t^2} + \dfrac{g}{l}\sin\varphi = 0</span> 的相图，不妨把 <span class="tex-math">\dfrac{g}{l}</span> 记成 <span class="tex-math">k</span>，仿照书上 5.1 节做法做换元： <span class="tex-math tex-display">v = \frac{\mathrm{d}\varphi}{\mathrm{d}t}, \qquad
  v\,\mathrm{d}v = -k\sin\varphi\,\mathrm{d}\varphi.</span> 最后得到 <span class="tex-math">v^2 = 2k\cos\varphi + C</span>。</p>
<p>相图如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/intro-differential-equations/2023-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>（2）<strong>法一：（Lyapunov 函数）</strong></p>
<p>取<span class="exam-note">（注：此处设 <span class="tex-math">x = \varphi,\, y = \dot{\varphi}</span>）</span> <span class="tex-math tex-display">V(x,y) = \frac{1}{2}y^2 + \frac{g}{l}(1 - \cos x)</span> 满足 <span class="tex-math">V(0,0) = 0</span>， <span class="tex-math tex-display">\frac{\mathrm{d}V}{\mathrm{d}t}
  = \frac{\partial V}{\partial x}\cdot\dot{x} + \frac{\partial V}{\partial y}\cdot\dot{y}
  = \frac{g}{l}y\sin x - \frac{y}{l}y\sin x - \frac{\mu}{m}y^2.</span> <span class="exam-errata">（勘误：原文第二项误作 <span class="tex-math">\frac{y}{l}y\sin x</span>，应为 <span class="tex-math">\frac{g}{l}y\sin x</span>，相消后得 <span class="tex-math">\frac{\mathrm{d}V}{\mathrm{d}t} = -\frac{\mu}{m}y^2</span>）</span></p>
<p>当无阻力时（<span class="tex-math">\mu = 0</span>）：有 <span class="tex-math">\dfrac{\mathrm{d}V}{\mathrm{d}t} \equiv 0</span>，故零解是稳定的。</p>
<p>当有阻力时（<span class="tex-math">\mu &gt; 0</span>）：<span class="tex-math">\dfrac{\mathrm{d}V}{\mathrm{d}t}</span> 为常负（见书上定义）。由于满足 <span class="tex-math">\dfrac{\mathrm{d}V}{\mathrm{d}t} = 0</span> 的集合是 <span class="tex-math">y = 0</span>，而在原点邻域中 <span class="tex-math">y = 0</span> 直线上除了零解 <span class="tex-math">x = 0, y = 0</span> 之外不含有方程组的整条正半轨线，又由补充定理可以知道是渐近稳定的。</p>
<p><strong>补充定理</strong>（王高雄 P270 定理 5）：如果存在定正函数 <span class="tex-math">V(x)</span>，其通过方程组的全导数 <span class="tex-math">\dfrac{\mathrm{d}V}{\mathrm{d}t}</span> 为常负，但使 <span class="tex-math">\dfrac{\mathrm{d}V(x)}{\mathrm{d}t} = 0</span> 的点 <span class="tex-math">x</span> 的集合中除了零解外不包括方程组的整条正半轨线，则零解是渐近稳定的。</p>
<p><strong>法二：（线性近似）</strong></p>
<p>将方程组写成 <span class="tex-math tex-display">\begin{cases}
    \dot{x} = y, \\[4pt]
    \dot{y} = -\dfrac{g}{l}x - \dfrac{\mu}{m}y - \dfrac{g}{l}(\sin x - x).
  \end{cases}</span> 考虑线性近似方程组 <span class="tex-math tex-display">\begin{cases}
    \dot{x} = y, \\[4pt]
    \dot{y} = -\dfrac{g}{l}x - \dfrac{\mu}{m}y.
  \end{cases}</span> 非线性项： <span class="tex-math tex-display">N(x,y) = -\frac{g}{l}(\sin x - x) = -\frac{g}{l}\left(-\frac{x^3}{3!} + \frac{x^5}{5!} \cdots\right)</span> 满足 <span class="tex-math tex-display">N(t,0) = 0; \qquad \lim_{|(x,y)|\to 0} \frac{|N(x,y)|}{|(x,y)|} = 0.</span> <span class="exam-errata">（勘误：此处方程自治，原文 <span class="tex-math">N(t,0)=0</span> 应为 <span class="tex-math">N(0,0)=0</span>）</span></p>
<p>考虑 <span class="tex-math tex-display">A = \begin{pmatrix} 0 &amp; 1 \\ -\dfrac{g}{l} &amp; -\dfrac{\mu}{m} \end{pmatrix}</span> 特征值即可。特征值为 <span class="tex-math tex-display">\lambda_{1,2} = -\frac{\mu}{2m} \pm \frac{1}{2}\sqrt{\left(\frac{\mu}{m}\right)^2 - 4\frac{g}{l}}.</span> <span class="tex-math">\mu &gt; 0</span> 时：特征值均有负实部，则零解渐近稳定；</p>
<p><span class="tex-math">\mu = 0</span> 时：特征值为纯虚数，无法判断非线性方程组是否稳定。</p>
</div>

## 五、

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">\begin{cases}
    \dfrac{\mathrm{d}x}{\mathrm{d}t} = x(2y - 1), \\[8pt]
    \dfrac{\mathrm{d}y}{\mathrm{d}t} = y(3 - 4x),
  \end{cases}</span> 且 <span class="tex-math">\varphi(t) = \begin{pmatrix} x(t) \\ y(t) \end{pmatrix}</span> 为方程周期为 <span class="tex-math">\omega</span> 的解，求证： <span class="tex-math tex-display">\int_0^\omega \frac{\varphi(t)}{\omega}\,\mathrm{d}t = \begin{pmatrix} \dfrac{3}{4} \\[6pt] \dfrac{1}{2} \end{pmatrix}.</span></p>
<p><strong>【解答】</strong> 证：先证 <span class="tex-math tex-display">\int_0^\omega \frac{x(t)}{\omega}\,\mathrm{d}t = \frac{3}{4}.</span> 我们考虑将 <span class="tex-math">x(t)</span> 降次为某个函数的导数。</p>
<p><span class="tex-math">\dfrac{\mathrm{d}y}{\mathrm{d}t} = y(3 - 4x)</span> 移项得到 <span class="tex-math tex-display">\begin{align*}
  \frac{\mathrm{d}y}{y} &amp;= (3 - 4x)\,\mathrm{d}t \\
  \Rightarrow \mathrm{d}(\ln|y|) &amp;= (3 - 4x)\,\mathrm{d}t \\
  \Rightarrow x\,\mathrm{d}t &amp;= \frac{3\,\mathrm{d}t - \mathrm{d}(\ln|y|)}{4} \\
  \Rightarrow \int_0^\omega x\,\mathrm{d}t &amp;= \int_0^\omega \frac{3}{4}\,\mathrm{d}t - \frac{1}{4}\int_0^\omega \mathrm{d}(\ln|y|) \\
  \Rightarrow \frac{3}{4}\omega &amp;- \frac{1}{4}\ln|y|\Big|_{\omega}^{0}.
\end{align*}</span> <span class="exam-errata">（勘误：末行原文写作 <span class="tex-math">\Rightarrow</span> 且上下限写反，应为 <span class="tex-math">= \frac{3}{4}\omega - \frac{1}{4}\ln|y|\big|_{0}^{\omega}</span>；另需隐含条件 <span class="tex-math">x(t), y(t)</span> 恒不为 <span class="tex-math">0</span>（非零周期解不穿越坐标轴））</span></p>
<p>注意条件给出 <span class="tex-math">y(t)</span> 周期为 <span class="tex-math">\omega \Rightarrow y(\omega) = y(0)</span>，则 <span class="tex-math tex-display">\int_0^\omega x\,\mathrm{d}t = \frac{3}{4}\omega.</span> 另一边同理： <span class="tex-math tex-display">\int_0^\omega y\,\mathrm{d}t = \frac{1}{2}\omega.</span></p>
</div>

## 六、

<div class="exam-body" v-pre>
<p>考虑非齐次线性方程组 <span class="tex-math tex-display">x' = Ax + F(x)</span> <span class="tex-math">F</span> 连续且 <span class="tex-math">\displaystyle\int_{x_0}^{+\infty} \|F(x)\|\,\mathrm{d}x</span> 有界<span class="exam-errata">（勘误：自变量应为 <span class="tex-math">t</span>，即 <span class="tex-math">x' = Ax + F(t)</span> 且 <span class="tex-math">\int_{t_0}^{+\infty} \|F(t)\|\,\mathrm{d}t</span> 收敛（有界）；且需说明 <span class="tex-math">A</span> 为常矩阵或补充相应条件）</span>，设其有基本解组 <span class="tex-math">\Phi(t)</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求证：若 <span class="tex-math">\|\Phi(t)\|</span> 有界，则任意解在 <span class="tex-math">[0,+\infty]</span><span class="exam-errata">（勘误：应为 <span class="tex-math">[t_0, +\infty)</span>，无穷端为开括号）</span> 有界；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>求证：若 <span class="tex-math">\lim\limits_{t\to+\infty} \|\Phi(t)\| = 0</span>，则任意解趋于 <span class="tex-math">0</span>。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 证：（1）通解 <span class="tex-math tex-display">x(t) = \Phi(t)\left(c + \int_{t_0}^t \Phi^{-1}(s)f(s)\,\mathrm{d}s\right)</span> <span class="exam-errata">（勘误：原文混用 <span class="tex-math">f(s)</span> 与题干中的 <span class="tex-math">F</span>）</span>只需证 <span class="tex-math">\displaystyle\int_{t_0}^t \Phi^{-1}(s)f(s)\,\mathrm{d}s</span> 有界。</p>
<p>又 <span class="tex-math">\Phi(t)</span> 有界 <span class="tex-math">\Rightarrow</span> 其元素有界 <span class="tex-math">\Rightarrow A_{ij}</span> 有界且 <span class="tex-math">\det(\Phi)</span> 有界且 <span class="tex-math">\det(\Phi) \neq 0</span>。</p>
<p>又 <span class="tex-math tex-display">\Phi(t)\Phi^*(t) = \det(\Phi)I</span> <span class="tex-math tex-display">\Rightarrow \Phi^{-1}(t) = \frac{\Phi^*(t)}{\det(\Phi)} \text{ 有界 } M.</span> <span class="exam-errata">（勘误：由 <span class="tex-math">\det(\Phi)</span> 有界且不为 <span class="tex-math">0</span> 不能推出 <span class="tex-math">1/\det(\Phi)</span> 有界（例如当 <span class="tex-math">\operatorname{tr} A &lt; 0</span> 时 <span class="tex-math">\det(\Phi(t)) \to 0</span>，此时 <span class="tex-math">\Phi^{-1}(t)</span> 无界）；常系数情形应利用 <span class="tex-math">\Phi(t)\Phi^{-1}(s) = \Phi(t-s)</span> 的有界性估计）</span></p>
<p><span class="tex-math">\displaystyle\int_{x_0}^{+\infty} \|F(x)\|\,\mathrm{d}x</span> 有界 <span class="tex-math">\Rightarrow \displaystyle\int_{t_0}^t \|F(x)\|\,\mathrm{d}x</span> 有界。</p>
<p>则 <span class="tex-math tex-display">\int_{t_0}^t \Phi^{-1}(s)F(s)\,\mathrm{d}s \le M\int_{t_0}^t F(s)\,\mathrm{d}s \text{ 有界.}</span> <span class="exam-errata">（勘误：向量积分不等式应加范数符号，即 <span class="tex-math">\left\|\int_{t_0}^t \Phi^{-1}(s)F(s)\,\mathrm{d}s\right\| \le M\int_{t_0}^t \|F(s)\|\,\mathrm{d}s</span>）</span></p>
<p>（2）仿照（1）证明 <span class="tex-math">\Phi^{-1}(t)</span> 在 <span class="tex-math">t \to +\infty</span> 有界即可。<span class="exam-errata">（勘误：同上，若 <span class="tex-math">\lim_{t\to+\infty}\|\Phi(t)\|=0</span>，则 <span class="tex-math">\det\Phi(t)\to 0</span>，<span class="tex-math">\Phi^{-1}(t)</span> 不可能有界；正确证法应将 <span class="tex-math">\Phi(t)</span> 乘入积分并利用常系数性质 <span class="tex-math">\Phi(t)\Phi^{-1}(s)=\Phi(t-s)</span> 结合分段估计（或 <span class="tex-math">\varepsilon</span>-<span class="tex-math">N</span> 语言）证明）</span></p>
</div>
