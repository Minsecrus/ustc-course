---
title: "2024 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答"
---

# 2024 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2024-fall-final) / [答案](/math/mathematical-analysis-b3/2024-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（118 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2024-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2024-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>【30 分】填空题与判断题。</p>
<p><strong>【解答】</strong> 每题 5 分。答案依次为：<span class="tex-math">(0,0,0)</span>，<span class="tex-math">-36</span>，错误、正确、错误、错误。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb R^3</span> 到自身的映射将 <span class="tex-math">(x,y,z)</span> 映为 <span class="tex-math">(2x^2-y^2,y^2+z^2,x^2)</span>，则它在 <span class="tex-math">(0,0,0)</span> 处的微分将 <span class="tex-math">(2023,2024,2025)</span> 映成<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">(0,0,0)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">3</span> 阶实对称方阵 <span class="tex-math">\bm A</span> 的特征值为 <span class="tex-math">-1,0,1</span>，且 <span class="tex-math">(1,1,1)\bm A=(-1,-1,-1)</span>。那么函数 <span class="tex-math">x\bm Ax^{\mathrm T}+x_1+x_2+x_3</span> 在约束条件 <span class="tex-math">x_1^2+x_2^2+x_3^2=27</span> 下的最小值为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">-36</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">\mathbb R^2</span> 的子集 <span class="tex-math">\{(x,y)\mid 0\le x,y\le1,\ x\in\mathbb Q,\ y\notin\mathbb Q\}</span> 有面积。<br />
判断正误：<span class="blank"></span></p>
<p><strong>【解答】</strong> 错误。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\mathbb R^n</span> 中的凸集一定连通。<br />
判断正误：<span class="blank"></span></p>
<p><strong>【解答】</strong> 正确。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>对实向量空间 <span class="tex-math">\mathbb R^n</span> 赋予 <span class="tex-math">\|\cdot\|_p</span> 范数得到的度量空间不完备。<br />
判断正误：<span class="blank"></span></p>
<p><strong>【解答】</strong> 错误。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p><span class="tex-math">\mathbb R^2</span> 的有界连通开集的面积有限。<br />
判断正误：<span class="blank"></span></p>
<p><strong>【解答】</strong> 错误。下面我们构造一个没有面积的平面有界区域。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>先构造一个 <span class="tex-math">(0,1)</span> 的开子集 <span class="tex-math">A</span>，想法来自于 Cantor 集的构造：取 <span class="tex-math">\{t_i=8^{-i}\}_{i=1}^{\infty}</span>，那么 <span class="tex-math">\sum_{i=1}^{\infty}2^it_i=\frac13&lt;\frac12</span>。易见如下可数个 <span class="tex-math">(0,1)</span> 中的开区间 <span class="tex-math tex-display">\left(\frac{2j+1}{2^i}-t_i,\ \frac{2j+1}{2^i}+t_i\right),\quad j=0,1,2,\ldots,2^i-1,\quad i=1,2,\ldots\tag{1}</span> 两两不交，且它们的长度之和小于 <span class="tex-math">\frac12</span>，记上述开区间的并集为 <span class="tex-math">A</span>。（原文如此：<span class="tex-math">j</span> 的范围应为 <span class="tex-math">0\le j\le 2^{i-1}-1</span>，区间才都落在 <span class="tex-math">(0,1)</span> 中且长度之和为 <span class="tex-math">\sum_i 2^it_i=\frac13</span>；又如 <span class="tex-math">i=1</span> 与 <span class="tex-math">i=3</span>、<span class="tex-math">j=1</span> 的两个区间都含 <span class="tex-math">\frac38</span> 附近的点，故这些区间并非两两不交，但下面的论证只用到长度之和小于 <span class="tex-math">\frac12</span>。）</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\partial A</span> 不是 Jordan 零测集。若不然，则存在有限个开区间 <span class="tex-math">J_1,\ldots,J_m</span>，它们覆盖 <span class="tex-math">\partial A=[0,1]\setminus A</span>，且它们的长度和小于 <span class="tex-math">\frac12</span>。于是 <span class="tex-math">J_1,\ldots,J_m</span> 与 (1) 中的可数个开区间 <span class="tex-math">\{I_k\}</span> 构成 <span class="tex-math">[0,1]</span> 的开覆盖，存在有限子覆盖 <span class="tex-math">J_1,\ldots,J_m,I_1,\ldots,I_N</span>，但是这有限个开区间的长度之和小于 <span class="tex-math">\frac12+\frac12=1</span>。矛盾！</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>令 <span class="tex-math">\Omega=A\times(0,1)\cup(0,1)\times A</span>，那么 <span class="tex-math">\Omega</span> 是 <span class="tex-math">\mathbb R^2</span> 的连通开集。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>由于 <span class="tex-math">\partial\Omega=\bigl([0,1]\times[0,1]\bigr)\setminus\Omega</span>，注意到 (1) 中的开区间们的长度之和小于 <span class="tex-math">\frac12</span>，利用类似于 (b) 里的反证法，可得 <span class="tex-math">\partial\Omega</span> 不是零面积集合。从而 <span class="tex-math">\Omega</span> 没有面积。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>【16 分】设 <span class="tex-math">M</span> 是 <span class="tex-math">n</span> 维欧氏空间 <span class="tex-math">\bigl(\mathbb R^n,\langle\cdot,\cdot\rangle\bigr)</span> 中的闭子集，且是 <span class="tex-math">m</span> 维 <span class="tex-math">C^1</span> 曲面。取定 <span class="tex-math">x\in\mathbb R^n</span>，定义它到 <span class="tex-math">M</span> 的距离为 <span class="tex-math tex-display">d(x,M):=\inf_{y\in M}\sqrt{\langle x-y,x-y\rangle}=\inf_{y\in M}|x-y|.</span> 证明如下两个结论：</p>
<p><strong>【解答】</strong> 每小问 8 分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>存在 <span class="tex-math">x_0\in M</span>，使得 <span class="tex-math">d(x,M)=|x-x_0|</span>；</p>
<p><strong>【解答】</strong> 证明只用到 <span class="tex-math">M</span> 是非空闭子集。事实上，取 <span class="tex-math">z\in M</span>，那么 <span class="tex-math tex-display">B=M\cap\{y\in\mathbb R^n:|y|\le|x|+|x-z|\}</span> 包含 <span class="tex-math">z</span>，并且它紧致（3 分）。由于 <span class="tex-math">|x-\cdot|:B\to\mathbb R</span> 为紧致集上的连续函数，可取到最小值（2 分）。于是，存在 <span class="tex-math">x_0\in B\subset M</span>，满足 <span class="tex-math tex-display">|x-x_0|=\inf_{y\in B}|x-y|=\inf_{y\in M}|x-y|\quad\text{（3 分）}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>任取 <span class="tex-math">v\in T_{x_0}M</span>，成立 <span class="tex-math">\langle x-x_0,v\rangle=0</span>。</p>
<p><strong>【解答】</strong> 原评分：这是一道作业题（习题 17.5:11），按照步骤给分。</p>
<p><strong>补充解答。</strong>取 <span class="tex-math">v\in T_{x_0}M</span>。若 <span class="tex-math">\psi:\Omega\subset\mathbb R^m\to M</span> 为 <span class="tex-math">x_0=\psi(u_0)</span> 附近的局部参数，则存在 <span class="tex-math">h</span> 使 <span class="tex-math">v=D\psi(u_0)h</span>。由于 <span class="tex-math">\Omega</span> 开，充分小的 <span class="tex-math">|t|</span> 下 <span class="tex-math">\gamma(t)=\psi(u_0+th)</span> 有定义，且 <span class="tex-math">\gamma(0)=x_0</span>、<span class="tex-math">\gamma'(0)=v</span>、<span class="tex-math">\gamma(t)\in M</span>。 由第 (1) 问的最近点性质， <span class="tex-math tex-display">F(t):=|x-\gamma(t)|^2\ge |x-x_0|^2=F(0).</span> 可微函数 <span class="tex-math">F</span> 在内点 <span class="tex-math">0</span> 取极小值，所以 <span class="tex-math tex-display">0=F'(0)=-2\langle x-x_0,\gamma'(0)\rangle
=-2\langle x-x_0,v\rangle.</span> 故 <span class="tex-math">\langle x-x_0,v\rangle=0</span> 对每个切向量 <span class="tex-math">v</span> 成立。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>【12 分】设 <span class="tex-math">n</span> 为正整数、<span class="tex-math">p</span> 为实数，计算如下 <span class="tex-math">n</span> 重积分 <span class="tex-math tex-display">\int_{1\le x_1^2+\cdots+x_n^2\le R^2}\frac{\mathrm dx_1\cdots\mathrm dx_n}{(x_1^2+\cdots+x_n^2)^{\frac p2}}
=\int_{\substack{(x_1,\ldots,x_n)\in\mathbb R^n\\1\le x_1^2+\cdots+x_n^2\le R^2}}\frac{\mathrm dx_1\cdots\mathrm dx_n}{(x_1^2+\cdots+x_n^2)^{\frac p2}},</span> 当 <span class="tex-math">R\to+\infty</span> 的极限，要有详细过程。</p>
<p><strong>【解答】</strong> 利用 <span class="tex-math">n</span> 维极坐标换元公式，将原积分化为如下单变量定积分 <span class="tex-math tex-display">c_n\int_1^Rr^{n-1-p}\,\mathrm{d}r,</span> 其中常数 <span class="tex-math">c_n=\dfrac{2\pi^{\frac n2}}{\Gamma\bigl(\frac n2\bigr)}</span> 为 <span class="tex-math">\mathbb R^n</span> 中单位球面的面积（6 分）。当 <span class="tex-math">R\to+\infty</span> 时，可分如下两种情况讨论极限问题：</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>当 <span class="tex-math">p\le n</span> 时，极限为 <span class="tex-math">+\infty</span>（3 分）；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>当 <span class="tex-math">p&gt;n</span> 时，极限为 <span class="tex-math">\dfrac{c_n}{p-n}</span>（3 分）。</p>
</dd>
</dl>
<p>备注：如果没有写出 <span class="tex-math">c_n</span> 具体值，只扣 1 分。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>【12 分】设 <span class="tex-math">\mathbb M_n</span> 为 <span class="tex-math">n</span> 阶实方阵的全体，将它等同于 <span class="tex-math">\mathbb R^{n^2}</span>。设 <span class="tex-math">\mathbb S_n</span> 为 <span class="tex-math">n</span> 阶实对称方阵的全体，将它等同于 <span class="tex-math">\mathbb R^{\frac{n(n+1)}2}</span>。定义映射 <span class="tex-math">F:\mathbb M_n\to\mathbb S_n</span> 为 <span class="tex-math">F(X)=XX^{\mathrm T}</span>。</p>
<p><strong>【解答】</strong> 本题是作业题（习题 17.5:10）改编而来，每问 6 分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>任给 <span class="tex-math">X,H\in\mathbb M_n</span>，求 <span class="tex-math">F</span> 在 <span class="tex-math">X</span> 处的微分下 <span class="tex-math">H</span> 的像 <span class="tex-math">\mathrm dF_X(H)</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\mathrm dF_X(H)=HX^T+XH^T</span>。按步骤给分。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>任给 <span class="tex-math">n</span> 阶正交阵 <span class="tex-math">A</span>，证明 <span class="tex-math">F</span> 在其处的微分 <span class="tex-math">\mathrm dF_A:\mathbb R^{n^2}\to\mathbb R^{\frac{n(n+1)}2}</span> 为满射。</p>
<p><strong>【解答】</strong> 任取 <span class="tex-math">2S\in\mathbb S_n</span>，令 <span class="tex-math">H=SA</span>（3 分），那么由第一问得 <span class="tex-math tex-display">\mathrm dF_A(SA)=SAA^T+A(SA)^T=S+S^T=2S\quad\text{（3 分）}.</span></p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>【18 分】将 <span class="tex-math">2</span> 阶实方阵的全体 <span class="tex-math">\mathbb M_2</span> 等同于四维欧氏空间 <span class="tex-math">\mathbb R^4</span>，设 <span class="tex-math">S=\{X\in\mathbb M_2:|\det X|=1\}</span>。</p>
<p><strong>【解答】</strong> 第一问 6 分，第二问 12 分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明 <span class="tex-math">S</span> 不连通。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">S_{\pm}=\{X\in S:\det X=\pm1\}</span>，那么 <span class="tex-math">S_{\pm}</span> 都非空（2 分）。由于行列式函数 <span class="tex-math">\det:S\to\mathbb R</span> 连续， <span class="tex-math tex-display">S_-=(\det)^{-1}(-1.5,\,-0.5),\qquad S_+=(\det)^{-1}(0,5,\,1.5)</span> （原文如此，应为 <span class="tex-math">(0.5,\,1.5)</span>）都是 <span class="tex-math">S</span> 的非空不交开子集（2 分）。因此 <span class="tex-math">S</span> 不连通（2 分）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>讨论 <span class="tex-math">\mathbb M_2</span> 上的函数 <span class="tex-math">f(A)=\operatorname{trace}\bigl(AA^T\bigr)</span> 在约束 <span class="tex-math">\det A=1</span> 下的极值问题。</p>
<p><strong>【解答】</strong> 首先陈述结论：行列式 <span class="tex-math">1</span> 的 <span class="tex-math">X\in\mathbb M_2</span> 是 <span class="tex-math">f</span> 的条件极值点当且仅当 <span class="tex-math">XX^T=I_2</span>；此时，<span class="tex-math">X</span> 是 <span class="tex-math">f</span> 的最小值点。答案写对就给 4 分。问题的讨论分如下四个部分，分值分别为 <span class="tex-math">4,4,2,2</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">f(A)=\operatorname{tr}AA^T</span>，<span class="tex-math">\Phi(A)=\det A-1</span>。记 <span class="tex-math">A=(a_{ij})</span>，记 <span class="tex-math">A_{ij}</span> 为 <span class="tex-math">a_{ij}</span> 的代数余子式。对于任意 <span class="tex-math">A\in\{\Phi=0\}</span>， <span class="tex-math tex-display">\frac{\partial\Phi}{\partial a_{ij}}=A_{ij},</span> 可以将 <span class="tex-math">\nabla\Phi(A)</span> 等同于 <span class="tex-math">A</span> 的伴随 <span class="tex-math">A^*</span>。由于 <span class="tex-math">\det A=1</span>，<span class="tex-math">A^*=A^{-1}</span> 不是零矩阵。由隐函数定义，<span class="tex-math">\{\Phi=0\}</span> 是 <span class="tex-math">\mathbb M_2=\mathbb R^4</span> 中的 <span class="tex-math">3</span> 维 <span class="tex-math">C^1</span> 曲面。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">A</span> 为 <span class="tex-math">f|_{\{\Phi=0\}}</span> 的极值点。那么由 Lagrange 乘数法的几何意义，存在 <span class="tex-math">\lambda\in\mathbb R</span>，使得对于任意 <span class="tex-math">1\le i,j\le2</span>，<span class="tex-math">a_{ij}=\lambda A_{ij}</span>，i.e. <span class="tex-math">A=\lambda(A^*)^T</span>。由于 <span class="tex-math">\det A=1</span>，我们有 <span class="tex-math">A^*=A^{-1}</span> 以及 <span class="tex-math tex-display">AA^T=\lambda AA^*=\lambda AA^{-1}=\lambda I_2.</span> 对上式两边取 trace 得，<span class="tex-math">0&lt;\operatorname{tr}AA^T=2\lambda</span>，从而 <span class="tex-math">\lambda&gt;0</span>。对上式两边取行列式得 <span class="tex-math">\lambda^2=1</span>，所以 <span class="tex-math">\lambda=1</span>，从而 <span class="tex-math">AA^T=I_2</span>，此时 <span class="tex-math">f(A)=2</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p><span class="tex-math">f(A)</span> 的几何意义是零矩阵 <span class="tex-math">\mathbf 0</span>（原点）到 <span class="tex-math">A</span> 的距离的平方。由于 <span class="tex-math">\{\Phi=0\}\subset\mathbb M_n</span> 为闭子集，<span class="tex-math">f</span> 在 <span class="tex-math">\{\Phi=0\}</span> 上一定取到最小值，也是极小值。由第 2 步知道 <span class="tex-math">f|_{\{\Phi=0\}}</span> 的所有极小值点构成集合 <span class="tex-math">\mathrm{SO}(2):=\{A\in\mathbb M_2:\det A=1,\ AA^T=I_2\}</span>，且极小值为 <span class="tex-math">2</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>若能证明 <span class="tex-math">\mathrm{SO}(2)</span> 是 <span class="tex-math">\mathbb M_2</span> 的 <span class="tex-math">1</span> 维 <span class="tex-math">C^1</span> 曲面，那么 <span class="tex-math">f|_{\mathrm{SO}(2)}</span> 为常值 <span class="tex-math">2</span>，从而第 3 步中的极小值点都不是严格的。由于 <span class="tex-math">\mathrm O(2)=\{A\in\mathbb M_2:AA^T=I_2\}</span> 是 <span class="tex-math">\mathbb M_2</span> 的 <span class="tex-math">1</span> 维曲面。任取 <span class="tex-math">A\in\mathrm{SO}(2)\subset\mathrm O(2)</span>，存在 <span class="tex-math">4</span> 维开球 <span class="tex-math">B_\delta(A)</span> 使得 <span class="tex-math">B_\delta(A)\cap\mathrm O(2)</span> 可以表达成 <span class="tex-math">1</span> 维开集上的 <span class="tex-math">C^1</span> 映射的图像。当 <span class="tex-math">0&lt;\delta\ll1</span> 时，由 <span class="tex-math">\det</span> 的连续性，<span class="tex-math">B_\delta(A)\cap\mathrm O(2)</span> 中的矩阵的行列式等于 <span class="tex-math">1</span>，从而 <span class="tex-math">B_\delta(A)\cap\mathrm O(2)\subset\mathrm{SO}(\mathrm n)</span>（原文如此，应为 <span class="tex-math">\mathrm{SO}(2)</span>）。即证 <span class="tex-math">\mathrm{SO}(2)</span> 是 <span class="tex-math">\mathbb M_2</span> 的 <span class="tex-math">1</span> 维子流形。事实上，<span class="tex-math">\mathrm O(2)</span> 恰好有两个相同维数的连通分支：<span class="tex-math">\mathrm{SO}(2)</span> 和 <span class="tex-math">\mathrm{NO}(2)=\{A\in\mathrm O(2):\det A=-1\}</span>。</p>
</dd>
</dl>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>【12 分】设 <span class="tex-math">U\subset\mathbb R^n</span> 是开集，设 <span class="tex-math">\varphi:U\to\mathbb R^m</span> 是 <span class="tex-math">C^1</span> 映射。设 <span class="tex-math">\mathbb R^m</span> 上的连续实值函数 <span class="tex-math">f</span> 满足：<span class="tex-math">f\circ\varphi\equiv0</span>，且 <span class="tex-math">f^{-1}(0)\subset\mathbb R^m</span> 无内点。</p>
<p><strong>【解答】</strong> 每问 6 分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明：<span class="tex-math">\varphi</span> 在任意 <span class="tex-math">x\in U</span> 处的微分的秩都小于 <span class="tex-math">m</span>。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">\varphi(U)\subset f^{-1}(0)</span> 以及后者没有内点，那么 <span class="tex-math">\varphi(U)\subset\mathbb R^m</span> 也没有内点（1 分）。 （反证法）假设存在 <span class="tex-math">x^0\in U</span>，<span class="tex-math">\varphi</span> 在 <span class="tex-math">x^0</span> 处的微分的秩序等于 <span class="tex-math">m</span>，不妨设 <span class="tex-math">n\ge m</span>（1 分）。由于 <span class="tex-math">\varphi</span> 的微分的秩取得最大值 <span class="tex-math">m</span> 是一个开性质，存在 <span class="tex-math">x^0</span> 的邻域 <span class="tex-math">V\subset U</span>，使得 <span class="tex-math">\mathrm d\varphi</span> 在 <span class="tex-math">V</span> 上的秩恒为 <span class="tex-math">m</span>（2 分）。利用秩定理，略去参数变换，在 <span class="tex-math">x^0=(0,\ldots,0)\in\mathbb R^n</span> 的附近我们可把 <span class="tex-math">\varphi</span> 看成 <span class="tex-math">(x_1,\ldots,x_n)\mapsto(x_1,\ldots,x_m)</span>。于是 <span class="tex-math">(0,\ldots,0)\in\mathbb R^m</span> 是 <span class="tex-math">\varphi(V)\subset\varphi(U)</span> 的内点，矛盾（2 分）。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>证明：<span class="tex-math">\varphi(U)\subset\mathbb R^m</span> 是 Lebesgue 零测集。</p>
<p><strong>【解答】</strong> 证明分如下三步，分值均为 2 分。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>任取 <span class="tex-math">U</span> 的紧致子集 <span class="tex-math">K</span>，利用 <span class="tex-math">\operatorname{rk}\mathrm d\varphi</span> 恒小于 <span class="tex-math">m</span>，模仿例 18.1.2 的证明，可以证得 <span class="tex-math">\varphi(K)\subset\mathbb R^m</span> 是 Jordan 零测集，从而也是 Lebesgue 零测集。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>断言：存在一列紧致集合 <span class="tex-math">\{K_n\}</span>，使得 <span class="tex-math">U=\bigcup_{n=1}^{\infty}K_n</span>。事实上，先不妨设 <span class="tex-math">U\ne\mathbb R^n</span>，那么可以如下构造 <span class="tex-math">K_n</span>： <span class="tex-math tex-display">K_n=\left\{x\in U:|x|\le n,\ |x-y|\ge\frac1n\text{ as }y\notin U\right\}.</span></p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>注意到可数个 Lebesgue 零测集之并也是 Lebesgue 零测集，以及 <span class="tex-math">\varphi(U)=\bigcup_{n=1}^{\infty}\varphi(K_n)</span>，得证。</p>
</dd>
</dl>
<p><strong>整理者注。</strong>步骤 (a) 的论证在 <span class="tex-math">n\le m</span> 时成立（<span class="tex-math">n&lt;m</span> 时 <span class="tex-math">C^1</span> 像本身零测；<span class="tex-math">n=m</span> 时即 <span class="tex-math">C^1</span> 情形的 Sard 定理）。当 <span class="tex-math">n&gt;m</span> 时，<span class="tex-math">C^1</span> 映射即使处处降秩，其像也可能有正测度（<span class="tex-math">C^1</span> 光滑性下 Sard 定理一般不成立），故此步需要更多条件。旧整理稿据此认为本问在所给条件下一般不成立，并称可用嵌套 Cantor 构造给出 <span class="tex-math">n=4</span>、<span class="tex-math">m=2</span> 的反例；此说法本稿未予核实，仅供参考。</p>
</dd>
</dl>
</dd>
</dl>
</div>
