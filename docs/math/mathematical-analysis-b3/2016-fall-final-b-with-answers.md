---
title: "2016 年秋季学期数学分析 B3 期末试卷（B 卷）及参考解答"
---

# 2016 年秋季学期数学分析 B3 期末试卷（B 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2016-fall-final-b) / [答案](/math/mathematical-analysis-b3/2016-fall-final-b-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-b-with-answers.pdf) · [⬇️ 下载 PDF（111 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2016-fall-final-b-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2016-fall-final-b/2016-fall-final-b.tex) · [🗂️ 原合集（第 6-9 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2016-fall-final-ab.pdf)

</div>

<div class="exam-body" v-pre>
<p>注意：<span class="tex-math">\mathbb Q,\mathbb R</span> 与 <span class="tex-math">\mathbb R^d</span> 分别指全体有理数集合、全体实数集合与 <span class="tex-math">d</span> 维欧氏空间。除问题一、二之外，其他问题的解答要有完整过程。</p>
<dl class="exam-list">
<dt><span>问题一</span></dt>
<dd>
<p>（15分）判断如下命题的正误，答案直接写在试卷上，不要写出解答过程。</p>
<p><strong>1A</strong> <span class="blank"></span> 一个有理数 Cauchy 列一定有界。</p>
<p><strong>1B</strong> <span class="blank"></span> 设 <span class="tex-math">\mathbb R</span> 上的实值函数 <span class="tex-math">f</span> 在点 <span class="tex-math">x_0</span> 处连续。那么对于任意 <span class="tex-math">\epsilon&gt;0</span>，存在 <span class="tex-math">\delta&gt;0</span>，使得对任意实数 <span class="tex-math">x</span>，只要 <span class="tex-math">|x-x_0|&lt;\delta</span>，就有 <span class="tex-math">|f(x)-f(x_0)|&lt;\epsilon</span>。</p>
<p><strong>1C</strong> <span class="blank"></span> 设 <span class="tex-math">D</span> 是 <span class="tex-math">\mathbb R</span> 的可数无限子集。那么存在一个单调增函数 <span class="tex-math">g:\mathbb R\to\mathbb R</span>，它的不连续点集合恰好是 <span class="tex-math">D</span>。</p>
<p><strong>1D</strong> <span class="blank"></span> 设 <span class="tex-math">h</span> 是定义在闭区间 <span class="tex-math">[0,1]</span> 上的黎曼可积函数。那么 <span class="tex-math">h</span> 的不连续点集合一定是有限集合。</p>
<p><strong>1E</strong> <span class="blank"></span> 闭区间 <span class="tex-math">[0,1]</span> 上一致有界的连续实值函数列一定有一致收敛子列。</p>
<p><strong>【解答】</strong> 1A 对，1B 对，1C 对，1D 错，1E 错。每问三分。</p>
</dd>
<dt><span>问题二</span></dt>
<dd>
<p>（20分）分别写出欧氏平面 <span class="tex-math">\mathbb R^2</span> 的子集 <span class="tex-math">A</span> 和 <span class="tex-math">B</span> 的极限点集合、内部、闭包、边界和一个可数稠密子集，不要解答过程，这里 <span class="tex-math tex-display">A=(0,1)\times\mathbb R=\{(x,y)\in\mathbb R^2:\ 0&lt;x&lt;1\},</span> <span class="tex-math tex-display">B=\mathbb Q\times(\mathbb R\setminus\mathbb Q)=\{(x,y)\in\mathbb R^2:\ x\in\mathbb Q,\ y\notin\mathbb Q\}.</span></p>
<p><strong>【解答】</strong> <span class="tex-math">A</span> 的极限点集与闭包：<span class="tex-math">[0,1]\times\mathbb R</span>，内部：<span class="tex-math">A</span>，边界：<span class="tex-math">\{0,1\}\times\mathbb R</span>，可数稠密子集：<span class="tex-math">A\cap\mathbb Q\times\mathbb Q</span>。</p>
<p><span class="tex-math">B</span> 的极限点集合、闭包与边界：<span class="tex-math">\mathbb R^2</span>，内部为空集，可数稠密子集：<span class="tex-math">\mathbb Q\times\sqrt2\,\mathbb Q^\star</span>，这里 <span class="tex-math">\mathbb Q^\star=\mathbb Q\setminus\{0\}</span>。</p>
<p>每问两分。</p>
</dd>
<dt><span>问题三</span></dt>
<dd>
<p>（8分）写出使得幂级数 <span class="tex-math">\displaystyle\sum_{n=1}^{\infty}\frac{(x+1)^n}{\sqrt n}</span> 绝对收敛的所有实数构成的集合，并说明理由。</p>
<p><strong>【解答】</strong> <span class="tex-math">(-2,0)</span>。答案对，给四分。说明理由四分，有漏洞至少扣两分。</p>
<p><strong>补充证明：</strong>令 <span class="tex-math">u=x+1</span>。<span class="tex-math">u=0</span> 时各项均为零，绝对收敛。<span class="tex-math">u\ne0</span> 时绝对值相邻项之比为 <span class="tex-math">|u|\bigl(n/(n+1)\bigr)^{1/2}</span>，极限为 <span class="tex-math">|u|</span>。所以 <span class="tex-math">0&lt;|u|&lt;1</span> 时绝对收敛；<span class="tex-math">|u|&gt;1</span> 时通项不趋于零。<span class="tex-math">|u|=1</span> 时绝对值级数为 <span class="tex-math">\sum n^{-1/2}</span>，发散。故绝对收敛集合为 <span class="tex-math">(-2,0)</span>。</p>
</dd>
<dt><span>问题四</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f</span> 为 <span class="tex-math">\mathbb R</span> 上连续实值函数，它的周期为 <span class="tex-math">2\pi</span>，并且 <span class="tex-math">f</span> 在 <span class="tex-math">a\in[0,2\pi]</span> 处二阶连续可微。证明 <span class="tex-math">\lim_{N\to\infty}(S_Nf)(a)=f(a)</span>，其中 <span class="tex-math tex-display">(S_Nf)(x):=\frac1{2\pi}\int_{-\pi}^{\pi}f(x-y)\frac{\sin\left(N+\frac12\right)y}{\sin\frac y2}\,\mathrm{d}y.</span></p>
<p><strong>【解答】</strong> 证明类似于课程讲义的定理 3.5.1，但是这道题不是该定理的直接推论。</p>
<p>评分标准：完美解答给满分十分；论理有小的漏洞扣三分；有大的漏洞扣六分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。</p>
<p><strong>补充证明：</strong>Dirichlet 核 <span class="tex-math">D_N(y)=\sum_{k=-N}^Ne^{\mathrm iky}</span> 为偶函数且 <span class="tex-math">(2\pi)^{-1}\int_{-\pi}^{\pi}D_N=1</span>。令 <span class="tex-math tex-display">h(y)=\frac{f(a-y)+f(a+y)-2f(a)}{2\sin(y/2)},\quad0&lt;y\le\pi.</span> 在 <span class="tex-math">a</span> 附近的 Taylor 展开给出分子 <span class="tex-math">f''(a)y^2+o(y^2)</span>，故 <span class="tex-math">h(y)\to0</span>。补 <span class="tex-math">h(0)=0</span> 后，<span class="tex-math">h</span> 在 <span class="tex-math">[0,\pi]</span> 连续。利用核的偶性， <span class="tex-math tex-display">(S_Nf)(a)-f(a)=\frac1\pi\int_0^\pi h(y)\sin\left(\left(N+\tfrac12\right)y\right)\,\mathrm{d}y.</span> 由 Riemann–Lebesgue 引理右侧趋于零。具体可用阶梯函数在 <span class="tex-math">L^1</span> 中逼近 <span class="tex-math">h</span>，每段正弦积分是 <span class="tex-math">O\bigl((N+1/2)^{-1}\bigr)</span>，误差由 <span class="tex-math">L^1</span> 范数控制。这也说明半整数频率无妨。</p>
</dd>
<dt><span>问题五</span></dt>
<dd>
<p>（10分）将 <span class="tex-math">n</span> 阶实方阵全体等同于欧氏空间 <span class="tex-math">\mathbb R^{n\times n}=\mathbb R^{n^2}</span>。证明：对每个与 <span class="tex-math">n</span> 阶单位矩阵 <span class="tex-math">I_n</span> 很靠近的 <span class="tex-math">n</span> 阶实方阵 <span class="tex-math">M</span>，都存在 2017 次方根 <span class="tex-math">A</span>（方程 <span class="tex-math">A^{2017}=M</span> 的解）；并且若 <span class="tex-math">A</span> 与 <span class="tex-math">I_n</span> 很靠近，那么方程 <span class="tex-math">A^{2017}=M</span> 的解是唯一的。</p>
<p><strong>【解答】</strong> 这是一道作业题的变形。评分标准：完美解答给满分十分；论理有小的漏洞扣三分；有大的漏洞扣六分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。</p>
<p><strong>补充证明：</strong>定义光滑多项式映射 <span class="tex-math">F(A)=A^{2017}</span>，其导数为 <span class="tex-math tex-display">DF_A(H)=\sum_{j=0}^{2016}A^jHA^{2016-j}.</span> 所以 <span class="tex-math">DF_I(H)=2017H</span> 可逆。由反函数定理，存在单位阵邻域 <span class="tex-math">U,V</span>，使 <span class="tex-math">F:U\to V</span> 为微分同胚。每个 <span class="tex-math">M\in V</span> 都有唯一 <span class="tex-math">A\in U</span> 满足 <span class="tex-math">A^{2017}=M</span>，正是所求局部存在性和唯一性。</p>
</dd>
<dt><span>问题六</span></dt>
<dd>
<p><strong>6A</strong>（6分）证明 <span class="tex-math">n\ge2</span> 维欧氏空间 <span class="tex-math">\mathbb R^n</span> 的子集 <span class="tex-math tex-display">M=\{x=(x_1,\cdots,x_n)\in\mathbb R^n:\ x_1+x_2^2+\cdots+x_n^n=n\}</span> 是 <span class="tex-math">(n-1)</span> 维 <span class="tex-math">C^\infty</span> 曲面，具体写出 <span class="tex-math">M</span> 的函数图像表示，并求 <span class="tex-math">M</span> 在点 <span class="tex-math">(\underbrace{1,1,\cdots,1}_n)</span> 处的切空间。</p>
<p><strong>【解答】</strong> 这几乎是一道作业题。用隐函数定理证明 <span class="tex-math">M</span> 为 <span class="tex-math">C^\infty</span> 曲面给两分，写出 <span class="tex-math">M</span> 可以表示成定义在 <span class="tex-math">\mathbb R^{n-1}</span> 上的 <span class="tex-math">C^\infty</span> 函数 <span class="tex-math">f(x_2,\cdots,x_n)=n-(x_2^2+\cdots+x_n^2)</span>（原文如此，应为 <span class="tex-math">n-(x_2^2+\cdots+x_n^n)</span>）的图像给两分。由后者同时得出 <span class="tex-math">M</span> 为 <span class="tex-math">C^\infty</span> 曲面者直接给四分。写出切空间为满足方程 <span class="tex-math tex-display">\langle x-(1,1,\cdots,1),(1,2,\cdots,n)\rangle=x_1+\cdots+x_n-\frac{n(n+1)}2=0</span> （原文如此，应为 <span class="tex-math">x_1+2x_2+\cdots+nx_n-\frac{n(n+1)}2=0</span>）的超平面给两分。</p>
<p><strong>补充证明：</strong>令 <span class="tex-math">G(x)=x_1+\sum_{j=2}^nx_j^j-n</span>。因 <span class="tex-math">\partial_1G=1</span>，零是正则值，所以 <span class="tex-math">M</span> 为 <span class="tex-math">(n-1)</span> 维 <span class="tex-math">C^\infty</span> 曲面。其全局图像为 <span class="tex-math tex-display">x_1=n-\sum_{j=2}^nx_j^j,\qquad(x_2,\ldots,x_n)\in\mathbb R^{n-1}.</span> 图像参数映射的后 <span class="tex-math">(n-1)</span> 行为单位阵，秩为 <span class="tex-math">n-1</span>，与曲面维数一致。<span class="tex-math">p=(1,\ldots,1)</span> 处 <span class="tex-math">\nabla G(p)=(1,2,\ldots,n)</span>，因此 <span class="tex-math tex-display">T_pM=\{h:\ h_1+2h_2+\cdots+nh_n=0\}.</span> 仿射切平面为 <span class="tex-math">p+T_pM</span>。</p>
<p><strong>6B</strong>（6分）设 <span class="tex-math">f</span> 为 <span class="tex-math">\mathbb R^n</span> 上具有紧致支集的实值连续函数。证明：对于任意 <span class="tex-math">t&gt;0</span> 成立 <span class="tex-math tex-display">\int_{\mathbb R^n}f(x/t)\,\mathrm{d}x=t^n\int_{\mathbb R^n}f(x)\,\mathrm{d}x,</span> 其中 <span class="tex-math">x/t=(x_1/t,\cdots,x_n/t)</span>。</p>
<p><strong>【解答】</strong> 这是一道作业题。评分标准：完美解答给满分六分；仅有小的漏洞扣1分；有大的漏洞扣3分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。</p>
<p><strong>补充证明：</strong>连续紧支集函数及 <span class="tex-math">x\mapsto f(x/t)</span> 均绝对可积。取包含各自支集的有界区域，使用换元 <span class="tex-math">y=x/t</span>（<span class="tex-math">x=ty</span>），其 Jacobi 行列式绝对值为 <span class="tex-math">t^n</span>，得到 <span class="tex-math tex-display">\int_{\mathbb R^n}f(x/t)\,\mathrm{d}x=t^n\int_{\mathbb R^n}f(y)\,\mathrm{d}y.</span></p>
</dd>
<dt><span>问题七</span></dt>
<dd>
<p>（10分）设 <span class="tex-math">f</span> 是正方形 <span class="tex-math">[0,1]\times[0,1]=\{(x,y)\in\mathbb R^2:\ 0\le x,y\le1\}</span> 上实值连续函数。从定义出发证明 <span class="tex-math">f</span> 在 <span class="tex-math">[0,1]\times[0,1]</span> 上黎曼可积。</p>
<p><strong>【解答】</strong> 这是课程讲义的定理 6.2.4 的特例，但是要求学生从原始定义出发重新证明。</p>
<p>评分标准：完美解答给满分；仅有小的漏洞扣2分；有大的漏洞扣5分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。对于引用定理 6.2.4 证明的学生给3分。</p>
<p><strong>补充证明：</strong>设 <span class="tex-math">D=[0,1]^2</span>。<span class="tex-math">f</span> 在紧集 <span class="tex-math">D</span> 上连续，因而有界且一致连续。给定 <span class="tex-math">\varepsilon&gt;0</span>，取 <span class="tex-math">\delta&gt;0</span> 使 <span class="tex-math">P,Q\in D</span> 且 <span class="tex-math">|P-Q|&lt;\delta</span> 时 <span class="tex-math">|f(P)-f(Q)|&lt;\varepsilon/2</span>。以边长 <span class="tex-math">1/m</span> 的正方格分割 <span class="tex-math">D</span>，其中 <span class="tex-math">\sqrt2/m&lt;\delta</span>。每个闭小方格 <span class="tex-math">C</span> 上最大值与最小值之差至多 <span class="tex-math">\varepsilon/2</span>，所以 <span class="tex-math tex-display">U(f,\mathcal P)-L(f,\mathcal P)=\sum_C\bigl(\sup_Cf-\inf_Cf\bigr)|C|\le(\varepsilon/2)|D|&lt;\varepsilon.</span> 按 Darboux 上下和判据，<span class="tex-math">f</span> 在 <span class="tex-math">D</span> 上黎曼可积。</p>
</dd>
<dt><span>问题八<span class="tex-math">^*</span></span></dt>
<dd>
<p>设 <span class="tex-math">F</span> 是 <span class="tex-math">\mathbb R^2</span> 的闭子集，并且 <span class="tex-math">F</span> 的内部 <span class="tex-math">\operatorname{Int}(F)</span> 与 <span class="tex-math">F</span> 的余集 <span class="tex-math">F^c:=\mathbb R^2\setminus F</span> 都非空。</p>
<p><strong>【解答】</strong> 评分标准：第一问五分，第二问十分。第一（二）问完美解答给满分，仅有小的漏洞扣1（2）分；有大的漏洞扣3（5）分；一开始就有严重的逻辑错误而导致整个推理链条断裂得零分。各问的参考解答如下。</p>
<p><strong>8A</strong>（5分）证明：任取 <span class="tex-math">x\in\operatorname{Int}(F)</span>，任取 <span class="tex-math">y\in F^c</span>，证明从 <span class="tex-math">x</span> 到 <span class="tex-math">y</span> 的线段 <span class="tex-math tex-display">\overline{xy}:=\{tx+(1-t)y\mid t\in[0,1]\}</span> 上必定含有 <span class="tex-math">F</span> 的边界点。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math">t_0=\sup\{t:\ tx+(1-t)y\in\operatorname{Int}(F)\}</span>。那么由于 <span class="tex-math">x\in\operatorname{Int}(F)</span>，则 <span class="tex-math">t_0&gt;0</span>；由于 <span class="tex-math">y\in F^c</span>（开集），得 <span class="tex-math">0&lt;t_0&lt;1</span>。那么由 <span class="tex-math">t_0</span> 的定义知 <span class="tex-math">t_0x+(1-t_0)y</span> 必定属于 <span class="tex-math">\partial F</span>。</p>
<p><strong>补充证明：</strong>写 <span class="tex-math">\gamma(t)=(1-t)x+ty</span>，<span class="tex-math">0\le t\le1</span>。集合 <span class="tex-math">E=\gamma^{-1}(F)</span> 是 <span class="tex-math">[0,1]</span> 的非空闭子集，包含 <span class="tex-math">0</span>。由 <span class="tex-math">F^c</span> 为开集且 <span class="tex-math">\gamma(1)=y\in F^c</span>，点 <span class="tex-math">1</span> 的一个相对邻域与 <span class="tex-math">E</span> 不相交。取 <span class="tex-math">t_0=\max E&lt;1</span>，则 <span class="tex-math">\gamma(t_0)\in F</span>，且右侧任意近的 <span class="tex-math">\gamma(t)</span> 都在 <span class="tex-math">F^c</span> 中。由连续性，<span class="tex-math">\gamma(t_0)\in\partial F</span>。</p>
<p><strong>8B</strong>（10分）证明：<span class="tex-math">F</span> 的边界集合 <span class="tex-math">\partial F</span> 是不可数集合。</p>
<p><strong>提示：</strong>8A 与 8B 独立评分，可以使用 8A 证明 8B。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">F^c</span> 为非空开集，那么 <span class="tex-math">F^c</span> 包含以 <span class="tex-math">y\in F^c</span> 为心，以某个 <span class="tex-math">r&gt;0</span> 为半径的闭球 <span class="tex-math">B</span>。从 <span class="tex-math">x</span> 出发恰有两条射线与 <span class="tex-math">B</span> 分别相切于 <span class="tex-math">z_1,z_2</span>。任给圆周 <span class="tex-math">\partial B</span> 上 <span class="tex-math">z_1</span> 与 <span class="tex-math">z_2</span> 之间的劣弧 <span class="tex-math">\overset{\frown}{z_1z_2}</span> 上的一点 <span class="tex-math">z</span>，由 8B（原文如此，应为 8A），线段 <span class="tex-math">\overline{xz}</span> 与 <span class="tex-math">\partial F</span> 相交，并且由几何直观得这一族线段 <span class="tex-math">\{\overline{xz}:z\in\overset{\frown}{z_1z_2}\}</span> 除了在端点 <span class="tex-math">x</span> 之外两两不交，从而我们得到从集合 <span class="tex-math">\overset{\frown}{z_1z_2}</span> 到 <span class="tex-math">\partial F</span> 的单射。由于劣弧与区间 <span class="tex-math">[0,1]</span> 同胚，劣弧为不可数集合，从而 <span class="tex-math">\partial F</span> 也不可数。</p>
</dd>
</dl>
</div>
