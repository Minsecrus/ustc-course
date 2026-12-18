---
title: "2018 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答"
---

# 2018 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2018-fall-final-a) / [答案](/math/mathematical-analysis-b3/2018-fall-final-a-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-a-with-answers.pdf) · [⬇️ 下载 PDF（108 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-a-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2018-fall-final-a/2018-fall-final-a.tex) · [🗂️ 原合集（第 1-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2018-fall-final-ab.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>除第一题之外，所有题目的解答要求具备详细的论理过程。</strong></p>
<dl class="exam-list">
<dt><span>问题一</span></dt>
<dd>
<p>（12分）用<span class="tex-math">\epsilon-N</span>或者<span class="tex-math">\epsilon-\delta</span>语言重新叙述如下命题。</p>
<p><strong>1a.</strong> 实数列<span class="tex-math">\{x_n\}</span>是Cauchy列。</p>
<p><strong>1b.</strong> 定义在<span class="tex-math">[0,1]</span>上的实值函数<span class="tex-math">f</span>一致连续。</p>
<p><strong>【解答】</strong> 每问依照0，3，6分三档给分。</p>
<p>（以下两问的叙述为补充解答，原参考解答未给出。）</p>
<p><strong>1a.</strong><span class="tex-math">\forall\varepsilon&gt;0,\ \exists N\in\mathbb N,\ \forall m,n\ge N:\quad|x_m-x_n|&lt;\varepsilon.</span></p>
<p><strong>1b.</strong><span class="tex-math">\forall\varepsilon&gt;0,\ \exists\delta&gt;0,\ \forall x,y\in[0,1]:\quad|x-y|&lt;\delta\ \Longrightarrow\ |f(x)-f(y)|&lt;\varepsilon.</span> 这里<span class="tex-math">\delta</span>不依赖于<span class="tex-math">x,y</span>。</p>
</dd>
<dt><span>问题二</span></dt>
<dd>
<p>（12分）设<span class="tex-math">U</span>是<span class="tex-math">n</span>维欧氏空间<span class="tex-math">\mathbb R^n</span>中的有界开子集，<span class="tex-math">\partial U</span>是<span class="tex-math">U</span>的边界集合，并且<span class="tex-math">K\subset U</span>是<span class="tex-math">\mathbb R^n</span>的紧致子集。证明：<span class="tex-math">\partial U</span>不是空集，并且<span class="tex-math">d(K,\partial U):=\inf\{|x-y|:x\in K,\ y\in\partial U\}&gt;0</span>。</p>
<p><strong>【解答】</strong> 假设<span class="tex-math">\partial U</span>为空集。由于<span class="tex-math">U</span>为有界集合，那么<span class="tex-math">\operatorname{Int}(U^c)</span>必定不是空集。由于<span class="tex-math">U</span>为开集并且<span class="tex-math">\partial U</span>空，那么<span class="tex-math">\mathbb R^n</span>可以写成两个非空不交开集之并：<span class="tex-math">\mathbb R^n=U\sqcup\operatorname{Int}(U^c)</span>。这与<span class="tex-math">\mathbb R^n</span>道路连通从而连通相矛盾。（6分）</p>
<p>由于<span class="tex-math">U</span>有界，<span class="tex-math">\partial U</span>为有界闭子集，从而紧致。分别取<span class="tex-math">K</span>与<span class="tex-math">\partial U</span>上的点列<span class="tex-math">x_n</span>与<span class="tex-math">y_n</span>使得<span class="tex-math">|x_n-y_n|\to d(K,\partial U)</span>。由于<span class="tex-math">K</span>与<span class="tex-math">\partial U</span>都紧致，通过取两次子列的操作，不妨设<span class="tex-math">x_n\to x_0\in K</span>，<span class="tex-math">y_n\to y_0\in\partial U</span>。由于<span class="tex-math">x_0\in K\subset U</span>，从而<span class="tex-math">x_0\notin\partial U</span>，<span class="tex-math">x_0\ne y_0</span>。由三角不等式知<span class="tex-math">|x-y|</span>在<span class="tex-math">\mathbb R^n\times\mathbb R^n</span>上连续，从而<span class="tex-math">d(K,\partial U)=|x_0-y_0|&gt;0</span>。（6分）</p>
</dd>
<dt><span>问题三</span></dt>
<dd>
<p>（10分）设<span class="tex-math">f</span>是实直线<span class="tex-math">\mathbb R</span>上的<span class="tex-math">2\pi</span>周期函数，<span class="tex-math">f</span>在<span class="tex-math">[-\pi,\pi]</span>上黎曼可积，且<span class="tex-math">x_0\in[-\pi,\pi]</span>。证明：如果<span class="tex-math">f</span>在<span class="tex-math">x_0</span>处连续，那么<span class="tex-math">\lim_{N\to\infty}\sigma_Nf(x_0)=f(x_0)</span>，其中<span class="tex-math">\sigma_Nf(x)</span>是<span class="tex-math">f(x)</span>与Fejér核 <span class="tex-math tex-display">K_N(x)=\frac{1}{2(N+1)}\left(\frac{\sin\frac{N+1}{2}x}{\sin\frac x2}\right)^2</span> 的周期卷积。</p>
<p><strong>【解答】</strong> 这是一道作业题。</p>
<p>（补充证明）与这一Fejér核的归一化一致，周期卷积写成 <span class="tex-math tex-display">\sigma_Nf(x)=\frac1\pi\int_{-\pi}^{\pi}f(x-t)K_N(t)\,\mathrm{d}t.</span> 事实上，取<span class="tex-math">m=N+1</span>，则<span class="tex-math">2mK_N(t)=\bigl|\sum_{k=0}^{m-1}e^{ikt}\bigr|^2</span>（在可去点处按连续值理解）。对这个有限和利用三角函数的正交性，可得<span class="tex-math">\int_{-\pi}^{\pi}K_N(t)\,\mathrm{d}t=\pi</span>。此外<span class="tex-math">K_N\ge0</span>，且对每个固定的<span class="tex-math">\delta\in(0,\pi)</span>， <span class="tex-math tex-display">\sup_{\delta\le|t|\le\pi}K_N(t)\le\frac{1}{2(N+1)\sin^2(\delta/2)}\longrightarrow0.</span> 由单位质量， <span class="tex-math tex-display">\sigma_Nf(x_0)-f(x_0)=\frac1\pi\int_{-\pi}^{\pi}[f(x_0-t)-f(x_0)]K_N(t)\,\mathrm{d}t.</span> 任给<span class="tex-math">\varepsilon&gt;0</span>，由<span class="tex-math">f</span>在<span class="tex-math">x_0</span>连续，取<span class="tex-math">\delta&gt;0</span>使得<span class="tex-math">|t|&lt;\delta</span>时差的绝对值小于<span class="tex-math">\varepsilon/2</span>，这部分的积分绝对值不超过<span class="tex-math">\varepsilon/2</span>。黎曼可积性与周期性保证<span class="tex-math">f</span>有界，令<span class="tex-math">M=\sup_{\mathbb R}|f|</span>，则余下部分的积分绝对值不超过<span class="tex-math">4M\sup_{\delta\le|t|\le\pi}K_N(t)\to0</span>。因此<span class="tex-math">\sigma_Nf(x_0)\to f(x_0)</span>。</p>
</dd>
<dt><span>问题四</span></dt>
<dd>
<p>（14分）设<span class="tex-math">\langle\cdot,\cdot\rangle</span>为<span class="tex-math">n</span>维欧氏空间<span class="tex-math">\mathbb R^n</span>上的欧氏内积，给定<span class="tex-math">x',y'\in\mathbb R^n</span>，<span class="tex-math">t'\in\mathbb R</span>。</p>
<p><strong>4A</strong> 设<span class="tex-math">\phi(x,y,t)=\bigl(x+x',y+y',t+t'+\langle x,y'\rangle-\langle x',y\rangle\bigr)</span>，其中<span class="tex-math">x,y\in\mathbb R^n</span>，<span class="tex-math">t\in\mathbb R</span>。证明<span class="tex-math">\phi</span>为<span class="tex-math">(2n+1)</span>维欧氏空间<span class="tex-math">\mathbb R^{2n+1}</span>到自身的<span class="tex-math">C^1</span>参数变换。</p>
<p><strong>4B</strong> 设<span class="tex-math">f</span>是<span class="tex-math">\mathbb R^{2n+1}</span>上具有紧致支集的连续函数。证明 <span class="tex-math tex-display">\int_{\mathbb R^{2n+1}}f\bigl(\phi(x,y,t)\bigr)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}t=\int_{\mathbb R^{2n+1}}f(x,y,t)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}t.</span></p>
<p><strong>【解答】</strong> <strong>4A.</strong> 不难看出 <span class="tex-math tex-display">\phi^{-1}(x,y,t)=\bigl(x-x',y-y',t-t'+\langle x',y\rangle-\langle x,y'\rangle\bigr),</span> 并且通过具体计算<span class="tex-math">\phi</span>与<span class="tex-math">\phi^{-1}</span>的Jacobian矩阵知它们都属于<span class="tex-math">C^1</span>。（6分）</p>
<p><strong>4B.</strong> 由于<span class="tex-math">\phi</span>的Jacobian因子恒等于一再利用积分换元公式便得证。（8分）</p>
</dd>
<dt><span>问题五</span></dt>
<dd>
<p>（10分）设<span class="tex-math">f</span>与<span class="tex-math">g</span>为实直线<span class="tex-math">\mathbb R</span>上的<span class="tex-math">C^1</span>实值函数，<span class="tex-math">f(1)=g(1)=0</span>，并且<span class="tex-math">\bigl(f'(1)\bigr)^2\ne\bigl(g'(1)\bigr)^2</span>。定义映射 <span class="tex-math tex-display">F:\mathbb R^3\to\mathbb R^2,\quad(x,y,z)\mapsto\bigl(f(xy)+g(yz),f(yz)+g(xy)\bigr).</span> 证明：<span class="tex-math">F(x,y,z)=0</span>在点<span class="tex-math">(1,1,1)</span>附近有解<span class="tex-math">(y,z)=\bigl(y(x),z(x)\bigr)</span>。</p>
<p><strong>【解答】</strong> 由条件知<span class="tex-math">F=(F_1,F_2)\in C^1</span>，<span class="tex-math">F(1,1,1)=0</span>，并且在点<span class="tex-math">(1,1,1)</span>处 <span class="tex-math tex-display">\det\begin{pmatrix}\partial F_1/\partial y&amp;\partial F_1/\partial z\\ \partial F_2/\partial y&amp;\partial F_2/\partial z\end{pmatrix}=\bigl(f'(1)\bigr)^2-\bigl(g'(1)\bigr)^2\ne0,</span> 由隐映射定理得证。</p>
</dd>
<dt><span>问题六</span></dt>
<dd>
<p>（14分）设<span class="tex-math">D=(0,1)\times(0,1)</span>，称<span class="tex-math">P=(x,y)\in D</span>为有理点，如果它的两个坐标<span class="tex-math">x,y</span>都是有理数。此时我们用既约分数表示有理点<span class="tex-math">P\in D</span>的坐标<span class="tex-math">P=\left(\frac pq,\frac{p'}{q'}\right)</span>，其中<span class="tex-math">(p,q)=(p',q')=1</span>。如下定义黎曼函数<span class="tex-math">f</span>：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>当<span class="tex-math">P=\left(\frac pq,\frac{p'}{q'}\right)</span>为既约分数表示的有理点的时候，定义<span class="tex-math">f(P)=\frac1{qq'}</span>；</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>当<span class="tex-math">P</span>不是有理点时，定义<span class="tex-math">f(P)=0</span>。</p>
</dd>
</dl>
<p>证明：<span class="tex-math">f</span>在非有理点处连续，并且<span class="tex-math">\iint_Df(x,y)\,\mathrm{d}x\,\mathrm{d}y=0</span>。</p>
<p><strong>【解答】</strong> 第一问是一道作业题的变形（6分），第二问是一个例题（8分）。</p>
<p>（补充证明）给定<span class="tex-math">\varepsilon&gt;0</span>，满足<span class="tex-math">f(P)\ge\varepsilon</span>的点只有有限个：两坐标既约分母的乘积至多为<span class="tex-math">1/\varepsilon</span>，每组有界分母在<span class="tex-math">(0,1)^2</span>中仅对应有限组分子。任何非有理点<span class="tex-math">P_0</span>可取一个避开这些点的邻域，其上<span class="tex-math">0\le f&lt;\varepsilon</span>，故<span class="tex-math">f</span>在<span class="tex-math">P_0</span>连续。将<span class="tex-math">f</span>在正方形边界赋零。每个小矩形内都有非有理点，故任一矩形分割的下和为零。使用边长<span class="tex-math">1/m</span>的正方网格，若有<span class="tex-math">N</span>个上述例外点，最多<span class="tex-math">4N</span>个小格碰到例外点，所以上和至多为<span class="tex-math">\varepsilon+4N/m^2</span>。令<span class="tex-math">m\to\infty</span>，再令<span class="tex-math">\varepsilon\downarrow0</span>，即得<span class="tex-math">f</span>可积且积分为零。</p>
</dd>
<dt><span>问题七</span></dt>
<dd>
<p>（14分）设<span class="tex-math">T=\left\{(x,y,z)\in\mathbb R^3\,\middle|\,\varphi(x,y,z):=(x^2+y^2+z^2+R^2-r^2)^2-4R^2(x^2+y^2)=0\right\}</span>，其中<span class="tex-math">R&gt;r&gt;0</span>为常数。</p>
<p><strong>7A</strong> 证明<span class="tex-math">T</span>为<span class="tex-math">\mathbb R^3</span>中的<span class="tex-math">C^1</span>曲面。</p>
<p><strong>7B</strong> 证明定义在<span class="tex-math">T</span>上的函数<span class="tex-math">f(x,y,z)=x^2+y^2+z^2</span>能取到最大值，并求出该值。</p>
<p><strong>【解答】</strong> <strong>7A.</strong> 首先容易求出<span class="tex-math">\varphi</span>关于<span class="tex-math">x,y,z</span>的一阶偏导数分别为 <span class="tex-math tex-display">\varphi_x=4x(x^2+y^2+z^2-R^2-r^2),\quad\varphi_y=4y(x^2+y^2+z^2-R^2-r^2),\quad\varphi_z=4z(x^2+y^2+z^2+R^2-r^2),</span> 从而<span class="tex-math">\varphi\in C^1</span>。结合方程<span class="tex-math">\varphi(x,y,z)=0</span>进行分情况讨论，不难得到梯度向量<span class="tex-math">\nabla\varphi</span>在<span class="tex-math">T</span>上每点都恒不为零，从而<span class="tex-math">T</span>为<span class="tex-math">\mathbb R^3</span>中的二维<span class="tex-math">C^1</span>曲面。（6分）</p>
<p><strong>7B.</strong> 首先由于<span class="tex-math">T</span>是<span class="tex-math">C^1</span>函数<span class="tex-math">\varphi</span>的零点集合，从而为闭集。另一方面，不难看出<span class="tex-math">T</span>上每点到原点的距离都不超过<span class="tex-math">2R</span>，从而<span class="tex-math">T</span>为紧致集合。所以类似于第二题的证明，必定存在点<span class="tex-math">P=(x,y,z)\in T</span>使得 <span class="tex-math tex-display">f(P)=\text{the square of the distance between }P\text{ and }O=(0,0,0)</span> 达到最大值。（4分）利用讲义中的一道习题知向量<span class="tex-math">(x,y,z)</span>一定与<span class="tex-math">\nabla\varphi(x,y,z)</span>成比例，从而得到<span class="tex-math">z=0</span>且<span class="tex-math">(x^2+y^2+R^2-r^2)^2=4R^2(x^2+y^2)</span>。所以<span class="tex-math">f</span>在<span class="tex-math">T</span>上的最大值等于<span class="tex-math">x^2+y^2=(R+r)^2</span>。（4分）</p>
<p>注意：<span class="tex-math">T</span>是环面。</p>
</dd>
<dt><span>问题八</span></dt>
<dd>
<p>（14分）设<span class="tex-math">\{f_n\}</span>是有限闭区间<span class="tex-math">[a,b]</span>上的黎曼可积函数列，且<span class="tex-math">\{f_n\}</span>一致收敛于<span class="tex-math">f</span>。</p>
<p><strong>8A</strong> 证明数列<span class="tex-math">a_n=\int_a^bf_n(x)\,\mathrm{d}x</span>收敛，设其极限为<span class="tex-math">a</span>。</p>
<p><strong>8B</strong> 证明<span class="tex-math">f</span>在<span class="tex-math">[a,b]</span>上黎曼可积并且<span class="tex-math">\int_a^bf(x)\,\mathrm{d}x=a</span>。</p>
<p><strong>【解答】</strong> <strong>8A.</strong> 利用<span class="tex-math">f_n</span>的黎曼和以及<span class="tex-math">f_n</span>一致收敛的Cauchy准则，不难证明<span class="tex-math">a_n</span>为Cauchy列，从而收敛，设其收敛到<span class="tex-math">a</span>（6分）</p>
<p><strong>8B.</strong> 利用三角不等式，<span class="tex-math">f</span>的黎曼和与<span class="tex-math">a</span>之差的绝对值可以被如下三项之和控制：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">f</span>的黎曼和与<span class="tex-math">f_n</span>的黎曼和之差的绝对值，</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">f_n</span>的黎曼和与<span class="tex-math">a_n</span>的黎曼和之差的绝对值，</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span class="tex-math">|a_n-a|</span>。</p>
</dd>
</dl>
<p>得证。（8分）</p>
<p>（补充证明）<strong>8A</strong> 若<span class="tex-math">\ell=b-a&gt;0</span>，一致收敛蕴含一致Cauchy性质：任给<span class="tex-math">\varepsilon&gt;0</span>，存在<span class="tex-math">N</span>，使<span class="tex-math">m,n\ge N</span>时<span class="tex-math">\sup|f_m-f_n|&lt;\varepsilon/\ell</span>，于是 <span class="tex-math tex-display">|a_m-a_n|\le\int_a^b|f_m-f_n|\,\mathrm{d}x\le\ell\sup|f_m-f_n|&lt;\varepsilon,</span> 由实数完备性，积分列收敛。为避免与区间左端点混淆，把积分列的极限暂记为<span class="tex-math">A</span>。</p>
<p><strong>8B</strong> 取<span class="tex-math">n_0</span>使<span class="tex-math">\|f-f_{n_0}\|_\infty&lt;1</span>，由<span class="tex-math">f_{n_0}</span>有界知<span class="tex-math">f</span>有界。任给<span class="tex-math">\varepsilon&gt;0</span>，取<span class="tex-math">n</span>使<span class="tex-math">\eta=\|f-f_n\|_\infty&lt;\varepsilon/(4\ell)</span>，再取分割<span class="tex-math">P</span>使<span class="tex-math">U(f_n,P)-L(f_n,P)&lt;\varepsilon/2</span>，则 <span class="tex-math tex-display">U(f,P)-L(f,P)\le U(f_n,P)-L(f_n,P)+2\eta\ell&lt;\varepsilon,</span> 故<span class="tex-math">f</span>黎曼可积。又<span class="tex-math">\left|\int_a^bf-\int_a^bf_n\right|\le\ell\|f-f_n\|_\infty\to0</span>，因此<span class="tex-math">\int_a^bf=A</span>，即题中记为<span class="tex-math">a</span>的积分列极限。</p>
</dd>
</dl>
</div>
