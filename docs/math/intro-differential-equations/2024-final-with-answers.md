---
title: "2024 年微分方程概论期末试卷（回忆版）及参考解答"
---

# 2024 年微分方程概论期末试卷（回忆版）及参考解答

<div class="exam-links">

[试题](/math/intro-differential-equations/2024-final) / [答案](/math/intro-differential-equations/2024-final-answers) / **试题+答案** · [下载 PDF（117 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/intro-differential-equations/pdf/2024-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/intro-differential-equations/latex/2024-final/2024-final.tex)

</div>

## 一、求解下列微分方程

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">x\frac{\mathrm{d}y}{\mathrm{d}x} = y - x\tan\frac{y}{x}</span></p>
<p><strong>【解答】</strong> 看到 <span class="tex-math">\tan\dfrac{y}{x}</span> 自然想到作换元 <span class="tex-math">z = \dfrac{y}{x}</span>。</p>
<p>并注意到 <span class="tex-math">\dfrac{\mathrm{d}y}{\mathrm{d}x}</span>，则 <span class="tex-math">x = 0</span> 不是解。</p>
<p>两边除 <span class="tex-math">x</span>，并注意 <span class="tex-math tex-display">\frac{\mathrm{d}y}{\mathrm{d}x} = \frac{\mathrm{d}(xz)}{\mathrm{d}x} = x\frac{\mathrm{d}z}{\mathrm{d}x} + z</span> 有 <span class="tex-math tex-display">\begin{align*}
  \frac{\mathrm{d}y}{\mathrm{d}x} &amp;= \frac{y}{x} - \tan\frac{y}{x} \\
  x\frac{\mathrm{d}z}{\mathrm{d}x} &amp;= -\tan z \\
  \ln|\sin z| + \ln|x| + c &amp;= 0
\end{align*}</span> 并取 <span class="tex-math">\mathrm{e}</span> 指数有通解 <span class="tex-math tex-display">x\sin\frac{y}{x} = C'.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">y'' + 2y' + y = \mathrm{e}^{-x}</span></p>
<p><strong>【解答】</strong> 这是高阶常系数线性方程，先求齐次通解。</p>
<p>特征方程：<span class="tex-math">\lambda^2 + 2\lambda + 1 = 0 \Rightarrow \lambda = -1</span>（二重）。</p>
<p>齐次通解： <span class="tex-math tex-display">y = c_1\mathrm{e}^{-x} + c_2 x\mathrm{e}^{-x}.</span> 对非齐次特解作待定系数 <span class="tex-math">\varphi(x) = ax^2\mathrm{e}^{-x}</span>（注意 <span class="tex-math">-1</span> 是特征方程的二重根）代入方程有 <span class="tex-math">a = \dfrac{1}{2}</span>。</p>
<p>通解： <span class="tex-math tex-display">y = c_1\mathrm{e}^{-x} + c_2 x\mathrm{e}^{-x} + \frac{x^2\mathrm{e}^{-x}}{2}.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math tex-display">\sqrt{x}\frac{\mathrm{d}z}{\mathrm{d}x} + \sqrt{y}\frac{\mathrm{d}z}{\mathrm{d}y} = z</span> <span class="exam-errata">（勘误：此处为一阶线性偏微分方程，应为偏导数 <span class="tex-math">\frac{\partial z}{\partial x},\, \frac{\partial z}{\partial y}</span>）</span> 初值条件：<span class="tex-math">y = 1</span> 时，<span class="tex-math">z = \sin\pi x</span>。</p>
<p><strong>【解答】</strong> 本题为 11.2 例 1 变式。 <span class="tex-math tex-display">\frac{\mathrm{d}x}{\sqrt{x}} = \frac{\mathrm{d}y}{\sqrt{y}} = \frac{\mathrm{d}z}{z}</span> 有独立首次积分：（需要用行列式检验独立性，在此不赘述） <span class="tex-math tex-display">\begin{cases}
    x - \sqrt{y} = c_1, \\[4pt]
    2\sqrt{y} - \ln|z| = c_2.
  \end{cases}</span> <span class="exam-errata">（勘误：第一式原文漏写根号，应为 <span class="tex-math">\sqrt{x} - \sqrt{y} = c_1</span>）</span></p>
<p>隐式通解： <span class="tex-math tex-display">\Phi(\sqrt{x} - \sqrt{y},\, 2\sqrt{y} - \ln|z|) = 0,</span> 则 <span class="tex-math tex-display">z = \exp(2\sqrt{y})\,\varphi(\sqrt{x} - \sqrt{y}),</span> 其中 <span class="tex-math">\Phi, \varphi</span> 为任意 <span class="tex-math">C^1</span> 函数。</p>
<p>代入初值： <span class="tex-math tex-display">\sin\pi x = \mathrm{e}^2 \cdot \varphi(\sqrt{x} - 1).</span> 令 <span class="tex-math">k = \sqrt{x} - 1</span>，那么 <span class="tex-math">x = (1 + k)^2</span>， <span class="tex-math tex-display">\varphi(k) = \mathrm{e}^{-2}\sin\bigl(\pi(1 + k)^2\bigr).</span> 最后 <span class="tex-math tex-display">z = \mathrm{e}^{2\sqrt{y} - 2}\sin\bigl(\pi(1 + \sqrt{x} - \sqrt{y})^2\bigr).</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求解 <span class="tex-math tex-display">y^3\,\mathrm{d}x + 2(x^2 - xy^2)\,\mathrm{d}y = 0.</span></p>
<p><strong>【解答】</strong> 分组为 <span class="tex-math tex-display">(y^3\,\mathrm{d}x - 2xy^2)\,\mathrm{d}y + 2x^2\,\mathrm{d}y = 0.</span> <span class="exam-errata">（勘误：原文括号位置有误，应为 <span class="tex-math">(y^3\,\mathrm{d}x - 2xy^2\,\mathrm{d}y) + 2x^2\,\mathrm{d}y = 0</span>）</span></p>
<p>第一组积分因子为 <span class="tex-math">y^{-5}</span>，通积分为 <span class="tex-math">\dfrac{x}{y^2} = c</span>；</p>
<p>第二组积分因子为 <span class="tex-math">x^{-2}</span>，通积分为 <span class="tex-math">2y = c</span>。</p>
<p>取 <span class="tex-math tex-display">g_1(t) = t^{-2}, \qquad g_2(t) = 2t^{-1},</span> 有 <span class="tex-math tex-display">y^{-5}g_1\!\left(\frac{x}{y^2}\right) = x^{-2}g_2(2y),</span> 从而 <span class="tex-math tex-display">\mu = x^{-2}y^{-1}.</span> 同乘 <span class="tex-math">\mu</span> 化简有 <span class="tex-math tex-display">\ln y^2 - \frac{y^2}{x} = c,</span> 且 <span class="tex-math">y = 0,\, x = 0</span> 为特解。</p>
</dd>
</dl>
</div>

## 二、

<div class="exam-body" v-pre>
<p>求 <span class="tex-math tex-display">y = p^2 - xp + \frac{x^2}{2}, \qquad p = \frac{\mathrm{d}y}{\mathrm{d}x}</span> 的通解和特解并画出其图像。</p>
<p><strong>【解答】</strong> 两边对 <span class="tex-math">x</span> 求导即可，可以写成因式分解的形式。<span class="exam-recall-note">（回忆版注：原回忆版仅给出解题提示，未给出完整解答与图像）</span></p>
</div>

## 三、

<div class="exam-body" v-pre>
<p><span class="tex-math tex-display">A = \begin{pmatrix}
    2 &amp; -1 &amp; -1 \\
    -2 &amp; 1 &amp; 3 \\
    0 &amp; -1 &amp; 1
  \end{pmatrix}</span> 求其基解矩阵。</p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</div>

## 四、

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>画出 <span class="tex-math">\ddot{\theta} = 5\sin\pi\theta</span> 的相图。</p>
<p><strong>【解答】</strong> 这是二阶自治方程，作图请参考 5.1 节做法。</p>
<p>令 <span class="tex-math tex-display">v = \frac{\mathrm{d}\theta}{\mathrm{d}t}, \qquad
  \ddot{\theta} = \frac{\mathrm{d}v}{\mathrm{d}t} = \frac{\mathrm{d}v}{\mathrm{d}\theta}\frac{\mathrm{d}\theta}{\mathrm{d}t} = v\cdot\frac{\mathrm{d}v}{\mathrm{d}\theta},</span> 则 <span class="tex-math tex-display">\begin{align*}
  v\cdot\frac{\mathrm{d}v}{\mathrm{d}\theta} &amp;= 5\sin\pi\theta \\
  \Rightarrow v^2 &amp;= -\frac{10}{\pi}\cos(\pi\theta) + C_1.
\end{align*}</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/math/intro-differential-equations/2024-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
    \dfrac{\mathrm{d}x}{\mathrm{d}t} = x(2y - 1), \\[8pt]
    \dfrac{\mathrm{d}y}{\mathrm{d}t} = y(3 - 4x),
  \end{cases}</span> 求此方程的一个在第一象限内的首次积分，并画出方程的相图。</p>
<p><strong>【解答】</strong> 23 年也考了这个方程。</p>
<p>首次积分只需要将两式相除即可获得分离变量方程，注意题目要求在第一象限内。</p>
<p>首次积分为 <span class="tex-math tex-display">2y - \ln y - 3\ln x + 4x = c.</span> 另外注意题目实际上已经给出了 <span class="tex-math">\dfrac{\mathrm{d}\binom{x}{y}}{\mathrm{d}t} = f(x,y)</span> 的显式表达了，可以做出相图。<span class="exam-note">（注：原注（RK）：此题是洛特卡–沃尔泰拉的捕食者–猎物模型的一种情况。）</span></p>
</dd>
</dl>
</div>

## 五、判断下列方程解的稳定性

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
    \dfrac{\mathrm{d}x}{\mathrm{d}t} = 2x - y + x^2y + 3y^2 - 5y^4, \\[8pt]
    \dfrac{\mathrm{d}y}{\mathrm{d}t} = x - y + x^2 + 2y^3.
  \end{cases}</span></p>
<p><strong>【解答】</strong> 注意到两个方程所含的项的个数并不相同，常规的李雅普诺夫函数无法用待定系数法凑出来，我们考虑线性近似，注意验证书上 8.2.2 给出的前提条件，发现满足要求，求一个二阶方阵的特征值即可。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{cases}
    \dfrac{\mathrm{d}x}{\mathrm{d}t} = -2(y^3 + x^5), \\[8pt]
    \dfrac{\mathrm{d}y}{\mathrm{d}t} = x - y^3.
  \end{cases}</span></p>
<p><strong>【解答】</strong> 上下两个方程项数相等，仔细观察具体次方的不同，发现需要用 <span class="tex-math">V = ax^2 + by^4</span> 来待定系数，求出 <span class="tex-math">a, b</span> 即可。</p>
<p><span class="exam-note">（注：原注（RK）：一般情况下我们取 <span class="tex-math">V</span> 的时候各取 <span class="tex-math">x</span> 的一个偶数次方和 <span class="tex-math">y</span> 的一个偶数次方待定系数。）</span></p>
</dd>
</dl>
</div>

## 六、

<div class="exam-body" v-pre>
<p>对下列方程的任意一个解，给出它的最大存在区间： <span class="tex-math tex-display">\frac{\mathrm{d}y}{\mathrm{d}x} = (2 - y^2)\mathrm{e}^{2(x^2 + y^2)}.</span></p>
<p><strong>【解答】</strong> 仿照 23 年第三次习题课讲义的这道题即可：</p>
<p>求证：初值问题 <span class="tex-math tex-display">\frac{\mathrm{d}y}{\mathrm{d}x} = (y - 2y - 3)\mathrm{e}^{(x + y)^2}, \qquad y(x_0) = y_0</span> <span class="exam-errata">（勘误：原文漏写平方，应为 <span class="tex-math">(y^2 - 2y - 3)\mathrm{e}^{(x + y)^2}</span>）</span>的解的存在区间为 <span class="tex-math">(a, b)</span>，则 <span class="tex-math">a = -\infty</span> 或 <span class="tex-math">b = +\infty</span> 至少存在一个。</p>
<p><strong>Proof.</strong> 注意到 <span class="tex-math tex-display">(y^2 - 2y - 3)\mathrm{e}^{(x + y)^2} = (y - 3)(y + 1)\mathrm{e}^{(x + y)^2}</span> 满足解的唯一性条件，且</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">y \equiv 3</span> 与 <span class="tex-math">y \equiv -1</span> 是两解；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p><span class="tex-math">-1 &lt; y_0 &lt; 3</span> 时，解永远在 <span class="tex-math">-1 &lt; y &lt; 3</span> 之间；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p><span class="tex-math">y_0 &gt; 3</span> 时，此时解必满足 <span class="tex-math">y &gt; 3</span> 成立（<span class="tex-math">y \equiv 3</span> 为一解且过一点的解唯一），此时 <span class="tex-math">f(x, y) &gt; 0</span> 恒成立，解向左延伸能延伸至负无穷；</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p><span class="tex-math">y_0 &lt; -1</span> 时，同理，<span class="tex-math">f(x, y) &gt; 0</span> 会恒成立，向右延伸又不能越过 <span class="tex-math">y = -1</span>。此时 <span class="tex-math">b = +\infty</span>。</p>
</dd>
</dl>
<p>对本题来说，虽然没有给出初值条件，但我们可以把通解中的常数 <span class="tex-math">C</span> 看作“初值”来用相同的方法分析。</p>
</div>

## 七、（本题 6 分）

<div class="exam-body" v-pre>
<p>方程 <span class="tex-math tex-display">\frac{\mathrm{d}y}{\mathrm{d}x} = f(x, y)</span> 满足 <span class="tex-math tex-display">f(x, y) = \begin{cases}
    1, &amp; (x, y) \neq (0, 0), \\
    0, &amp; (x, y) = (0, 0),
  \end{cases}</span> 并且有解 <span class="tex-math">y = \varphi(x)</span> 使得 <span class="tex-math tex-display">\frac{\mathrm{d}\varphi(x)}{\mathrm{d}x} = f(x, \varphi(x)),</span> 求证：初值问题 <span class="tex-math tex-display">\frac{\mathrm{d}y}{\mathrm{d}x} = f(x, y);\qquad y(0) = 0</span> 无解。</p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</div>
