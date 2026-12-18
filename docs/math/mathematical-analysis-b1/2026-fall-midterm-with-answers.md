---
title: "2026 年秋季学期数学分析 B1 期中试卷及参考解答"
---

# 2026 年秋季学期数学分析 B1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b1/2026-fall-midterm) / [答案](/math/mathematical-analysis-b1/2026-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/pdf/2026-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b1/pdf/2026-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/latex/2026-fall-midterm/2026-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b1/raw/2026-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>计算以下极限（每小题 6 分，共 36 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\left(\sqrt{n^2-2n}-\sqrt{n^2+n}\right)</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\text{原式}=\lim_{n\to\infty}\frac{(n^2-2n)-(n^2+n)}{\sqrt{n^2-2n}+\sqrt{n^2+n}}
=\lim_{n\to\infty}\frac{-3n}{\sqrt{n^2-2n}+\sqrt{n^2+n}}=-\frac32.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\left(2^{-n}+3^{-n}+5^{-n}\right)^{\frac1n}</span>.</p>
<p><strong>【解答】</strong> 提取最大项 <span class="tex-math">2^{-n}</span>， <span class="tex-math tex-display">\text{原式}=\lim_{n\to\infty}\frac12\left(1+\Bigl(\frac23\Bigr)^n+\Bigl(\frac25\Bigr)^n\right)^{\frac1n}=\frac12\cdot1^0=\frac12.</span> （注：也可用夹逼定理求解。）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{n\to\infty}\left(1-\frac1{n^2}\right)^n</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\text{原式}=\exp\left\{\lim_{n\to\infty}n\ln\left(1-\frac1{n^2}\right)\right\}
=\exp\left\{\lim_{n\to\infty}n\cdot\left(-\frac1{n^2}\right)\right\}=e^0=1.</span> （注：也可利用重要极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}\left(1-\frac1{n^2}\right)^{n^2}=e^{-1}</span>，原式 <span class="tex-math">=\left(e^{-1}\right)^{\lim_{n\to\infty}1/n}=e^0=1</span>。）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to1^+}\frac{\sqrt x-1+\sqrt{x-1}}{\sqrt{x^3-1}}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math">\sqrt x-1=\dfrac{x-1}{\sqrt x+1}</span>，分母 <span class="tex-math">\sqrt{x^3-1}=\sqrt{x-1}\sqrt{x^2+x+1}</span>， <span class="tex-math tex-display">\text{原式}=\lim_{x\to1^+}\frac{\frac{\sqrt{x-1}}{\sqrt x+1}+1}{\sqrt{x^2+x+1}}=\frac1{\sqrt3}=\frac{\sqrt3}3.</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\left(\frac1{\sin^2x}-\frac1{\ln(1+x^2)}\right)</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\text{原式}=\lim_{x\to0}\frac{\ln(1+x^2)-\sin^2x}{\sin^2x\ln(1+x^2)}
=\lim_{x\to0}\frac{\bigl(x^2-\frac{x^4}2\bigr)-\bigl(x^2-\frac{x^4}3\bigr)+o(x^4)}{x^4}=-\frac16.</span> （注：通分后连续使用洛必达法则同样可以求解。）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to\infty}x^2\left(e^{\frac1x}-1-\frac1x\right)</span>.</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">t=1/x</span>， <span class="tex-math tex-display">\text{原式}=\lim_{t\to0}\frac{e^t-1-t}{t^2}=\lim_{t\to0}\frac{\frac12t^2+o(t^2)}{t^2}=\frac12.</span> （注：洛必达法则求导两次同样可以求解。）</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>（10 分）设数列 <span class="tex-math">\{a_n\}</span> 满足 <span class="tex-math">a_1=\dfrac12</span>，且 <span class="tex-math">a_{n+1}=a_n(1-a_n)</span>，求 <span class="tex-math">\displaystyle\lim_{n\to\infty}na_n</span>。</p>
<p><strong>【解答】</strong> 1. 先证 <span class="tex-math">a_n\to0</span>。<span class="tex-math">a_{n+1}=a_n(1-a_n)&lt;a_n</span>，单调递减且有下界 <span class="tex-math">0</span>，极限存在。设极限为 <span class="tex-math">l</span>，则 <span class="tex-math">l=l(1-l)</span>，解得 <span class="tex-math">l=0</span>。</p>
<p>2. 求极限。<span class="tex-math">\dfrac1{a_{n+1}}=\dfrac1{a_n(1-a_n)}=\dfrac1{a_n}+\dfrac1{1-a_n}</span>。由 Stolz 定理有 <span class="tex-math tex-display">\lim_{n\to\infty}na_n=\lim_{n\to\infty}\frac n{1/a_n}=\lim_{n\to\infty}\frac1{1/a_{n+1}-1/a_n}=\lim_{n\to\infty}(1-a_n)=1.</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（10 分）设函数 <span class="tex-math">y=y(x)</span> 由方程 <span class="tex-math">x+y=e^{x-y}</span> 确定，求 <span class="tex-math">y'</span> 和 <span class="tex-math">y''</span>（结果用 <span class="tex-math">x</span> 和 <span class="tex-math">y</span> 表示）。</p>
<p><strong>【解答】</strong> 对 <span class="tex-math">x</span> 求导有 <span class="tex-math">1+y'=e^{x-y}(1-y')</span>。整理得 <span class="tex-math">y'=\dfrac{x+y-1}{x+y+1}</span>。</p>
<p>求二阶导数得 <span class="tex-math tex-display">y''=\frac{(1+y')(x+y+1)-(x+y-1)(1+y')}{(x+y+1)^2}=\frac{2(1+y')}{(x+y+1)^2}=\frac{4(x+y)}{(x+y+1)^3}.</span></p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（15 分）设函数 <span class="tex-math">f(x)=\begin{cases}e^x-2x-1,&amp;x&lt;0\\x^2-3x+a,&amp;x\geqslant0\end{cases}</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>确定 <span class="tex-math">a</span> 使 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处连续；当 <span class="tex-math">a=1</span> 时，指出间断点类型。</p>
<p><strong>【解答】</strong> <span class="tex-math">\displaystyle\lim_{x\to0^-}f(x)=0</span>，<span class="tex-math">\displaystyle\lim_{x\to0^+}f(x)=a</span>。要使连续，需 <span class="tex-math">a=0</span>。当 <span class="tex-math">a=1</span> 时，为跳跃间断点。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>令 <span class="tex-math">a=1</span>，求方程 <span class="tex-math">f(x)=0</span> 在区间 <span class="tex-math">[-1,3]</span> 上的实根个数。</p>
<p><strong>【解答】</strong> <span class="tex-math">x&lt;0</span> 时，<span class="tex-math">f'(x)=e^x-2&lt;0</span>，<span class="tex-math">f(x)</span> 严格递减。又 <span class="tex-math">f(-1)=1/e+1&gt;0</span>，<span class="tex-math">\displaystyle\lim_{x\to0^-}f(x)=0</span>，故 <span class="tex-math">f(x)&gt;0</span> 恒成立，无零点。</p>
<p><span class="tex-math">x\geqslant0</span> 时，<span class="tex-math">f'(x)=2x-3</span>，所以 <span class="tex-math">f(x)</span> 在 <span class="tex-math">(0,1.5)</span> 上严格递减，在 <span class="tex-math">(1.5,3)</span> 上严格递增。因为 <span class="tex-math">f(0)=1&gt;0</span>，<span class="tex-math">f(1.5)=-1.25&lt;0</span>，由零点定理及单调性知，在 <span class="tex-math">(0,1.5)</span> 内存在唯一零点；同理，<span class="tex-math">f(1.5)&lt;0</span>，<span class="tex-math">f(3)=1&gt;0</span>，由零点定理及单调性知，在 <span class="tex-math">(1.5,3)</span> 内存在唯一零点。共两个实根。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>令 <span class="tex-math">a=1</span>，求 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[-1,3]</span> 上的最大值和最小值。</p>
<p><strong>【解答】</strong> 显然 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[-1,3]</span> 上连续，因此存在最大值和最小值。求导得 <span class="tex-math tex-display">f'(x)=\begin{cases}e^x-2,&amp;-1&lt;x&lt;0\\2x-3,&amp;0&lt;x&lt;3\end{cases}.</span></p>
<p>当 <span class="tex-math">-1&lt;x&lt;0</span> 时，<span class="tex-math">f'(x)&lt;0</span>；当 <span class="tex-math">0&lt;x&lt;3</span> 时，令 <span class="tex-math">f'(x)=0</span> 得驻点 <span class="tex-math">x=1.5</span>。</p>
<p>比较端点、分段点和驻点处的函数值：<span class="tex-math">f(-1)=1/e+1</span>，<span class="tex-math">f(0)=1</span>，<span class="tex-math">f(1.5)=-1.25</span>，<span class="tex-math">f(3)=1</span>。</p>
<p>因此，最大值为 <span class="tex-math">1/e+1</span>（在 <span class="tex-math">x=-1</span> 处取得），最小值为 <span class="tex-math">-1.25</span>（在 <span class="tex-math">x=1.5</span> 处取得）。</p>
<p>（注：列表讨论单调性并比较极值和端点值，同样可以求解。）</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（15 分）设函数 <span class="tex-math">f(x)=\ln(1+x)-x+\dfrac12x^2</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求 <span class="tex-math">f(x)</span> 的二阶导数 <span class="tex-math">f''(x)</span>，并写出 <span class="tex-math">f(x)</span> 在 <span class="tex-math">x=0</span> 处的带 Peano 余项的 4 次 Maclaurin 公式。</p>
<p><strong>【解答】</strong> <span class="tex-math">f'(x)=\dfrac1{1+x}-1+x</span>，<span class="tex-math">f''(x)=-\dfrac1{(1+x)^2}+1=\dfrac{x(x+2)}{(1+x)^2}</span>。</p>
<p>利用 <span class="tex-math">\ln(1+x)</span> 的 Maclaurin 公式 <span class="tex-math">\ln(1+x)=x-\dfrac{x^2}2+\dfrac{x^3}3-\dfrac{x^4}4+o(x^4)</span>，代入得 <span class="tex-math tex-display">f(x)=\left(x-\frac{x^2}2+\frac{x^3}3-\frac{x^4}4\right)-x+\frac12x^2=\frac13x^3-\frac14x^4+o(x^4).</span> （注：若逐次求导算出 <span class="tex-math">f'''(0)=2</span>，<span class="tex-math">f^{(4)}(0)=-6</span> 后写出公式，同样可以求解。若先通分为 <span class="tex-math">f'(x)=\dfrac{x^2}{1+x}</span> 再求导同样可以求解。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设曲线 <span class="tex-math">y=f(x)</span> 在点 <span class="tex-math">P(t,f(t))</span> 处的切线交 <span class="tex-math">x</span> 轴于点 <span class="tex-math">(u(t),0)</span>，求 <span class="tex-math">u(t)</span> 的表达式。</p>
<p><strong>【解答】</strong> 切线：<span class="tex-math">y-f(t)=f'(t)(x-t)</span>。令 <span class="tex-math">y=0</span> 得 <span class="tex-math">u(t)=t-\dfrac{f(t)}{f'(t)}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算极限 <span class="tex-math">\displaystyle\lim_{t\to0}\frac{f(u(t))}{t^3}</span>.</p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">u(t)=t-\frac{\frac13t^3-\frac14t^4+o(t^4)}{t^2-t^3+o(t^3)}=\frac23t-\frac1{12}t^2+o(t^2).</span> 代入得 <span class="tex-math">f(u(t))=\dfrac8{81}t^3+o(t^3)</span>。极限为 <span class="tex-math">\dfrac8{81}</span>。</p>
<p>（注：若未提取主部直接硬算，正确得出 <span class="tex-math">8/81</span> 同样正确。）</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，在 <span class="tex-math">(0,1)</span> 内二阶可导，<span class="tex-math">f''(x)&gt;0</span>，<span class="tex-math">f(0)=0</span>，<span class="tex-math">f(1)=1</span>。证明：存在唯一 <span class="tex-math">x_0\in(0,1)</span> 使 <span class="tex-math">f(x_0)=1-x_0</span>。</p>
<p><strong>【解答】</strong> 证明：1. 存在性：令 <span class="tex-math">F(x)=f(x)+x-1</span>。<span class="tex-math">F(0)=-1&lt;0</span>，<span class="tex-math">F(1)=1&gt;0</span>。由零点定理，存在 <span class="tex-math">x_0\in(0,1)</span> 使 <span class="tex-math">F(x_0)=0</span>，即 <span class="tex-math">f(x_0)=1-x_0</span>。</p>
<p>2. 唯一性：</p>
<p><strong>方法 1（利用严格凸性定义）</strong>：因为 <span class="tex-math">F''(x)=f''(x)&gt;0</span>，所以 <span class="tex-math">F(x)</span> 在 <span class="tex-math">[0,1]</span> 上是严格凸函数。假设 <span class="tex-math">F(x)</span> 存在两个零点 <span class="tex-math">x_1&lt;x_2</span>，由 <span class="tex-math">F(0)=-1&lt;0</span>，<span class="tex-math">F(1)=1&gt;0</span> 知 <span class="tex-math">0&lt;x_1&lt;x_2&lt;1</span>。将 <span class="tex-math">x_1</span> 写为 <span class="tex-math">0</span> 和 <span class="tex-math">x_2</span> 的凸组合：<span class="tex-math">x_1=\left(1-\dfrac{x_1}{x_2}\right)\cdot0+\dfrac{x_1}{x_2}\cdot x_2</span>。由严格凸性有 <span class="tex-math tex-display">F(x_1)&lt;\left(1-\frac{x_1}{x_2}\right)F(0)+\frac{x_1}{x_2}F(x_2)=-\left(1-\frac{x_1}{x_2}\right)&lt;0,</span> 这与 <span class="tex-math">F(x_1)=0</span> 矛盾，故唯一性成立。</p>
<p><strong>方法 2（利用导数与罗尔定理）</strong>：因为 <span class="tex-math">F''(x)=f''(x)&gt;0</span>，所以 <span class="tex-math">F'(x)</span> 在 <span class="tex-math">(0,1)</span> 上严格递增。假设 <span class="tex-math">F(x)</span> 存在两个零点 <span class="tex-math">x_1&lt;x_2</span>，由罗尔定理，存在 <span class="tex-math">\xi\in(x_1,x_2)</span> 使 <span class="tex-math">F'(\xi)=0</span>。因为 <span class="tex-math">F(0)=-1&lt;0</span> 且 <span class="tex-math">F(x_1)=0</span>，故由拉格朗日中值定理知存在 <span class="tex-math">\eta\in(0,x_1)</span> 使 <span class="tex-math">F'(\eta)=\dfrac{F(x_1)-F(0)}{x_1-0}=\dfrac1{x_1}&gt;0</span>。因为 <span class="tex-math">\eta&lt;x_1&lt;\xi</span>，且 <span class="tex-math">F'(x)</span> 严格递增，所以 <span class="tex-math">F'(\eta)&lt;F'(\xi)=0</span>。这与 <span class="tex-math">F'(\eta)&gt;0</span> 矛盾。故唯一性成立。</p>
<p>（注：选用上述任一方法证明唯一性，只要逻辑严密均可。）</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（6 分）设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,1]</span> 上连续，在 <span class="tex-math">(0,1)</span> 内可导，且满足 <span class="tex-math">f(0)=0</span>，<span class="tex-math">f(1)=1</span>。证明：对任意正整数 <span class="tex-math">n</span>，存在互不相同的 <span class="tex-math">\xi_1,\xi_2,\ldots,\xi_n\in(0,1)</span>，使得 <span class="tex-math">\displaystyle\sum_{i=1}^n\frac1{f'(\xi_i)}=n</span>。</p>
<p><strong>【解答】</strong> 证明：1. 当 <span class="tex-math">n=1</span> 时，由拉格朗日中值定理，存在 <span class="tex-math">\xi_1\in(0,1)</span> 使得 <span class="tex-math">f'(\xi_1)=1</span>，此时 <span class="tex-math">\displaystyle\sum_{i=1}^1\frac1{f'(\xi_i)}=1</span>，结论成立。</p>
<p>下面设 <span class="tex-math">n\geqslant2</span>。令 <span class="tex-math">x_0=0</span>，<span class="tex-math">x_n=1</span>。依次对 <span class="tex-math">i=n-1,n-2,\ldots,1</span> 应用连续函数的介值定理。因为 <span class="tex-math">f(x_0)=0&lt;\dfrac in&lt;f(x_{i+1})=\dfrac{i+1}n</span>，所以在 <span class="tex-math">(x_0,x_{i+1})</span> 内存在 <span class="tex-math">x_i</span>，使得 <span class="tex-math">f(x_i)=\dfrac in</span>。由 <span class="tex-math">x_0&lt;x_i&lt;x_{i+1}</span> 归纳可知，存在 <span class="tex-math">0=x_0&lt;x_1&lt;\cdots&lt;x_n=1</span>，且 <span class="tex-math">f(x_i)=\dfrac in</span> <span class="tex-math">(i=1,2,\ldots,n-1)</span>。</p>
<p>2. 对每个子区间 <span class="tex-math">[x_{i-1},x_i]</span> <span class="tex-math">(i=1,2,\ldots,n)</span>，由拉格朗日中值定理，存在 <span class="tex-math">\xi_i\in(x_{i-1},x_i)</span>，使得 <span class="tex-math tex-display">f'(\xi_i)=\frac{f(x_i)-f(x_{i-1})}{x_i-x_{i-1}}=\frac{\frac in-\frac{i-1}n}{x_i-x_{i-1}}=\frac1{n(x_i-x_{i-1})}.</span> 因为 <span class="tex-math">x_i</span> 严格递增，所以 <span class="tex-math">\xi_1,\xi_2,\ldots,\xi_n</span> 互不相同。</p>
<p>3. 将 <span class="tex-math">f'(\xi_i)</span> 的表达式取倒数得 <span class="tex-math">\dfrac1{f'(\xi_i)}=n(x_i-x_{i-1})</span>。对 <span class="tex-math">i</span> 从 <span class="tex-math">1</span> 到 <span class="tex-math">n</span> 求和得 <span class="tex-math tex-display">\sum_{i=1}^n\frac1{f'(\xi_i)}=\sum_{i=1}^nn(x_i-x_{i-1})=n\bigl[(x_1-x_0)+(x_2-x_1)+\cdots+(x_n-x_{n-1})\bigr]=n(x_n-x_0)=n,</span> 即结论成立。<span class="tex-math">\square</span></p>
</dd>
</dl>
</div>
