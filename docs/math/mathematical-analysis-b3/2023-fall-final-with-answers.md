---
title: "2023 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答"
---

# 2023 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2023-fall-final) / [答案](/math/mathematical-analysis-b3/2023-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（112 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2023-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2023-fall-final/2023-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2023-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>【30 分】填空题与判断题。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>设 <span class="tex-math">\mathbb R^3</span> 上的线性变换 <span class="tex-math">\mathscr A</span> 将任意的向量 <span class="tex-math">(x,y,z)</span> 映为 <span class="tex-math">(2x-y,y+z,x)</span>，则它在 <span class="tex-math">(0,0,0)</span> 处的微分将向量 <span class="tex-math">(2022,2023,2024)</span> 映成<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 线性映射在每一点的微分均等于自身，故 <span class="tex-math tex-display">\mathrm d\mathscr A_0(2022,2023,2024)
=(2\cdot2022-2023,\ 2023+2024,\ 2022)
=\boxed{(2021,4047,2022)}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>设 <span class="tex-math">3</span> 阶实对称方阵 <span class="tex-math">\bm A</span> 的特征值为 <span class="tex-math">-1,2,3</span>，当 <span class="tex-math">x=(x_1,x_2,x_3)</span> 取遍 <span class="tex-math">\mathbb R^3</span> 中所有满足 <span class="tex-math">x_1^2+x_2^2+x_3^2=2024</span> 的向量时，函数 <span class="tex-math">x\bm Ax^{\mathrm T}</span> 的最小值为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 实对称矩阵可正交对角化。对行向量 <span class="tex-math">x</span> 作相应正交坐标变换得 <span class="tex-math">u</span>，则 <span class="tex-math tex-display">x\bm Ax^{\mathrm T}=-u_1^2+2u_2^2+3u_3^2,\qquad
u_1^2+u_2^2+u_3^2=2024.</span> 因此 <span class="tex-math">x\bm Ax^{\mathrm T}\ge-2024</span>，在 <span class="tex-math">u_2=u_3=0</span>、<span class="tex-math">u_1=\pm\sqrt{2024}</span> 时取等。最小值为 <span class="tex-math">\boxed{-2024}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>记 <span class="tex-math">B_r=\{(x,y)\in\mathbb R^2:(x-3)^2+(y-4)^2&lt;r^2\}</span>，<span class="tex-math">r&gt;0</span>。那么使得 <span class="tex-math tex-display">\varphi:B_r\to\varphi(B_r),\qquad(x,y)\mapsto(x^2-y^2,2xy)</span> 为同胚的正数 <span class="tex-math">r</span> 的上确界是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 答案为 <span class="tex-math">\boxed{5}</span>。将平面视为复平面，映射是 <span class="tex-math">z\mapsto z^2</span>，圆心 <span class="tex-math">c=3+4\mathrm i</span> 且 <span class="tex-math">|c|=5</span>。当 <span class="tex-math">r\le5</span> 时 <span class="tex-math">B(c,r)</span> 与 <span class="tex-math">B(-c,r)</span> 两开圆盘不交，且不含零，故平方映射在其上单射；其导数处处非零，局部逆拼成像上的连续逆。若 <span class="tex-math">r&gt;5</span>，圆盘含原点的某个邻域，因而含一对互为相反数的非零点，平方映射不再单射。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p><span class="tex-math">\mathbb R^n</span> 中的连通开集一定道路连通。<br />
判断正误：<span class="blank"></span></p>
<p><strong>【解答】</strong> 判断正确。设非空连通开集为 <span class="tex-math">U</span>，固定 <span class="tex-math">x_0\in U</span>，令 <span class="tex-math">V</span> 为可在 <span class="tex-math">U</span> 内沿折线连接到 <span class="tex-math">x_0</span> 的点集。它非空。任取 <span class="tex-math">x\in U</span>，可取球 <span class="tex-math">B(x,r)\subset U</span>；球中任意两点可用直线段连接。因此若球与 <span class="tex-math">V</span> 相交，整个球都在 <span class="tex-math">V</span> 内；否则整个球都在 <span class="tex-math">U\setminus V</span> 内。由此 <span class="tex-math">V</span> 与 <span class="tex-math">U\setminus V</span> 均相对开。连通性及 <span class="tex-math">V\ne\varnothing</span> 给出 <span class="tex-math">V=U</span>，所以 <span class="tex-math">U</span> 道路连通。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>对 <span class="tex-math">[0,1]</span> 上的实值连续函数空间 <span class="tex-math">C([0,1])</span> 赋予 <span class="tex-math">\sup</span> 范数，那么 <span class="tex-math">[0,1]</span> 上次数低于 <span class="tex-math">2024</span> 的实系数多项式全体是它的闭子集。<br />
判断正误：<span class="blank"></span></p>
<p><strong>【解答】</strong> 判断正确。该集合是 <span class="tex-math tex-display">\operatorname{span}\{1,x,\ldots,x^{2023}\}\subset C([0,1]),</span> 其维数为 <span class="tex-math">2024</span>。赋范空间中的有限维线性子空间在诱导范数下完备，而度量空间的完备子集闭，故该多项式子空间在 <span class="tex-math">\sup</span> 范数下闭。</p>
</dd>
<dt><span>(6)</span></dt>
<dd>
<p>设 <span class="tex-math">D</span> 为 <span class="tex-math">\mathbb R^2</span> 的非空有界子集。那么 <span class="tex-math">\partial D</span> 是 <span class="tex-math">\mathbb R^2</span> 的非空紧致子集。<br />
判断正误：<span class="blank"></span></p>
<p><strong>【解答】</strong> 判断正确。 <span class="tex-math tex-display">\partial D=\overline D\cap\overline{\mathbb R^2\setminus D}</span> 为闭集，又包含于有界集 <span class="tex-math">\overline D</span>，故紧致。若 <span class="tex-math">\partial D=\varnothing</span>，则 <span class="tex-math">\overline D=\operatorname{int}D</span>。由 <span class="tex-math">\operatorname{int}D\subset D\subset\overline D</span>，得 <span class="tex-math">D</span> 既开又闭。<span class="tex-math">\mathbb R^2</span> 连通，故非空的 <span class="tex-math">D</span> 只能是 <span class="tex-math">\mathbb R^2</span>，这与有界性矛盾。因此 <span class="tex-math">\partial D</span> 非空。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>【12 分】设 <span class="tex-math">\mathbb M(n)</span> 是 <span class="tex-math">n</span> 阶实方阵的全体，定义映射 <span class="tex-math">\phi:\mathbb M(n)\to\mathbb M(n)</span> 为 <span class="tex-math">\phi(A)=AA^{\mathrm T}</span>。求 <span class="tex-math">\mathrm d\phi_A(H)</span>，其中 <span class="tex-math">A,H\in\mathbb M(n)</span>。</p>
<p><strong>【解答】</strong> 展开得 <span class="tex-math tex-display">\phi(A+H)-\phi(A)=AH^{\mathrm T}+HA^{\mathrm T}+HH^{\mathrm T}.</span> 映射 <span class="tex-math">H\mapsto AH^{\mathrm T}+HA^{\mathrm T}</span> 为线性映射。取 Frobenius 范数，有 <span class="tex-math">\|HH^{\mathrm T}\|\le\|H\|^2=o(\|H\|)</span>，因此 <span class="tex-math tex-display">\boxed{\mathrm d\phi_A(H)=AH^{\mathrm T}+HA^{\mathrm T}}.</span></p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>【12 分】设 <span class="tex-math">U</span> 是 <span class="tex-math">\mathbb R^n</span> 的非空开子集，<span class="tex-math">\phi:U\to\mathbb R^n</span> 为 <span class="tex-math">C^1</span> 映射。设函数 <span class="tex-math">f:\mathbb R^n\to\mathbb R</span> 满足 <span class="tex-math">f\circ\phi\equiv0</span>，且 <span class="tex-math">f^{-1}(0)</span> 为 Jordan 零测集。证明：对于任意 <span class="tex-math">x\in U</span>，都有 <span class="tex-math">\operatorname{rank}\mathrm d\phi(x)&lt;n</span>。</p>
<p><strong>【解答】</strong> 反设某个 <span class="tex-math">x_0\in U</span> 满足 <span class="tex-math">\operatorname{rank}\mathrm d\phi(x_0)=n</span>。由反函数定理，存在 <span class="tex-math">x_0</span> 的开邻域 <span class="tex-math">V\subset U</span>，使 <span class="tex-math">\phi|_V</span> 为到非空开集 <span class="tex-math">W=\phi(V)</span> 的微分同胚。由 <span class="tex-math">f\circ\phi=0</span>，有 <span class="tex-math">W\subset f^{-1}(0)</span>。非空开集 <span class="tex-math">W</span> 内含一个非退化闭长方体 <span class="tex-math">Q</span>，其 Jordan 体积严格为正；但 <span class="tex-math">Q\subset f^{-1}(0)</span> 与后者为 Jordan 零测集矛盾。因此对每个 <span class="tex-math">x\in U</span>，<span class="tex-math">\operatorname{rank}\mathrm d\phi(x)&lt;n</span>。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>【16 分】设 <span class="tex-math">D</span> 是 <span class="tex-math">\mathbb R^2</span> 的非空子集，设 <span class="tex-math">\delta&gt;0</span>。请回答如下关于函数 <span class="tex-math">f:D\to\mathbb R</span> 在 <span class="tex-math">P\in D</span> 处的振幅 <span class="tex-math">\omega_f(P)</span> 的两个问题，每问独立评分。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（8 分）设存在 <span class="tex-math">D</span> 中两个收敛到 <span class="tex-math">P</span> 的点列 <span class="tex-math">\{P_n\}</span> 与 <span class="tex-math">\{Q_n\}</span>，使得对于任意 <span class="tex-math">n</span> 成立 <span class="tex-math tex-display">|f(P_n)-f(Q_n)|\ge\delta.</span> 证明：<span class="tex-math">\omega_f(P)\ge\delta</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math tex-display">\Omega(r)=\sup\{|f(X)-f(Y)|:X,Y\in D\cap B(P,r)\},
\qquad \omega_f(P)=\inf_{r&gt;0}\Omega(r).</span> 对每个 <span class="tex-math">r&gt;0</span>，由 <span class="tex-math">P_n,Q_n\to P</span>，当 <span class="tex-math">n</span> 充分大时两点都属于该球，故 <span class="tex-math">\Omega(r)\ge|f(P_n)-f(Q_n)|\ge\delta</span>。对 <span class="tex-math">r&gt;0</span> 取下确界即得 <span class="tex-math">\omega_f(P)\ge\delta</span>，也涵盖振幅无穷的情况。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（8 分）设 <span class="tex-math">\omega_f(P)\ge\delta</span>。证明：存在 <span class="tex-math">D</span> 中两个收敛到 <span class="tex-math">P</span> 的点列 <span class="tex-math">\{P_n\}</span> 与 <span class="tex-math">\{Q_n\}</span>，使得 <span class="tex-math">\liminf_{n\to\infty}|f(P_n)-f(Q_n)|\ge\delta</span>。</p>
<p><strong>【解答】</strong> <strong>原卷手写提示</strong>（写在第 (1) 问下方，以箭头指向本问）： <span class="tex-math tex-display">\begin{gathered}
\omega_f(P,r)\ge\delta\quad(\forall r);\\
n\in\mathbb N,\ \omega_f\Bigl(P,\frac1n\Bigr)\ge\delta
\ \Longrightarrow\ \exists\,P_n,Q_n\in B_{\frac1n}(P),\quad
f(P_n)-f(Q_n)\ge\delta-\frac1n.
\end{gathered}</span></p>
<p><strong>补充解答。</strong>用上问的 <span class="tex-math">\Omega(r)</span> 记号。由 <span class="tex-math">\omega_f(P)\ge\delta</span>，对每个 <span class="tex-math">n</span> 有 <span class="tex-math">\Omega(1/n)\ge\delta</span>。按上确界的定义（即使为 <span class="tex-math">+\infty</span> 也成立），可选 <span class="tex-math">P_n,Q_n\in D\cap B(P,1/n)</span>，使 <span class="tex-math tex-display">|f(P_n)-f(Q_n)|&gt;\delta-\frac1n.</span> 于是 <span class="tex-math">P_n,Q_n\to P</span>，并且 <span class="tex-math">\liminf_{n\to\infty}|f(P_n)-f(Q_n)|\ge\delta</span>。</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>【12 分】设 <span class="tex-math">D=[0,1]\times[0,1]</span>，定义 <span class="tex-math">D</span> 上的函数 <span class="tex-math">f(x,y)</span> 为 <span class="tex-math tex-display">f(x,y)=\begin{cases}1&amp;\text{如果 }x+y\in\mathbb Q;\\0&amp;\text{否则}.\end{cases}</span> 判断 <span class="tex-math">f</span> 是否为 <span class="tex-math">D</span> 上的黎曼可积函数，并说明理由。</p>
<p><strong>【解答】</strong> <span class="tex-math">f</span> 不是 <span class="tex-math">D</span> 上的黎曼可积函数。在任意非退化分割子矩形内固定一个纵坐标，让横坐标遍历其中的一个非空开区间，则 <span class="tex-math">x+y</span> 遍历一个区间，既有有理值又有无理值。因此每个这样的子矩形上 <span class="tex-math">\sup f=1</span>、<span class="tex-math">\inf f=0</span>。任一矩形分割的 Darboux 上和恒为 <span class="tex-math">1</span>、下和恒为 <span class="tex-math">0</span>，故 <span class="tex-math">f</span> 不是黎曼可积函数。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>【18 分】设 <span class="tex-math">C^1</span> 函数 <span class="tex-math">f:\mathbb R^3\to\mathbb R</span> 的像集合包含长度大于零的开区间 <span class="tex-math">(a,b)</span>，并且对于任意 <span class="tex-math">P\in f^{-1}(a,b)</span> 都有 <span class="tex-math tex-display">\nabla f(P)=\left(\frac{\partial f}{\partial x},\frac{\partial f}{\partial y},\frac{\partial f}{\partial z}\right)(P)\ne0.</span> 如下四小问独立评分，解答时可用前面小问结论。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>（5 分）任取 <span class="tex-math">t_0\in(a,b)</span>，任取 <span class="tex-math">P_0=(x_0,y_0,z_0)\in f^{-1}(t_0)</span>，设 <span class="tex-math">\nabla f(P_0)</span> 的第三个分量 <span class="tex-math">\dfrac{\partial f}{\partial z}(P_0)\ne0</span>。证明：存在充分小的正数 <span class="tex-math">\delta</span>，存在 <span class="tex-math">\mathbb R^2</span> 中以 <span class="tex-math">(x_0,y_0)</span> 为心的小开圆盘 <span class="tex-math">V_0</span>，存在 <span class="tex-math">P_0\in\mathbb R^3</span> 的 Jordan 可测开邻域 <span class="tex-math">U_0</span> 以及 <span class="tex-math">C^1</span> 参数变换 <span class="tex-math tex-display">\Phi_0:V_0\times(t_0-\delta,t_0+\delta)\to U_0,\quad(x,y,t)\mapsto(x,y,\varphi_0(x,y,t)),</span> 使得 <span class="tex-math">f(x,y,\varphi_0(x,y,t))=t</span>；并求 <span class="tex-math">\Phi_0</span> 的 Jacobi 行列式。</p>
<p><strong>提示：</strong>若 <span class="tex-math">f(P_0)</span>（原文如此，应为 <span class="tex-math">\nabla f(P_0)</span>）的第一或者第二个分量不等于零，那么成立类似结论。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">G(x,y,z)=(x,y,f(x,y,z))</span>。在 <span class="tex-math">P_0</span> 处 <span class="tex-math">\det DG=f_z\ne0</span>，由逆函数定理存在开邻域间的 <span class="tex-math">C^1</span> 逆。在其像内取闭包仍含于该像的细圆柱 <span class="tex-math">V_0\times(t_0-\delta,t_0+\delta)</span>，使其包含 <span class="tex-math">G(P_0)</span>。记逆在圆柱上的限制为 <span class="tex-math">\Phi_0=(x,y,\varphi_0(x,y,t))</span>，其开像为 <span class="tex-math">U_0</span>。则 <span class="tex-math">f\circ\Phi_0=t</span>， <span class="tex-math tex-display">\det D\Phi_0=\frac{\partial\varphi_0}{\partial t}=\frac1{f_z\circ\Phi_0}.</span> 圆柱闭包紧含于逆图定义域，逆在其邻域局部 Lipschitz；用有限张 Lipschitz 块覆盖分片光滑的圆柱边界，其像为零测集。紧闭包与同胚性给出 <span class="tex-math">\partial U_0=\Phi_0(\partial\text{圆柱})</span>（取上述邻域中的延拓），故 <span class="tex-math">U_0</span> 有界且 Jordan 可测。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>（5 分）设 <span class="tex-math">g</span> 是 <span class="tex-math">U_0</span> 上的有界实值连续函数，用重积分换元公式证明 <span class="tex-math tex-display">\int_{U_0}g\,\mathrm{d}x\mathrm dy\mathrm dz=\int_{t_0-\delta}^{t_0+\delta}\mathrm dt\int_{f^{-1}(t)\cap U_0}\frac g{|\nabla f|}\,\mathrm{d}\sigma_t,</span> 这里 <span class="tex-math">|\cdot|</span> 为欧氏范数，<span class="tex-math">\mathrm d\sigma_t</span> 是二维 <span class="tex-math">C^1</span> 曲面 <span class="tex-math">f^{-1}(t)</span> 上的面积元。</p>
<p><strong>【解答】</strong> 固定 <span class="tex-math">t</span> 的截面是图 <span class="tex-math">z=\varphi_0(x,y,t)</span>。在图上 <span class="tex-math">\varphi_x=-f_x/f_z</span>、<span class="tex-math">\varphi_y=-f_y/f_z</span>，故 <span class="tex-math tex-display">\mathrm d\sigma_t=\sqrt{1+\varphi_x^2+\varphi_y^2}\,\mathrm dx\,\mathrm dy
 =\frac{|\nabla f|}{|f_z|}\,\mathrm dx\,\mathrm dy.</span> 在圆柱中作体积分换元，体积元为 <span class="tex-math">|f_z\circ\Phi_0|^{-1}\mathrm dx\,\mathrm dy\,\mathrm dt</span>。按 <span class="tex-math">t</span> 分层，以上图面积元即给出题中的等式。有界连续被积函数在内部连续；边界零测，故这些积分有定义。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>（3 分）设长度大于零的有界闭区间 <span class="tex-math">[c,d]\subset(a,b)</span>，且 <span class="tex-math">f^{-1}([c,d])</span> 是 <span class="tex-math">\mathbb R^3</span> 中的紧致 Jordan 可测集。证明存在有限个点 <span class="tex-math">P_1,\ldots,P_n\in f^{-1}([c,d])</span>，使得由 (1) 得到的 <span class="tex-math">P_1</span> 的可测开邻域 <span class="tex-math">U_1</span>，<span class="tex-math">\ldots</span>，<span class="tex-math">P_n</span> 的可测开邻域 <span class="tex-math">U_n</span> 构成 <span class="tex-math">f^{-1}([c,d])</span> 的开覆盖。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">K=f^{-1}([c,d])</span>。各点均有至少一个非零偏导，必要时调换坐标，按 (1) 取得可测坐标邻域。它们覆盖紧集 <span class="tex-math">K</span>，取有限子覆盖 <span class="tex-math">U_1,\ldots,U_n</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>（5 分）证明：<span class="tex-math">D_1:=f^{-1}([c,d])\cap U_1</span>，<span class="tex-math">\ldots</span>，<span class="tex-math">D_n:=f^{-1}([c,d])\cap U_n</span> 都是 Jordan 可测集，并且成立余面积公式： <span class="tex-math tex-display">\int_{f^{-1}([c,d])}\mathrm dx\mathrm dy\mathrm dz=\int_c^d\mathrm dt\int_{f^{-1}(t)}\frac{\mathrm d\sigma_t}{|\nabla f|}.</span> <strong>提示：</strong>存在 <span class="tex-math">U_i</span> 上连续紧支集函数 <span class="tex-math">g_i\ge0</span>，使得在 <span class="tex-math">f^{-1}([c,d])</span> 上成立 <span class="tex-math">\sum_{i=1}^n g_i\equiv1</span>。</p>
<p><strong>【解答】</strong> <span class="tex-math">\partial(K\cap U_i)\subseteq\partial K\cup\partial U_i</span>，故每个 <span class="tex-math">D_i=K\cap U_i</span> 有界且边界零测，因而 Jordan 可测。取提示中的 <span class="tex-math">g_i</span>，各自延零到 <span class="tex-math">U_i</span> 外。在各坐标柱中把 (2) 的积分限制到 <span class="tex-math">c\le t\le d</span>，得 <span class="tex-math tex-display">\int_{D_i}g_i\,\mathrm dx\,\mathrm dy\,\mathrm dz=
 \int_c^d\!\mathrm dt\int_{f^{-1}(t)\cap U_i}\frac{g_i}{|\nabla f|}\,\mathrm d\sigma_t .</span> 截取后的端面为曲面零体积；离开该柱的 <span class="tex-math">t</span> 取空截面。最后对有限个 <span class="tex-math">i</span> 求和，<span class="tex-math">\sum_i g_i=1</span> 在 <span class="tex-math">K</span> 以及每个相应水平集上成立，因而得到所求的余面积公式。</p>
</dd>
</dl>
</dd>
</dl>
</div>
