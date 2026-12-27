---
pageClass: material-page
title: "量子力学学习笔记导读与习题索引"
---

# 量子力学学习笔记导读与习题索引

<div class="exam-links">

[全部资料](/materials/) · [量子物理（信计）](/physics/quantum-physics/) · [下载 PDF（177 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/materials/physics-review/pdf/quantum-mechanics-reading-guide.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/materials/physics-review/quantum-mechanics-reading-guide.tex)

</div>

> **导读**　按学习目标定位波函数、角动量、对称性、微扰和全同粒子，附七章 79 个习题编号的页码与缺项说明。 据阿笠博士 2025 年 5 月 6 日版量子力学个人笔记独立撰写导读。页码按原笔记，节选主题，未转载全书或配图。

<div class="exam-body" v-pre>
<p>原笔记由阿笠博士署名，封面日期为 2025 年 5 月 6 日，全书 337 页。本篇按原笔记的印刷页码提供阅读路线、独立推算的例子和练习定位。正文选读到第 16 章的基础概念，末尾另列第 18 章的习题索引。原书的插图和逐题长解未收录。</p>
<p><strong>查页规则</strong>正文第 1 章是薛定谔方程，但答案区“第一章”从几何光学开始。下文用“练习三 11”指第 18.3 节的第 11 题。章节交接常在同一页中部，索引给出题目开始的位置。</p>
</div>

## 一、按目标选择阅读路线

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>第一次学习量子力学</strong>先从第 9 页认识概率幅和演化方程，回到第 20 页练习位置与动量的变换，再读第 24、26、31、40 页的算子、伴随、特征态与期望值。用练习三 4、5、11、12 检查是否会归一化、换表象和作定态展开。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>从氢谱到精细结构</strong>从练习二 1 至 6 确定能量尺度，读第 48、62、70、76 页的角动量、自旋、张量和耦合，再到第 203 至 222 页学习微扰与光谱。练习四 5、12 和练习五 8、9、11 可用来区分能量差、选择定则与磁场分裂。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>从单粒子到复合体系</strong>温习第 70 至 92 页的张量积与耦合基，随后读第 223、226、229 页的全同粒子、统计与纠缠。练习五 12、13 连接两种基，练习六 1、2 检验内积与密度算符，练习七 2 检验双粒子关联。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>想理解几何和相对论部分</strong>第 6 至 8 页为绪言及光滑函数。第 93 至 146 页依次引入向量场、微分形式和哈密顿系统。若已熟悉梯度、散度、旋度及泊松括号，可先读第 147 页矩阵指数、第 150 页李代数，再从第 162 页的狄拉克方程追溯所需的数学概念。</p>
</dd>
</dl>
</div>

## 二、波函数、算子与时间演化（正文第 1 至 3 章）

### 从概率幅到可观测量

<div class="exam-body" v-pre>
<p>对归一化波函数 <span class="tex-math">\psi</span>，区域 <span class="tex-math">\Omega</span> 内的概率是 <span class="tex-math">\int_\Omega|\psi|^2\,\mathrm{d}^3r</span>。若 <span class="tex-math">\psi</span> 尚未归一化，应再除以全空间积分。无自旋粒子在实标势中满足 <span class="tex-math tex-display">\mathrm{i}\hbar\,\partial_t\psi=\hat H\psi,\qquad
\hat H=-\frac{\hbar^2}{2m}\nabla^2+V,\qquad
\bm j=\frac{\hbar}{m}\operatorname{Im}(\psi^*\nabla\psi).</span> 方程乘 <span class="tex-math">\psi^*</span>，减去其复共轭，得 <span class="tex-math">\partial_t|\psi|^2+\nabla\cdot\bm j=0</span>。若边界没有净概率流，归一化随时间保持。</p>
<p>第 26 页的伴随由 <span class="tex-math">\langle f|Ag\rangle=\langle A^\dagger f|g\rangle</span> 确定。对微分算子要同时说明定义域和边界条件。例如对 <span class="tex-math">-{\mathrm{i}}\hbar\partial_x</span> 作分部积分会产生 <span class="tex-math">-\mathrm{i}\hbar[f^*g]_{a}^{b}</span>。只看微分表达式不能判断算子是否自伴。</p>
</div>

### 傅里叶变换中的尺度

<div class="exam-body" v-pre>
<p>第 20 页采用对称归一化的数学傅里叶变换。改用物理动量 <span class="tex-math">p=\hbar k</span> 作自变量时，一维情形为 <span class="tex-math tex-display">\phi(p)=\frac1{\sqrt{2\pi\hbar}}\int_{\mathbb R}\psi(x)\mathrm{e}^{-\mathrm{i}px/\hbar}\,\mathrm{d}x,\qquad
\int|\phi(p)|^2\,\mathrm{d}p=\int|\psi(x)|^2\,\mathrm{d}x.</span> 例如练习三 4 给出 <span class="tex-math">\psi(x)=\mathrm{e}^{-|x|}</span>。以长度单位为 1，<span class="tex-math">2\int_0^\infty\mathrm{e}^{-2x}\,\mathrm{d}x=1</span>。拆成两个半轴积分得 <span class="tex-math tex-display">\phi(p)=\frac{2}{\sqrt{2\pi\hbar}\,[1+(p/\hbar)^2]}.</span> 这里实偶波函数变成实偶函数，动量期望为零。对练习三 6 的矩形波函数，动量幅仅按 <span class="tex-math">1/p</span> 振荡衰减，故 <span class="tex-math">\langle p^2\rangle</span> 发散，使用不确定关系前需检查二阶矩是否存在。</p>
</div>

### 测量与定态展开

<div class="exam-body" v-pre>
<p>在归一正交的离散能量基下，若哈密顿量不显含时间， <span class="tex-math tex-display">|\psi(t)\rangle=\sum_n c_n\mathrm{e}^{-\mathrm{i}E_nt/\hbar}|n\rangle,\qquad
c_n=\langle n|\psi(0)\rangle,\qquad
\langle A\rangle_t=\sum_{m,n}c_m^*c_n\mathrm{e}^{\mathrm{i}(E_m-E_n)t/\hbar} A_{mn}.</span> 能量简并时把该能量子空间中各基矢的概率相加。非对角项说明，能量概率不随时间改变时，位置期望仍可振荡。一般有 <span class="tex-math tex-display">(\Delta A)^2=\langle A^2\rangle-\langle A\rangle^2,\qquad
\Delta A\Delta B\ge \tfrac12|\langle[A,B]\rangle| .</span> <span class="tex-math">\Delta A</span> 表示标准差。由 <span class="tex-math">[x,p_x]=\mathrm{i}\hbar</span> 得 <span class="tex-math">\Delta x\Delta p_x\ge\hbar/2</span>。</p>
<p><strong>例</strong>在 <span class="tex-math">0&lt;x&lt;a</span> 的无限深势阱内，<span class="tex-math">\psi_n=\sqrt{2/a}\sin(n\pi x/a)</span>，<span class="tex-math">E_n=n^2\pi^2\hbar^2/(2ma^2)</span>。若起始态为 <span class="tex-math">(\psi_1+\psi_2)/\sqrt2</span>，则 <span class="tex-math tex-display">|\psi(x,t)|^2=\tfrac12(\psi_1^2+\psi_2^2)+
\psi_1\psi_2\cos[(E_2-E_1)t/\hbar].</span> 交叉项在全阱积分为零。在半阱 <span class="tex-math">0&lt;x&lt;a/2</span> 内该积分为 <span class="tex-math">4/(3\pi)</span> 乘以余弦因子，故粒子在左半阱的概率随时间振荡。</p>
</div>

## 三、角动量、自旋与张量积（正文第 4 至 7 章）

<div class="exam-body" v-pre>
<p>第 48 页从 <span class="tex-math">\bm L=\bm r\times\bm p</span> 开始。角动量分量满足 <span class="tex-math">[J_x,J_y]=\mathrm{i}\hbar J_z</span> 及循环关系，而 <span class="tex-math">[J^2,J_z]=0</span>。于是可取共同本征态 <span class="tex-math">|j,m\rangle</span>，用 <span class="tex-math tex-display">J_z|j,m\rangle=\hbar m|j,m\rangle,\qquad
J_\pm|j,m\rangle=\hbar\sqrt{j(j+1)-m(m\pm1)}\,|j,m\pm1\rangle</span> 在 <span class="tex-math">m=-j,\ldots,j</span> 之间移动。轨道量子数 <span class="tex-math">l</span> 取非负整数，电子自旋则为 <span class="tex-math">s=1/2</span>。</p>
<p>第 62、67 页把自旋同磁性联系起来。在 <span class="tex-math">S_z</span> 基中，<span class="tex-math">S_i=\hbar\sigma_i/2</span>， <span class="tex-math tex-display">\sigma_x=\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix},\qquad
\sigma_y=\begin{pmatrix}0&amp;-\mathrm{i}\\\mathrm{i}&amp;0\end{pmatrix},\qquad
\sigma_z=\begin{pmatrix}1&amp;0\\0&amp;-1\end{pmatrix}.</span> 若粒子处于 <span class="tex-math">|\uparrow_z\rangle</span>，测量 <span class="tex-math">S_x</span> 的结果为 <span class="tex-math">\pm\hbar/2</span>，概率各半。电子磁矩与自旋方向相反，能量用 <span class="tex-math">-\bm\mu\cdot\bm B</span> 计算。</p>
<p>第 70 页引入张量，第 76 页用张量积表示复合体系。分别作用于两个因子的算子 <span class="tex-math">A\otimes I</span> 和 <span class="tex-math">I\otimes B</span> 彼此对易。耦合角动量时 <span class="tex-math tex-display">\bm J=\bm L+\bm S,\qquad |l-s|\le j\le l+s,\qquad
\bm L\cdot\bm S=\tfrac12(J^2-L^2-S^2).</span> <span class="tex-math">j</span> 每次增加 1。练习五 8 取 <span class="tex-math">l=2,s=1</span>，<span class="tex-math">j=1,2,3</span> 分别对应点积 <span class="tex-math">-3\hbar^2,-\hbar^2,2\hbar^2</span>。检查维数 <span class="tex-math">3+5+7=5\times3</span> 可防止漏项。</p>
<p><strong>核对练习五 15</strong>第 333 页题面写的是氦的 <span class="tex-math">2s,3p</span>，随后解答按 <span class="tex-math">3d</span> 计算。若按题面，<span class="tex-math">l_1=0,l_2=1</span>，只能有 <span class="tex-math">L=1</span>，允许的能级为 <span class="tex-math">^1P_1</span> 与 <span class="tex-math">^3P_{0,1,2}</span>。若改成 <span class="tex-math">2s,3d</span>，才会得到 <span class="tex-math">^1D_2</span> 与 <span class="tex-math">^3D_{1,2,3}</span>。</p>
</div>

## 四、数学拓展与相对论（正文第 8 至 12 章）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><strong>第 93、98 页</strong>向量场和张量场描述随位置变化的对象。可先用速度场 <span class="tex-math">\bm v</span> 作例子，计算沿流线的导数 <span class="tex-math">\mathrm df/\mathrm dt=\partial_tf+\bm v\cdot\nabla f</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>第 100、109、115、127 页</strong>依次为微分形式、流形、积分和闭形式与恰当形式。斯托克斯公式 <span class="tex-math">\int_M\mathrm d\omega=\int_{\partial M}\omega</span> 把局部导数与边界积分相连。由 <span class="tex-math">\mathrm d^2=0</span> 知恰当形式必闭，反向判断还要看定义域。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>第 130、134、137 页</strong>哈密顿力学、哈密顿系统和诺特定理。由 <span class="tex-math">\dot q_i=\partial H/\partial p_i</span>、<span class="tex-math">\dot p_i=-\partial H/\partial q_i</span>，若 <span class="tex-math">H</span> 不显含 <span class="tex-math">q_i</span>，则 <span class="tex-math">p_i</span> 守恒。量子情形可对照 <span class="tex-math">\mathrm d\langle A\rangle/\mathrm dt=\langle\partial_t A\rangle+\mathrm{i}\langle[H,A]\rangle/\hbar</span>。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>第 147、150 页</strong>矩阵指数与李代数。自伴生成元的指数 <span class="tex-math">\exp(-\mathrm{i}\theta J_z/\hbar)</span> 给出旋转，<span class="tex-math">\exp(-\mathrm{i}tH/\hbar)</span> 给出定常哈密顿量的时间演化。拆分指数之前先查两个生成元是否对易。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><strong>第 162 至 202 页</strong>从狄拉克方程进入相对论波动方程。第 164、167、173 页讨论约定、洛伦兹变换与对称性，第 179、187 页转入电磁学和场中的电子，第 194、196 页讨论电荷共轭和欧拉–拉格朗日方程。可先验证自由粒子哈密顿量 <span class="tex-math tex-display">H=c\sum_i\alpha_i p_i+\beta mc^2</span> 在 <span class="tex-math">\{\alpha_i,\alpha_j\}=2\delta_{ij}I</span>、<span class="tex-math">\{\alpha_i,\beta\}=0</span>、<span class="tex-math">\beta^2=I</span> 下满足 <span class="tex-math">H^2=(c^2\bm p^2+m^2c^4)I</span>。这一步说明为什么引入矩阵可以将动量的二次关系改写为一阶方程。</p>
</dd>
</dl>
</div>

## 五、微扰、全同粒子和纠缠（正文第 13 至 16 章选读）

### 第 203 至 222 页　能量修正和跃迁

<div class="exam-body" v-pre>
<p>写 <span class="tex-math">H=H_0+\lambda V</span>。若未扰动能级非简并且与邻近能级充分分离，一阶结果为 <span class="tex-math tex-display">E_n=E_n^{(0)}+\lambda V_{nn}+O(\lambda^2),\qquad
|n\rangle=|n^{(0)}\rangle+
\lambda\sum_{m\ne n}\frac{V_{mn}}{E_n^{(0)}-E_m^{(0)}}|m^{(0)}\rangle+O(\lambda^2).</span> 存在简并时，应先将 <span class="tex-math">V</span> 限制在简并子空间内对角化。第 205、206 页分别讨论相对论修正和自旋轨道修正。后者依赖 <span class="tex-math">\bm L\cdot\bm S</span>，故耦合基比直积基方便。第 213 页讨论塞曼效应。弱磁场、良好 <span class="tex-math">LS</span> 耦合下，一阶能移为 <span class="tex-math">g_J\mu_{\rm B}Bm_J</span>。</p>
<p>第 216 页的含时微扰可以用一个积分记住。初态 <span class="tex-math">i</span> 到 <span class="tex-math">f\ne i</span> 的一阶振幅为 <span class="tex-math tex-display">c_f^{(1)}(t)=-\frac{\mathrm{i}}{\hbar}
\int_0^t\langle f|V(t')|i\rangle
\mathrm{e}^{\mathrm{i}(E_f-E_i)t'/\hbar}\,\mathrm{d}t'.</span> 第 220 页的原子光谱要同时看频率和矩阵元。两能级相差 <span class="tex-math">h\nu</span> 只给出可能的频率。以练习四 12 的氢原子 <span class="tex-math">3s</span> 为例，若忽略自旋并限定单光子电偶极跃迁，<span class="tex-math">\Delta l=\pm1</span>，应保留 <span class="tex-math">3s\to2p</span> 三个磁子能级的分支。<span class="tex-math">3s\to2s</span> 和 <span class="tex-math">3s\to1s</span> 虽有能量差，电偶极矩阵元为零。</p>
</div>

### 第 223 至 236 页　交换与纠缠

<div class="exam-body" v-pre>
<p>两个全同粒子在交换全部自由度后满足 <span class="tex-math">P_{12}|\psi\rangle=\pm|\psi\rangle</span>，玻色子取正，费米子取负。两个电子若占据同一空间轨道，自旋部分须反对称，为 <span class="tex-math tex-display">|S=0,m=0\rangle
=\frac{|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle}{\sqrt2}.</span> 第 226 页讨论量子统计。理想气体热平衡时，单粒子能级的平均占据数为 <span class="tex-math">\bar n=[\exp((E-\mu)/(k_{\rm B}T))\pm1]^{-1}</span>，这里费米子取加号、玻色子取减号，<span class="tex-math">\mu</span> 为化学势。</p>
<p>第 229 页转入纠缠。检验纯态能否分解成两个单粒子态，可以对第二个子系统求偏迹。练习七 2 的态 <span class="tex-math tex-display">|\Phi^+\rangle=\frac{|00\rangle+|11\rangle}{\sqrt2}</span> 具有约化密度矩阵 <span class="tex-math">\rho_1=I/2</span>，所以单独测任一粒子沿三个坐标轴的自旋均值都为零。两体关联却有 <span class="tex-math">\langle\sigma_x\otimes\sigma_x\rangle=1</span>、 <span class="tex-math">\langle\sigma_y\otimes\sigma_y\rangle=-1</span>、 <span class="tex-math">\langle\sigma_z\otimes\sigma_z\rangle=1</span>。 第二式的负号来自 <span class="tex-math">\sigma_y|0\rangle=\mathrm{i}|1\rangle</span>。</p>
</div>

### 第 237 至 250 页　量子态的基本操作

<div class="exam-body" v-pre>
<p>从第 237 页的量子比特与复合系统读起。第 246 页的不可克隆定理可从内积保持理解。若同一个酉操作能精确复制任意两个给定态，则它们的内积 <span class="tex-math">z</span> 满足 <span class="tex-math">z=z^2</span>，故不可能普遍复制互不正交的未知态。第 247 页的隐形传态还需要共享纠缠和经典通信，接收端的操作取决于测量结果。本导读的第 16 章选读到此为止。</p>
</div>

## 六、课后习题答案索引（正文第 18 章）

<div class="exam-body" v-pre>
<p>以下按第 18 章自己的七组题号排列。括号内数字是原笔记页码，连写的题号依次对应列出的页码。全章共出现 79 个题号，部分仅有编号或转引。此处列出检索位置，未逐题核定原答案。</p>
</div>

### 练习一　光学与辐射（第 260 至 293 页）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>第 1 至 3 题（260、262、265）分别为折射率梯度、共轴薄透镜与玻璃球。第 4 题（266）仅见编号。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第 5、6 题（均 266）为平面波与反射。第 7 至 9 题（267、268、269）涉及相干性、双缝加薄片和三声源叠加。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第 10 至 13 题（270、271、272、273）依次为劈尖、牛顿环、薄膜和单缝衍射。第 14 题（274）仅见编号。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第 15 至 19 题（274、277、279、279、281）分别为双星分辨、光栅、氢氘双线、偏振片组和布儒斯特角。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第 20 至 23 题（287、289、289、289）处理黑体谱、积分辐射、维恩位移及空腔光子数。第 24、25 题（291、292）为光电效应与康普顿散射。</p>
</dd>
</dl>
</div>

### 练习二　类氢原子及反冲（第 293 至 298 页）

<div class="exam-body" v-pre>
<p>第 1、2 题（293、294）由核电荷数求跃迁能量、由线系反查参数。第 3、4 题（295、296）涉及碰撞激发与莱曼系。第 5 题（296）为含 <span class="tex-math">\mu^-</span> 的束缚体系，需用约化质量。第 6 题（298）需同时满足能量与动量守恒，比较计入反冲前后的光子波长。</p>
</div>

### 练习三　波函数和一维势（第 298 至 316 页）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>第 1、2 题（均 298）为德布罗意波长与显微镜分辨率。第 3 至 6 题（299、299、299、301）依次为概率密度、指数函数、高斯波包及矩形波函数。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第 7 至 9 题（302、302、303）为受限粒子的尺度估计、归一化保持和实势下的实虚部分解。第 10 题（303）只转引正文定理 1.12。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第 11、12 题（303、307）取中心在原点的无限深势阱。第 13、14 题（308、311）改取 <span class="tex-math">(0,a)</span> 区间。比较两组题时先平移坐标，再检查初态和演化。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第 15 至 17 题（313、314、315）分别为阶梯势、半谐振子和二维各向异性振子的简并度。第 17 题的两方向频率比为 <span class="tex-math">2:1</span>，将能量条件化为非负整数方程来计数。</p>
</dd>
</dl>
</div>

### 练习四　氢原子与角动量（第 316 至 323 页）

<div class="exam-body" v-pre>
<p>第 1 至 4 题（316、316、317、317）为氢原子量子数、基态分布、不确定度和经典禁区概率。第 5、6 题（均 318）为自发跃迁、叠加态演化。第 7 至 11 题（319、320、321、321、321）涉及角动量本征态、对易关系、任意方向投影、投影取值及动能算符。第 12 题（322）为外磁场中的能级与跃迁。</p>
</div>

### 练习五　自旋和耦合（第 323 至 334 页）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>第 1 至 5 题（323、324、324、325、326）为对易和反对易、投影、泡利矩阵、<span class="tex-math">\mathrm{SU}(2)</span> 与矩阵指数。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第 6 至 11 题（327、328、328、329、329、330）涉及自旋态、角动量点积、朗德因子、轨道磁场和精细结构。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>第 12、13 题（均 331）为两个自旋的耦合测量及交换算符。第 14 题（333）原作者明确略过。第 15 题（333）为氦原子的角动量耦合，题解与题面所用轨道不同，见上文第三节。</p>
</dd>
</dl>
</div>

### 练习六、七　密度算符与双粒子关联（第 334 至 337 页）

<div class="exam-body" v-pre>
<p>练习六第 1、2 题（均 334）分别求纯态保真度 <span class="tex-math">|\langle\psi|\phi\rangle|^2</span> 并证明 <span class="tex-math">\mathrm{i}\hbar\dot\rho=[H,\rho]</span>。练习七第 1 题（335）将双量子比特线路写成矩阵，第 2 题（336）求纠缠态的三个泡利关联量，计算延续到第 337 页。</p>
</div>
