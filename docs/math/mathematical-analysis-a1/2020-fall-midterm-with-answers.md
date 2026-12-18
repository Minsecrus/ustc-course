---
title: "2020 年秋季学期数学分析 A1 期中试卷及参考解答"
---

# 2020 年秋季学期数学分析 A1 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-a1/2020-fall-midterm) / [答案](/math/mathematical-analysis-a1/2020-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/pdf/2020-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（81 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-a1/pdf/2020-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/latex/2020-fall-midterm/2020-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-a1/raw/2020-fall-midterm.pdf)

</div>

### 一、（10分）

<div class="exam-body" v-pre>
<p>假设 <span class="tex-math">\displaystyle\lim_{n\to\infty}(|a_1|+|a_2|+\cdots+|a_n|)=1</span>。证明极限 <span class="tex-math">\displaystyle\lim_{n\to\infty}(a_1+a_2+\cdots+a_n)</span> 存在。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">S_n=\sum_{k=1}^na_k,\ T_n=\sum_{k=1}^n|a_k|</span>。由 <span class="tex-math">T_n\to1</span>，任给 <span class="tex-math">\varepsilon&gt;0</span>，存在 <span class="tex-math">N</span>，使 <span class="tex-math">m&gt;n\ge N</span> 时 <span class="tex-math">|T_m-T_n|&lt;\varepsilon</span>。于是 <span class="tex-math">|S_m-S_n|\le T_m-T_n&lt;\varepsilon</span>，故 <span class="tex-math">S_n</span> 是 Cauchy 列，由实数完备性得其收敛。</p>
</div>

### 二、（10分）

<div class="exam-body" v-pre>
<p>已知 <span class="tex-math">\displaystyle\lim_{x\to0}\left(1+x+\frac{f(x)}x\right)^{1/x}=e^3</span>。求极限 <span class="tex-math">\displaystyle\lim_{x\to0}\frac{f(x)}{x^2}</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">u(x)=x+f(x)/x</span>。由题设（实数幂按正底数定义）及对数连续性， <span class="tex-math tex-display">\frac{\ln(1+u(x))}{x}\to3.</span> 因 <span class="tex-math">\ln(1+u(x))=x[\ln(1+u(x))/x]\to0</span>，故 <span class="tex-math">u(x)\to0</span>。充分近零时上述商非零，于是 <span class="tex-math tex-display">\frac{u(x)}x=\frac{\ln(1+u(x))}{x}\frac{u(x)}{\ln(1+u(x))}\to3.</span> 因此 <span class="tex-math">\boxed{\lim_{x\to0}f(x)/x^2=2}</span>。</p>
</div>

### 三、（10分）

<div class="exam-body" v-pre>
<p>证明：函数 <span class="tex-math">\sqrt x</span> 在 <span class="tex-math">(0,+\infty)</span> 一致连续；函数 <span class="tex-math">\dfrac1{\sqrt x}\sin\dfrac1x</span> 在 <span class="tex-math">(0,+\infty)</span> 非一致连续。</p>
<p><strong>【解答】</strong> （1）任取 <span class="tex-math">x,y&gt;0</span>，有 <span class="tex-math">|\sqrt x-\sqrt y|\le\sqrt{|x-y|}</span>（不妨 <span class="tex-math">x\ge y</span>，平方后等价于 <span class="tex-math">y\le\sqrt{xy}</span>）。对任意 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">\delta=\varepsilon^2</span>，则 <span class="tex-math">|x-y|&lt;\delta</span> 蕴含 <span class="tex-math">|\sqrt x-\sqrt y|&lt;\varepsilon</span>，故一致连续。</p>
<p>（2）记 <span class="tex-math">g(x)=x^{-1/2}\sin(1/x)</span>。取 <span class="tex-math">x_n=(2\pi n)^{-1}</span>、<span class="tex-math">y_n=(2\pi n+\pi/2)^{-1}</span>，则 <span class="tex-math">x_n,y_n&gt;0</span> 且 <span class="tex-math">|x_n-y_n|\to0</span>，但 <span class="tex-math tex-display">|g(x_n)-g(y_n)|=\sqrt{2\pi n+\pi/2}\to+\infty.</span> 这违反一致连续性对这样的两列所要求的函数值差趋于零，故 <span class="tex-math">g</span> 在 <span class="tex-math">(0,+\infty)</span> 上非一致连续。</p>
</div>

### 四、（10分）

<div class="exam-body" v-pre>
<p>Riemann 函数 <span class="tex-math tex-display">R(x)=\begin{cases}1,&amp;x=0,\\\dfrac1q,&amp;x=\dfrac pq\ (q&gt;0,p,q\text{为互素整数}),\\0,&amp;x\text{为无理数},\end{cases}</span> 是周期为1的函数。证明：<span class="tex-math">R(x)</span> 处处不可导。</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">x=p/q</span> 为既约有理数，则 <span class="tex-math">R(x)=1/q&gt;0</span>，而沿无理数趋近 <span class="tex-math">x</span> 的函数值均为零，故不连续，从而不可导。</p>
<p>若 <span class="tex-math">x</span> 无理，对每个正整数 <span class="tex-math">Q</span>，把 <span class="tex-math">0,x,\ldots,Qx</span> 的小数部分放入 <span class="tex-math">Q</span> 个半开等长区间，抽屉原理给出整数 <span class="tex-math">p,q</span>，<span class="tex-math">1\le q\le Q</span>，使 <span class="tex-math tex-display">0&lt;|qx-p|&lt;1/Q,\qquad |x-p/q|&lt;1/(qQ)\le1/q^2.</span> 约分后记为 <span class="tex-math">p_Q'/q_Q'</span>，仍有 <span class="tex-math">|x-p_Q'/q_Q'|&lt;1/(q_Q')^2</span>，且距离小于 <span class="tex-math">1/Q</span>，故逼近点趋于 <span class="tex-math">x</span>。既约分母必趋于无穷：否则存在分母有界的子列，而有界区间内分母有界的既约分数只有有限个，不可能趋于无理数 <span class="tex-math">x</span>。于是 <span class="tex-math tex-display">\left|\frac{R(p_Q'/q_Q')-R(x)}{p_Q'/q_Q'-x}\right|&gt;q_Q'\to\infty.</span> 差商不可能有有限极限。综上 <span class="tex-math">R</span> 处处不可导。</p>
</div>

### 五、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f\in C^2(\mathbb R)</span>，<span class="tex-math">f</span> 具有反函数 <span class="tex-math">g</span>，而且 <span class="tex-math">f(0)=0,\ f'(0)=2</span>。设 <span class="tex-math">F(x)=g(x^2)</span>，求 <span class="tex-math">F''(0)</span>。</p>
<p><strong>【解答】</strong> 由 <span class="tex-math">f(0)=0,\ f'(0)=2\ne0</span> 及 <span class="tex-math">f\in C^2</span>，反函数 <span class="tex-math">g</span> 在零点附近属于 <span class="tex-math">C^2</span>，且 <span class="tex-math">g'(0)=1/2</span>。因此 <span class="tex-math tex-display">F'(x)=2xg'(x^2),\qquad F''(x)=2g'(x^2)+4x^2g''(x^2),</span> 从而 <span class="tex-math">\boxed{F''(0)=1}</span>。</p>
</div>

### 六、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">A=\{\alpha\in\mathbb R:f_\alpha\in C^1(\mathbb R)\}</span>，其中 <span class="tex-math tex-display">f_\alpha(x)=\begin{cases}x^\alpha\sin\dfrac1x,&amp;x\ne0,\\0,&amp;x=0.\end{cases}</span> 求出集合 <span class="tex-math">A</span>（需说明理由）。</p>
<p><strong>【解答】</strong> 先要求公式对所有负实数 <span class="tex-math">x</span> 取实值。按最简有理数 <span class="tex-math">\alpha=p/q</span> 以实奇次根定义负底数幂的约定，允许的指数集合为 <span class="tex-math">E=\{p/q:\ p\in\mathbb Z,\ q\in\mathbb N,\ q\ \text{奇},\ \gcd(|p|,q)=1\}</span>。所求为 <span class="tex-math">A=E\cap(2,\infty)</span>。</p>
<p>事实上，正半轴的导数为 <span class="tex-math">\alpha x^{\alpha-1}\sin(1/x)-x^{\alpha-2}\cos(1/x)</span>。取 <span class="tex-math">x=1/(2k\pi)</span> 与 <span class="tex-math">1/((2k+1)\pi)</span> 即知 <span class="tex-math">\alpha\le2</span> 时该导数在零点没有有限的极限。若 <span class="tex-math">\alpha\in E,\ \alpha&gt;2</span>，两侧 <span class="tex-math">|f(x)/x|\le|x|^{\alpha-1}\to0</span>，且 <span class="tex-math">|f'(x)|\le|\alpha|\,|x|^{\alpha-1}+|x|^{\alpha-2}\to0</span>，故 <span class="tex-math">f\in C^1(\mathbb R)</span>。若课程仅允许整数指数在负半轴取幂，则同一判据给出 <span class="tex-math">\{3,4,\ldots\}</span>。</p>
</div>

### 七、（10分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">(0,1)</span> 内连续，且存在两两互异的点 <span class="tex-math">x_1,x_2,x_3,x_4\in(0,1)</span>，使得 <span class="tex-math tex-display">\alpha=\frac{f(x_1)-f(x_2)}{x_1-x_2}&lt;\frac{f(x_3)-f(x_4)}{x_3-x_4}=\beta.</span> 证明：对任意 <span class="tex-math">\lambda\in(\alpha,\beta)</span>，存在互异的点 <span class="tex-math">x_5,x_6\in(0,1)</span>，使得 <span class="tex-math">\displaystyle\lambda=\frac{f(x_5)-f(x_6)}{x_5-x_6}</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">D=\{(u,v):0&lt;u&lt;v&lt;1\}</span>，定义 <span class="tex-math">H(u,v)=[f(v)-f(u)]/(v-u)</span>。<span class="tex-math">H</span> 在 <span class="tex-math">D</span> 上连续；<span class="tex-math">D</span> 凸，因而连通，所以 <span class="tex-math">H(D)</span> 是区间。把题给每对点从小到大排列，不改变差商，故 <span class="tex-math">\alpha,\beta\in H(D)</span>。任意 <span class="tex-math">\lambda\in(\alpha,\beta)</span> 也在 <span class="tex-math">H(D)</span> 中，即存在 <span class="tex-math">0&lt;x_5&lt;x_6&lt;1</span> 使所需差商等于 <span class="tex-math">\lambda</span>。</p>
</div>

### 八、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">f\in C^2(\mathbb R)</span> 是凸函数，证明 <span class="tex-math tex-display">f(x)\ge f(x_0)+f'(x_0)(x-x_0),\quad\forall x,x_0\in\mathbb R.</span></p>
<p><strong>【解答】</strong> 任取 <span class="tex-math">x,x_0\in\mathbb R</span>。由教材的凸函数定义，对 <span class="tex-math">0&lt;t&lt;1</span> 有 <span class="tex-math tex-display">f(x_0+t(x-x_0))\le (1-t)f(x_0)+tf(x).</span> 两边减去 <span class="tex-math">f(x_0)</span> 再除以 <span class="tex-math">t&gt;0</span>，得到 <span class="tex-math tex-display">\frac{f(x_0+t(x-x_0))-f(x_0)}{t}\le f(x)-f(x_0).</span> 令 <span class="tex-math">t\to0^+</span>，左侧趋于 <span class="tex-math">f'(x_0)(x-x_0)</span>。于是 <span class="tex-math">f(x)\ge f(x_0)+f'(x_0)(x-x_0)</span>，其中 <span class="tex-math">x=x_0</span> 时等号成立。</p>
</div>

### 九、（10分）

<div class="exam-body" v-pre>
<p>设函数 <span class="tex-math">f(x)</span> 在区间 <span class="tex-math">[0,2]</span> 上有二阶连续导数，<span class="tex-math">f'(0)=1,\ f''(0)\ne0</span>，且 <span class="tex-math">0&lt;f(x)&lt;x,\ \forall x\in(0,2)</span>。 令 <span class="tex-math">x_{n+1}=f(x_n),\ x_1\in(0,2)</span>。求数列 <span class="tex-math">\{nx_n\}_{n=1}^\infty</span> 的极限。</p>
<p><strong>【解答】</strong> 由连续性及 <span class="tex-math">0&lt;f(x)&lt;x</span> 得 <span class="tex-math">f(0)=0</span>。当 <span class="tex-math">x\to0^+</span>， <span class="tex-math tex-display">f(x)=x+\tfrac12f''(0)x^2+o(x^2)=x-cx^2+o(x^2).</span> 若 <span class="tex-math">f''(0)&gt;0</span>，小正数处会有 <span class="tex-math">f(x)&gt;x</span>，矛盾；又 <span class="tex-math">f''(0)\ne0</span>，故 <span class="tex-math">c=-f''(0)/2&gt;0</span>。 由递推式，<span class="tex-math">0&lt;x_{n+1}&lt;x_n&lt;2</span>。设 <span class="tex-math">x_n\to L\in[0,x_1]</span>，连续性给出 <span class="tex-math">L=f(L)</span>。若 <span class="tex-math">L&gt;0</span>，则 <span class="tex-math">L\le x_1&lt;2</span>，与 <span class="tex-math">f(L)&lt;L</span> 矛盾；故 <span class="tex-math">L=0</span>。于是 <span class="tex-math tex-display">\frac1{x_{n+1}}-\frac1{x_n}=\frac{x_n-f(x_n)}{x_nf(x_n)}
=\frac{c+o(1)}{1-cx_n+o(x_n)}\to c.</span> 由 Cesàro 平均， <span class="tex-math tex-display">\frac1{nx_n}=\frac1n\left[\frac1{x_1}+\sum_{k=1}^{n-1}\left(\frac1{x_{k+1}}-\frac1{x_k}\right)\right]\to c.</span> 所以 <span class="tex-math">\boxed{\lim_{n\to\infty}nx_n=-2/f''(0)}</span>。</p>
</div>

### 十、（10分）

<div class="exam-body" v-pre>
<p>设 <span class="tex-math">\alpha&gt;1</span>，函数 <span class="tex-math">f:(0,+\infty)\to(0,+\infty)</span> 可微，求证存在趋于无穷的正数列 <span class="tex-math">\{x_n\}_{n=1}^\infty</span>，使得 <span class="tex-math">f'(x_n)&lt;f(\alpha x_n)</span>。</p>
<p><strong>【解答】</strong> 若满足严格不等式的点集有上界，则存在 <span class="tex-math">X</span> 使对所有 <span class="tex-math">x\ge X</span> 都有 <span class="tex-math">f'(x)\ge f(\alpha x)&gt;0</span>。由中值定理，<span class="tex-math">f</span> 在此半轴上严格递增。取 <span class="tex-math">x\ge X</span> 且 <span class="tex-math">\alpha x\ge x+1</span>，在 <span class="tex-math">[x,x+1]</span> 上用中值定理得 <span class="tex-math">\xi\in(x,x+1)</span>，于是 <span class="tex-math tex-display">f(x+1)-f(x)=f'(\xi)\ge f(\alpha \xi)\ge f(x+1).</span> 这与 <span class="tex-math">f(x)&gt;0</span> 矛盾。所求点集无上界，逐次选取 <span class="tex-math">x_n\ge n</span> 即可。</p>
</div>
