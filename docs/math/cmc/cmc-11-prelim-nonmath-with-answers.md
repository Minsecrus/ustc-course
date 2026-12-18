---
title: "第 11 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答"
---

# 第 11 届全国大学生数学竞赛初赛（非数学类）试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/cmc/cmc-11-prelim-nonmath) / [答案](/math/cmc/cmc-11-prelim-nonmath-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/pdf/cmc-11-prelim-nonmath-with-answers.pdf) · [⬇️ 下载 PDF（92 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/cmc/pdf/cmc-11-prelim-nonmath-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/latex/cmc-11-prelim-nonmath/cmc-11-prelim-nonmath.tex) · [🗂️ 原合集（第 28 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf) · [🗂️ 原合集（第 210-213 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/cmc/raw/cmc-collection-2009-2021.pdf)

</div>

## 一、填空题（本题满分 30 分，共 5 小题，每小题 6 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p><span class="tex-math">\displaystyle\lim_{x\to0}\frac{\ln\left(\mathrm{e}^{\sin x}+\sqrt[3]{1-\cos x}\right)-\sin x}{\arctan\left(4\sqrt[3]{1-\cos x}\right)}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 答案：<span class="tex-math">\dfrac{1}{4}</span>.</p>
<p>解： <span class="tex-math tex-display">\begin{align*}
&amp;\lim_{x\to0}\frac{\ln\left(\mathrm{e}^{\sin x}+\sqrt[3]{1-\cos x}\right)-\sin x}{\arctan\left(4\sqrt[3]{1-\cos x}\right)}
=\lim_{x\to0}\frac{\left(\mathrm{e}^{\sin x}-1\right)+\sqrt[3]{1-\cos x}}{4\sqrt[3]{1-\cos x}}-\lim_{x\to0}\frac{\sin x}{4\sqrt[3]{1-\cos x}}\\
={}&amp;\lim_{x\to0}\frac{\left(\mathrm{e}^{\sin x}-1\right)}{4\left(\dfrac{x^2}{2}\right)^{1/3}}+\frac{1}{4}-\lim_{x\to0}\frac{\sin x}{4\left(\dfrac{x^2}{2}\right)^{1/3}}=\frac{1}{4}.
\end{align*}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设隐函数 <span class="tex-math">y=y(x)</span> 由方程 <span class="tex-math">y^2(x-y)=x^2</span> 所确定，则 <span class="tex-math">\displaystyle\int\frac{\mathrm{d}x}{y^2}=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 答案：<span class="tex-math">\dfrac{3y}{x}-2\ln\left|\dfrac{y}{x}\right|+C</span>.</p>
<p>解：令 <span class="tex-math">y=tx</span>，则 <span class="tex-math">x=\dfrac{1}{t^2(1-t)}</span>，<span class="tex-math">y=\dfrac{1}{t(1-t)}</span>，<span class="tex-math">\mathrm{d}x=\dfrac{-2+3t}{t^3(1-t)^2}\,\mathrm{d}t</span>，这样， <span class="tex-math tex-display">\int\frac{\mathrm{d}x}{y^2}=\int\frac{-2+3t}{t}\,\mathrm{d}t=3t-2\ln|t|+C=\frac{3y}{x}-2\ln\left|\frac{y}{x}\right|+C.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>定积分 <span class="tex-math">\displaystyle\int_0^{\frac{\pi}{2}}\frac{\mathrm{e}^x(1+\sin x)}{1+\cos x}\,\mathrm{d}x=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 答案：<span class="tex-math">\mathrm{e}^{\frac{\pi}{2}}</span>.</p>
<p>解： <span class="tex-math tex-display">\begin{align*}
\int_0^{\frac{\pi}{2}}\frac{\mathrm{e}^x(1+\sin x)}{1+\cos x}\,\mathrm{d}x
&amp;=\int_0^{\frac{\pi}{2}}\frac{\mathrm{e}^x}{1+\cos x}\,\mathrm{d}x+\int_0^{\frac{\pi}{2}}\frac{\sin x}{1+\cos x}\,\mathrm{d}\mathrm{e}^x\\
&amp;=\int_0^{\frac{\pi}{2}}\frac{\mathrm{e}^x}{1+\cos x}\,\mathrm{d}x+\left.\frac{\sin x\,\mathrm{e}^x}{1+\cos x}\right|_0^{\frac{\pi}{2}}-\int_0^{\frac{\pi}{2}}\mathrm{e}^x\,\frac{\cos x(1+\cos x)+\sin^2x}{(1+\cos x)^2}\,\mathrm{d}x\\
&amp;=\int_0^{\frac{\pi}{2}}\frac{\mathrm{e}^x}{1+\cos x}\,\mathrm{d}x+\left.\frac{\sin x\,\mathrm{e}^x}{1+\cos x}\right|_0^{\frac{\pi}{2}}-\int_0^{\frac{\pi}{2}}\frac{\mathrm{e}^x}{1+\cos x}\,\mathrm{d}x=\mathrm{e}^{\frac{\pi}{2}}.
\end{align*}</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>已知 <span class="tex-math">\mathrm{d}u(x,y)=\dfrac{y\,\mathrm{d}x-x\,\mathrm{d}y}{3x^2-2xy+3y^2}</span>，则 <span class="tex-math">u(x,y)=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 答案：<span class="tex-math">u(x,y)=\dfrac{1}{2\sqrt{2}}\arctan\dfrac{3}{2\sqrt{2}}\left(\dfrac{x}{y}-\dfrac{1}{3}\right)+C</span>.</p>
<p>解： <span class="tex-math tex-display">\mathrm{d}u(x,y)=\frac{y\,\mathrm{d}x-x\,\mathrm{d}y}{3x^2-2xy+3y^2}=\frac{\mathrm{d}\left(\dfrac{x}{y}\right)}{3\left(\dfrac{x}{y}\right)^2-\dfrac{2x}{y}+3}=\frac{1}{2\sqrt{2}}\,\mathrm{d}\arctan\frac{3}{2\sqrt{2}}\left(\frac{x}{y}-\frac{1}{3}\right).</span> 所以，<span class="tex-math">u(x,y)=\dfrac{1}{2\sqrt{2}}\arctan\dfrac{3}{2\sqrt{2}}\left(\dfrac{x}{y}-\dfrac{1}{3}\right)+C</span>.</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>设 <span class="tex-math">a,b,c,\mu&gt;0</span>，曲面 <span class="tex-math">xyz=\mu</span> 与曲面 <span class="tex-math">\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}+\dfrac{z^2}{c^2}=1</span> 相切，则 <span class="tex-math">\mu=</span><span class="blank"></span>.</p>
<p><strong>【解答】</strong> 答案：<span class="tex-math">\mu=\dfrac{abc}{3\sqrt{3}}</span>.</p>
<p>解：根据题意有：<span class="tex-math">yz=\dfrac{2x}{a^2}\lambda</span>，<span class="tex-math">xz=\dfrac{2y}{b^2}\lambda</span>，<span class="tex-math">xy=\dfrac{2z}{c^2}\lambda</span>，以及 <span class="tex-math tex-display">\mu=2\lambda\frac{x^2}{a^2},\quad \mu=2\lambda\frac{y^2}{b^2},\quad \mu=2\lambda\frac{z^2}{c^2},</span> 从而得：<span class="tex-math">\mu=\dfrac{8\lambda^3}{a^2b^2c^2}</span>，<span class="tex-math">3\mu=2\lambda</span>，联立解得：<span class="tex-math">\mu=\dfrac{abc}{3\sqrt{3}}</span>.</p>
</dd>
</dl>
</div>

## 二、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>计算三重积分 <span class="tex-math">\displaystyle\iiint_{\Omega}\frac{xyz}{x^2+y^2}\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z</span>，其中 <span class="tex-math">\Omega</span> 是由曲面 <span class="tex-math">\left(x^2+y^2+z^2\right)^2=2xy</span> 围成的区域在第一卦限部分.</p>
<p><strong>【解答】</strong> 解：采用“球面坐标”计算，并利用对称性，得 <span class="tex-math tex-display">\begin{align*}
I&amp;=2\int_0^{\frac{\pi}{4}}\mathrm{d}\theta\int_0^{\frac{\pi}{2}}\mathrm{d}\varphi\int_0^{\sqrt{2}\sin\varphi\sqrt{\sin\theta\cos\theta}}\frac{\rho^3\sin^2\varphi\cos\theta\sin\theta\cos\varphi}{\rho^2\sin^2\varphi}\,\rho^2\sin\varphi\,\mathrm{d}\rho \qquad\text{\text{------5 分}}\\
&amp;=2\int_0^{\frac{\pi}{4}}\sin\theta\cos\theta\,\mathrm{d}\theta\int_0^{\frac{\pi}{2}}\sin\varphi\cos\varphi\,\mathrm{d}\varphi\int_0^{\sqrt{2}\sin\varphi\sqrt{\sin\theta\cos\theta}}\rho^3\,\mathrm{d}\rho\\
&amp;=2\int_0^{\frac{\pi}{4}}\sin^3\theta\cos^3\theta\,\mathrm{d}\theta\int_0^{\frac{\pi}{2}}\sin^5\varphi\cos\varphi\,\mathrm{d}\varphi \qquad\text{\text{------10 分}}\\
&amp;=\frac{1}{4}\int_0^{\frac{\pi}{4}}\sin^32\theta\,\mathrm{d}\theta\int_0^{\frac{\pi}{2}}\sin^5\varphi\,\mathrm{d}(\sin\varphi)\\
&amp;=\frac{1}{48}\int_0^{\frac{\pi}{2}}\sin^3t\,\mathrm{d}t=\frac{1}{48}\cdot\frac{2}{3}=\frac{1}{72}. \qquad\text{\text{------14 分}}
\end{align*}</span></p>
</div>

## 三、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上可微，<span class="tex-math">f(0)=0</span>，且存在常数 <span class="tex-math">A&gt;0</span>，使得 <span class="tex-math">|f'(x)|\leq A|f(x)|</span> 在 <span class="tex-math">[0,+\infty)</span> 上成立，试证明在 <span class="tex-math">(0,+\infty)</span> 上有 <span class="tex-math">f(x)\equiv0</span>.</p>
<p><strong>【解答】</strong> 证明：设 <span class="tex-math">x_0\in\left[0,\dfrac{1}{2A}\right]</span>，使得 <span class="tex-math">|f(x_0)|=\max\left\{|f(x)|\,\middle|\,x\in\left[0,\dfrac{1}{2A}\right]\right\}</span>，<span class="nodecor">——5 分</span> <span class="tex-math tex-display">|f(x_0)|=|f(0)+f'(\xi)x_0|\leq A|f(x_0)|\frac{1}{2A}=\frac{1}{2}|f(x_0)|,\quad\text{只有 } |f(x_0)|=0.</span> 故当 <span class="tex-math">x\in\left[0,\dfrac{1}{2A}\right]</span> 时，<span class="tex-math">f(x)\equiv0</span>.<span class="nodecor">——12 分</span></p>
<p>递推可得，对所有的 <span class="tex-math">x\in\left[\dfrac{k-1}{2A},\dfrac{k}{2A}\right]</span>，<span class="tex-math">k=1,2,\cdots\cdots</span>，均有 <span class="tex-math">f(x)\equiv0</span>.<span class="nodecor">——14 分</span></p>
</div>

## 四、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>计算积分 <span class="tex-math">\displaystyle I=\int_0^{2\pi}\mathrm{d}\phi\int_0^{\pi}\mathrm{e}^{\sin\theta(\cos\phi-\sin\phi)}\sin\theta\,\mathrm{d}\theta</span>.</p>
<p><strong>【解答】</strong> 解：设球面 <span class="tex-math">\Sigma:x^2+y^2+z^2=1</span>，由球面参数方程 <span class="tex-math tex-display">x=\sin\theta\cos\phi,\quad y=\sin\theta\sin\phi,\quad z=\cos\theta</span> 知 <span class="tex-math">\mathrm{d}S=\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi</span>，所以，所求积分可化为第一型曲面积分 <span class="tex-math tex-display">I=\iint_{\Sigma}\mathrm{e}^{x-y}\,\mathrm{d}S. \tag*{\text{------4 分}}</span></p>
<p>设平面 <span class="tex-math">P_t</span>：<span class="tex-math">\dfrac{x-y}{\sqrt{2}}=t</span>，<span class="tex-math">-1\leq t\leq1</span>，其中 <span class="tex-math">t</span> 为平面 <span class="tex-math">P_t</span> 被球面截下部分中心到原点距离. 用平面 <span class="tex-math">P_t</span> 分割球面 <span class="tex-math">\Sigma</span>，球面在平面 <span class="tex-math">P_t,P_{t+\mathrm{d}t}</span> 之间的部分形如圆台外表面状，记为 <span class="tex-math">\Sigma_{t,\mathrm{d}t}</span>. 被积函数在其上为 <span class="tex-math">\mathrm{e}^{x-y}=\mathrm{e}^{\sqrt{2}t}</span>.<span class="nodecor">——8 分</span></p>
<p>由于 <span class="tex-math">\Sigma_{t,\mathrm{d}t}</span> 半径为 <span class="tex-math">r_t=\sqrt{1-t^2}</span>，半径的增长率为 <span class="tex-math">\mathrm{d}\sqrt{1-t^2}=\dfrac{-t\,\mathrm{d}t}{\sqrt{1-t^2}}</span> 就是 <span class="tex-math">\Sigma_{t,\mathrm{d}t}</span> 上下底半径之差. 记圆台外表面斜高为 <span class="tex-math">h_t</span>，则由微元法知 <span class="tex-math">\mathrm{d}t^2+\left(\mathrm{d}\sqrt{1-t^2}\right)^2=h_t^2</span>，得到 <span class="tex-math">h_t=\dfrac{\mathrm{d}t}{\sqrt{1-t^2}}</span>，所以 <span class="tex-math">\Sigma_{t,\mathrm{d}t}</span> 的面积为 <span class="tex-math">\mathrm{d}S=2\pi r_th_t=2\pi\,\mathrm{d}t</span>，<span class="nodecor">——12 分</span> <span class="tex-math tex-display">I=\int_{-1}^{1}\mathrm{e}^{\sqrt{2}t}\,2\pi\,\mathrm{d}t=\left.\frac{2\pi}{\sqrt{2}}\mathrm{e}^{\sqrt{2}t}\right|_{-1}^{1}=\sqrt{2}\pi\left(\mathrm{e}^{\sqrt{2}}-\mathrm{e}^{-\sqrt{2}}\right). \tag*{\text{------14 分}}</span></p>
</div>

## 五、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 是仅有正实根的多项式函数，满足 <span class="tex-math">\dfrac{f'(x)}{f(x)}=-\displaystyle\sum_{n=0}^{+\infty}c_nx^n</span>，证明：<span class="tex-math">c_n&gt;0\ (n\geq0)</span>，极限 <span class="tex-math">\displaystyle\lim_{n\to+\infty}\frac{1}{\sqrt[n]{c_n}}</span> 存在，且等于 <span class="tex-math">f(x)</span> 的最小根.</p>
<p><strong>【解答】</strong> 证明：由 <span class="tex-math">f(x)</span> 为仅有正实根的多项式，不妨设 <span class="tex-math">f(x)</span> 的全部根为 <span class="tex-math">0&lt;a_1&lt;a_2&lt;\cdots&lt;a_k</span>，这样， <span class="tex-math tex-display">f(x)=A(x-a_1)^{r_1}\cdots(x-a_k)^{r_k},</span> 其中 <span class="tex-math">r_i</span> 为对应根 <span class="tex-math">a_i</span> 的重数（<span class="tex-math">i=1,\cdots,k,\ r_k\geq1</span>）.<span class="nodecor">——2 分</span> <span class="tex-math tex-display">f'(x)=Ar_1(x-a_1)^{r_1-1}\cdots(x-a_k)^{r_k}+\cdots+Ar_k(x-a_1)^{r_1}\cdots(x-a_k)^{r_k-1},</span> 所以，<span class="tex-math">f'(x)=f(x)\left(\dfrac{r_1}{x-a_1}+\cdots+\dfrac{r_k}{x-a_k}\right)</span>，从而， <span class="tex-math tex-display">-\frac{f'(x)}{f(x)}=\frac{r_1}{a_1}\cdot\frac{1}{1-\frac{x}{a_1}}+\cdots+\frac{r_k}{a_k}\cdot\frac{1}{1-\frac{x}{a_k}}. \tag*{\text{------6 分}}</span></p>
<p>若 <span class="tex-math">|x|&lt;a_1</span>，则 <span class="tex-math tex-display">-\frac{f'(x)}{f(x)}=\frac{r_1}{a_1}\cdot\sum_{n=0}^{\infty}\left(\frac{x}{a_1}\right)^n+\cdots+\frac{r_k}{a_k}\cdot\sum_{n=0}^{\infty}\left(\frac{x}{a_k}\right)^n=\sum_{n=0}^{\infty}\left(\frac{r_1}{a_1^{\,n+1}}+\cdots+\frac{r_k}{a_k^{\,n+1}}\right)x^n.</span> 而 <span class="tex-math">-\dfrac{f'(x)}{f(x)}=\displaystyle\sum_{n=0}^{\infty}c_nx^n</span>，由幂级数的唯一性知 <span class="tex-math tex-display">\begin{align*}
c_n&amp;=\frac{r_1}{a_1^{\,n+1}}+\cdots+\frac{r_k}{a_k^{\,n+1}}&gt;0, \tag*{\text{------9 分}}\\
\frac{c_n}{c_{n+1}}&amp;=\frac{\dfrac{r_1}{a_1^{\,n+1}}+\cdots+\dfrac{r_k}{a_k^{\,n+1}}}{\dfrac{r_1}{a_1^{\,n+2}}+\cdots+\dfrac{r_k}{a_k^{\,n+2}}}=a_1\cdot\frac{r_1+\cdots+\left(\dfrac{a_1}{a_k}\right)^{n+1}r_k}{r_1+\cdots+\left(\dfrac{a_1}{a_k}\right)^{n+2}r_k}.
\end{align*}</span> <span class="tex-math tex-display">\lim_{n\to\infty}\frac{c_n}{c_{n+1}}=a_1\cdot\frac{r_1+0+\cdots+0}{r_1+0+\cdots+0}=a_1&gt;0,\qquad \lim_{n\to\infty}\frac{c_{n+1}}{c_n}=\frac{1}{a_1}, \tag*{\text{------12 分}}</span> <span class="tex-math tex-display">\begin{gather*}
\lim_{n\to\infty}\frac{1}{n}\cdot\left(\ln\frac{c_2}{c_1}+\cdots+\ln\frac{c_{n+1}}{c_n}\right)=\ln\frac{1}{a_1},\\
\sqrt[n]{c_n}=\mathrm{e}^{\frac{\ln c_n}{n}}=\mathrm{e}^{\frac{\ln c_1}{n}+\frac{1}{n}\left(\ln\frac{c_2}{c_1}+\cdots+\ln\frac{c_{n+1}}{c_n}\right)}\to\mathrm{e}^{\ln\frac{1}{a_1}}=\frac{1}{a_1}.
\end{gather*}</span> 从而，<span class="tex-math">\displaystyle\lim_{n\to\infty}\frac{1}{\sqrt[n]{c_n}}=a_1</span>，即 <span class="tex-math">f(x)</span> 的最小正根.<span class="nodecor">——14 分</span></p>
</div>

## 六、（本题满分 14 分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f(x)</span> 在 <span class="tex-math">[0,+\infty)</span> 上具有连续导数，满足 <span class="tex-math tex-display">3\left[3+f^2(x)\right]f'(x)=2\left[1+f^2(x)\right]^2\mathrm{e}^{-x^2},</span> 且 <span class="tex-math">f(0)\leq1</span>. 证明：存在常数 <span class="tex-math">M&gt;0</span>，使得 <span class="tex-math">x\in[0,+\infty)</span> 时，恒有 <span class="tex-math">|f(x)|\leq M</span>.</p>
<p><strong>【解答】</strong> 证明：由于 <span class="tex-math">f'(x)&gt;0</span>，所以 <span class="tex-math">f(x)</span> 是 <span class="tex-math">[0,+\infty)</span> 上的严格增函数，故 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=L</span>（有限或为 <span class="tex-math">+\infty</span>）. 下面证明 <span class="tex-math">L\neq+\infty</span>.<span class="nodecor">——2 分</span></p>
<p>记 <span class="tex-math">y=f(x)</span>，将所给等式分离变量并积分得 <span class="tex-math">\displaystyle\int\frac{3+y^2}{(1+y^2)^2}\,\mathrm{d}y=\frac{2}{3}\int\mathrm{e}^{-x^2}\,\mathrm{d}x</span>，即 <span class="tex-math tex-display">\frac{y}{1+y^2}+2\arctan y=\frac{2}{3}\int_0^x\mathrm{e}^{-t^2}\,\mathrm{d}t+C, \tag*{\text{------6 分}}</span> 其中 <span class="tex-math">C=\dfrac{f(0)}{1+f^2(0)}+2\arctan f(0)</span>.<span class="nodecor">——8 分</span></p>
<p>若 <span class="tex-math">L=+\infty</span>，则对上式取极限 <span class="tex-math">x\to+\infty</span>，并利用 <span class="tex-math">\displaystyle\int_0^{+\infty}\mathrm{e}^{-t^2}\,\mathrm{d}t=\frac{\sqrt{\pi}}{2}</span>，得 <span class="tex-math">C=\pi-\dfrac{\sqrt{\pi}}{3}</span>.<span class="nodecor">——10 分</span></p>
<p>另一方面，令 <span class="tex-math">g(u)=\dfrac{u}{1+u^2}+2\arctan u</span>，则 <span class="tex-math">g'(u)=\dfrac{3+u^2}{(1+u^2)^2}&gt;0</span>，所以函数 <span class="tex-math">g(u)</span> 在 <span class="tex-math">(-\infty,+\infty)</span> 上严格单调增加. 因此，当 <span class="tex-math">f(0)\leq1</span> 时，<span class="tex-math">C=g(f(0))\leq g(1)=\dfrac{1+\pi}{2}</span>，但 <span class="tex-math">C&gt;\dfrac{2\pi-\sqrt{\pi}}{2}&gt;\dfrac{1+\pi}{2}</span>，矛盾，这就证明了 <span class="tex-math">\displaystyle\lim_{x\to+\infty}f(x)=L</span> 为有限数.</p>
<p>最后，取 <span class="tex-math">M=\max\{|f(0)|,|L|\}</span>，则 <span class="tex-math">|f(x)|\leq M</span>，<span class="tex-math">\forall x\in[0,+\infty)</span>.<span class="nodecor">——14 分</span></p>
</div>
