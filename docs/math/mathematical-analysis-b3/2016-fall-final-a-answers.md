---
title: "2016 年秋季学期数学分析 B3 期末试卷（A 卷）参考解答"
---

# 2016 年秋季学期数学分析 B3 期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2016-fall-final-a) / **答案** / [试题+答案](/math/mathematical-analysis-b3/2016-fall-final-a-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-a-answers.pdf) · [⬇️ 下载 PDF（102 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-a-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2016-fall-final-a/2016-fall-final-a.tex) · [🗂️ 原合集（第 1-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2016-fall-final-ab.pdf)

</div>

<div class="exam-body" v-pre>
<p>注意：<span class="tex-math">\mathbb Q,\mathbb R</span> 与 <span class="tex-math">\mathbb R^d</span> 分别指全体有理数集合、全体实数集合与 <span class="tex-math">d</span> 维欧氏空间。除问题一、二之外，其他问题的解答要有完整过程。</p>
<dl class="exam-list">
<dt><span>问题一</span></dt>
<dd>
<p>1A 错，1B 错，1C 错，1D 对，1E 对。每问三分。</p>
</dd>
<dt><span>问题二</span></dt>
<dd>
<p><span class="tex-math">A</span> 的极限点集与闭包：<span class="tex-math">[0,1]\times[0,1]</span>，内部：<span class="tex-math">(0,1)\times(0,1)</span>，边界：<span class="tex-math">\{0,1\}\times[0,1]\cup[0,1]\times\{0,1\}</span>，可数稠密子集：<span class="tex-math">A\cap\mathbb Q\times\mathbb Q</span>。</p>
<p><span class="tex-math">B</span> 的极限点集合、闭包与边界：<span class="tex-math">\mathbb R^2</span>，内部为空集，可数稠密子集：<span class="tex-math">\mathbb Q\times\sqrt2\,\mathbb Q^\star</span>，这里 <span class="tex-math">\mathbb Q^\star=\mathbb Q\setminus\{0\}</span>。</p>
<p>每问两分。</p>
</dd>
<dt><span>问题三</span></dt>
<dd>
<p><span class="tex-math">(0,2)</span>。答案对，给四分。说明理由四分，有漏洞至少扣两分。</p>
<p><strong>补充证明：</strong>令 <span class="tex-math">u=x-1</span>。<span class="tex-math">u=0</span> 时各项均为零，绝对收敛。<span class="tex-math">u\ne0</span> 时绝对值相邻项之比为 <span class="tex-math">|u|\cdot\dfrac n{n+1}</span>，极限为 <span class="tex-math">|u|</span>。所以 <span class="tex-math">0&lt;|u|&lt;1</span> 时绝对收敛；<span class="tex-math">|u|&gt;1</span> 时通项不趋于零。<span class="tex-math">|u|=1</span> 时绝对值级数为 <span class="tex-math">\sum n^{-1}</span>，发散。故绝对收敛集合为 <span class="tex-math">(0,2)</span>。</p>
</dd>
<dt><span>问题四</span></dt>
<dd>
<p>这是一道作业题。评分标准：完美解答给满分十分；论理有小的漏洞扣三分；有大的漏洞扣六分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。</p>
<p><strong>补充证明：</strong>设 <span class="tex-math tex-display">K_N(y)=\frac1{N+1}\left|\sum_{j=0}^Ne^{\mathrm ijy}\right|^2=\frac1{N+1}\left(\frac{\sin((N+1)y/2)}{\sin(y/2)}\right)^2,</span> 在零点连续延拓。它非负，展开有限和并积分，利用指数正交性得 <span class="tex-math">\frac1{2\pi}\int_{-\pi}^{\pi}K_N=1</span>。故 <span class="tex-math tex-display">(\sigma_Nf)(a)-f(a)=\frac1{2\pi}\int_{-\pi}^{\pi}(f(a-y)-f(a))K_N(y)\,\mathrm{d}y.</span> 设 <span class="tex-math">|f|\le M</span>。任给 <span class="tex-math">\varepsilon&gt;0</span>，由 <span class="tex-math">a</span> 处连续性选 <span class="tex-math">\delta&gt;0</span>，使 <span class="tex-math">|y|&lt;\delta</span> 时差值绝对值小于 <span class="tex-math">\varepsilon</span>。近区贡献至多 <span class="tex-math">\varepsilon</span>。远区 <span class="tex-math">\delta\le|y|\le\pi</span> 上 <span class="tex-math">K_N\le[(N+1)\sin^2(\delta/2)]^{-1}</span>，所以 <span class="tex-math tex-display">|(\sigma_Nf)(a)-f(a)|\le\varepsilon+\frac{2M}{(N+1)\sin^2(\delta/2)}.</span> 先令 <span class="tex-math">N\to\infty</span>，再令 <span class="tex-math">\varepsilon\downarrow0</span>，即得结论。周期性和题设在 <span class="tex-math">a</span> 的连续性包含端点处的两侧情形。</p>
</dd>
<dt><span>问题五</span></dt>
<dd>
<p>这是一道作业题。评分标准：完美解答给满分十分；论理有小的漏洞扣三分；有大的漏洞扣六分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。</p>
<p><strong>补充证明：</strong>在 <span class="tex-math">\mathbb R^{n^2}</span> 上定义 <span class="tex-math">F(A)=A^2</span>。此映射光滑，展开 <span class="tex-math">(A+H)^2</span> 得 <span class="tex-math">DF_A(H)=AH+HA</span>，故 <span class="tex-math">DF_I(H)=2H</span> 可逆。反函数定理给出 <span class="tex-math">I</span> 的开邻域 <span class="tex-math">U,V</span>，使 <span class="tex-math">F:U\to V</span> 为微分同胚。因此每个 <span class="tex-math">M\in V</span> 都存在唯一 <span class="tex-math">A\in U</span> 使 <span class="tex-math">A^2=M</span>。这同时证明邻近单位阵的矩阵有平方根，以及根限定在单位阵邻域时的唯一性。</p>
</dd>
<dt><span>问题六</span></dt>
<dd>
<p>这几乎是一道作业题。用隐函数定理证明 <span class="tex-math">M</span> 为 <span class="tex-math">C^\infty</span> 曲面给两分，写出 <span class="tex-math">M</span> 可以表示成定义在 <span class="tex-math">\mathbb R^{n-1}</span> 的开集 <span class="tex-math tex-display">\{(x_1,\cdots,x_{n-1})\in\mathbb R^{n-1}:\ x_1x_2\cdots x_{n-1}\ne0\}</span> 上的 <span class="tex-math">C^\infty</span> 函数 <span class="tex-math">f(x_1,\cdots,x_{n-1})=\dfrac1{x_1x_2\cdots x_{n-1}}</span> 的图像给两分。由后者同时得出 <span class="tex-math">M</span> 为 <span class="tex-math">C^\infty</span> 曲面者直接给四分。写出切空间为满足方程 <span class="tex-math tex-display">\langle x-(1,1,\cdots,1),(1,1,\cdots,1)\rangle=x_1+\cdots+x_n-n=0</span> 的超平面给两分。</p>
<p><strong>补充证明：</strong>令 <span class="tex-math">G(x)=\prod_{i=1}^nx_i-1</span>。在 <span class="tex-math">M=G^{-1}(0)</span> 上每个坐标非零，且 <span class="tex-math">\partial_iG=\prod_{j\ne i}x_j=1/x_i\ne0</span>，所以 <span class="tex-math">0</span> 是正则值，<span class="tex-math">M</span> 是 <span class="tex-math">(n-1)</span> 维 <span class="tex-math">C^\infty</span> 曲面。具体图像可取 <span class="tex-math tex-display">x_n=\frac1{x_1\cdots x_{n-1}},\qquad(x_1,\ldots,x_{n-1})\in U=\{x_1\cdots x_{n-1}\ne0\}.</span> <span class="tex-math">U</span> 开，图像函数光滑，参数映射含 <span class="tex-math">(n-1)</span> 阶单位子矩阵，秩为 <span class="tex-math">n-1</span>；投影为其连续逆。此图像恰为全部 <span class="tex-math">M</span>。在 <span class="tex-math">p=(1,\ldots,1)</span> 处，<span class="tex-math">DG_p(h)=\sum_ih_i</span>，故 <span class="tex-math tex-display">T_pM=\Bigl\{h:\sum_ih_i=0\Bigr\}.</span> 对应仿射切平面为 <span class="tex-math">p+T_pM=\{x:\sum_ix_i=n\}</span>。</p>
<p>这是一道作业题。评分标准：完美解答给满分六分；仅有小的漏洞扣1分；有大的漏洞扣3分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。</p>
<p><strong>补充证明：</strong>连续紧支集函数及 <span class="tex-math">x\mapsto f(tx)</span> 均绝对可积。取包含各自支集的有界区域，使用换元 <span class="tex-math">y=tx</span>，其 Jacobi 行列式绝对值为 <span class="tex-math">t^n</span>，得到 <span class="tex-math tex-display">\int_{\mathbb R^n}f(tx)\,\mathrm{d}x=t^{-n}\int_{\mathbb R^n}f(y)\,\mathrm{d}y.</span></p>
</dd>
<dt><span>问题七</span></dt>
<dd>
<p>对于 7A 与 7B 两道题都解答的学生，选 7A 进行判分。</p>
<p>由 <span class="tex-math">f</span> 黎曼可积，任给 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">[0,1]</span> 的分割 <span class="tex-math">\pi</span>，使得 <span class="tex-math">\overline S_\pi(f)-\underline S_\pi(f)&lt;\epsilon</span>（4分）。利用 <span class="tex-math">\overline S_\pi(f)</span>，<span class="tex-math">\underline S_\pi(f)</span> 构造出有限个边平行于坐标轴的矩形，它们覆盖 <span class="tex-math">G(f)</span>，两两不重叠，并且它们的面积之和恰好等于 <span class="tex-math">\overline S_\pi(f)-\underline S_\pi(f)</span>（6分）。</p>
<p>评分标准：完美解答给满分；仅有小的漏洞扣2分；有大的漏洞扣5分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。</p>
<p><span class="tex-math">B</span> 道路连通，从而连通。判断正确得四分。证明占六分。</p>
<p>证明如下：任取 <span class="tex-math">B</span> 中两个不同的点 <span class="tex-math">(x_1,y_1)</span> 与 <span class="tex-math">(x_2,y_2)</span>。只需说明 <span class="tex-math">B</span> 中存在连接它们的折线。事实上，可以不妨设 <span class="tex-math">x_1\notin\mathbb Q</span>。如果 <span class="tex-math">y_2\notin\mathbb Q</span>，那么从 <span class="tex-math">(x_1,y_1)</span> 到 <span class="tex-math">(x_1,y_2)</span> 的水平线段与从 <span class="tex-math">(x_1,y_2)</span> 到 <span class="tex-math">(x_2,y_2)</span> 的铅直线段（原文如此，应为铅直线段与水平线段）都含于 <span class="tex-math">B</span>。如果 <span class="tex-math">y_2\in\mathbb Q</span>，那么 <span class="tex-math">x_2\notin\mathbb Q</span>。取 <span class="tex-math">y_3\notin\mathbb Q</span>，那么从 <span class="tex-math">(x_1,y_1)</span> 到 <span class="tex-math">(x_1,y_3)</span> 的铅直线段，从 <span class="tex-math">(x_1,y_3)</span> 到 <span class="tex-math">(x_2,y_3)</span> 的水平线段，与从 <span class="tex-math">(x_2,y_3)</span> 到 <span class="tex-math">(x_2,y_2)</span> 的铅直线段都含于 <span class="tex-math">B</span>。</p>
<p>证明评分标准：完美解答给满分六分；仅有小的漏洞扣1分；有大的漏洞扣3分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。</p>
</dd>
<dt><span>问题八<span class="tex-math">^*</span></span></dt>
<dd>
<p>评分标准：每问五分，一共三问。完美解答给满分五分；仅有小的漏洞扣1分；有大的漏洞扣3分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。各问的参考解答如下。</p>
<p>取 <span class="tex-math">R&gt;0</span> 充分使得 <span class="tex-math">B_R=\{x\in\mathbb R^n:|x|\le R\}</span> 包含 <span class="tex-math">K</span>，记 <span class="tex-math">c=\sup_{x\in B_R}\|df(x)\|</span>。当 <span class="tex-math">|t|</span> 充分小时，<span class="tex-math">|t|c&lt;1/2</span>。那么任给 <span class="tex-math">x,y\in K\subset B_R</span>，由拟微分中值定理，成立 <span class="tex-math">|tf(x)-tf(y)|\le|x-y|/2</span>。从而 <span class="tex-math">|\Phi_t(x)-\Phi_t(y)|\ge|x-y|-|tf(x)-tf(y)|\ge|x-y|/2</span>，即证 <span class="tex-math">\Phi_t:K\to\mathbb R^n</span> 为单射。</p>
<p>由 <span class="tex-math">\Phi_t</span> 的齐次性，只需证明 <span class="tex-math">r=1</span> 的情形。另外，由 <span class="tex-math">f</span> 满足的三个补充条件得知 <span class="tex-math">|\Phi_t(x)|=\sqrt{1+t^2}|x|</span>，从而 <span class="tex-math">\Phi_t</span> 将 <span class="tex-math">S(r)</span> 映到 <span class="tex-math">S(\sqrt{1+t^2}r)</span>。下面证明 <span class="tex-math">\Phi_t:S(1)\to S(\sqrt{1+t^2})</span> 为满射。取紧致子集 <span class="tex-math">K=\{x\in\mathbb R^n:1/2\le|x|\le3/2\}</span>。那么类似 8A，当 <span class="tex-math">|t|</span> 充分小时，成立 <span class="tex-math">|tf(x)-tf(y)|\le|x-y|/2</span> for all <span class="tex-math">x,y\in K</span>，并且还成立 <span class="tex-math">|tf(x)|\le3|t|/2\le1/2</span> for all <span class="tex-math">x\in K</span>。任取 <span class="tex-math">x_0\in S(1)</span>，容易看出辅助映射 <span class="tex-math">x\mapsto x_0+tf(x)</span> 将 <span class="tex-math">K</span> 映到自身，为压缩因子为 <span class="tex-math">1/2</span> 的压缩映射。由压缩映射原理，存在唯一的 <span class="tex-math">x\in K</span> 使得 <span class="tex-math">x=x_0+tf(x)</span>，i.e. <span class="tex-math">\Phi_t(x)=x_0</span>。将 <span class="tex-math">x</span> 与 <span class="tex-math">x_0</span> 同时乘以 <span class="tex-math">\sqrt{1+t^2}</span>，得证 <span class="tex-math">\Phi_t:S(1)\to S(\sqrt{1+t^2})</span> 为满射。</p>
<p>首先由 8B 知，当 <span class="tex-math">|t|</span> 充分小时，<span class="tex-math">\Phi_t:A\to\sqrt{1+t^2}A</span> 为满射。由 8A 知，当 <span class="tex-math">|t|</span> 充分小时，它为单射。另一方面，当 <span class="tex-math">|t|</span> 充分小时，<span class="tex-math">\sup_{x\in A}\|d\Phi_t(x)-I\|=\sup_{x\in A}|t|\|df(x)\|</span> 亦然，那么 <span class="tex-math">d\Phi_t</span> 在 <span class="tex-math">A</span> 上处处可逆。由逆映射定理的推论知 <span class="tex-math">\Phi_t:A\to\sqrt{1+t^2}A</span> 为开映射，所以为同胚。</p>
</dd>
</dl>
</div>
