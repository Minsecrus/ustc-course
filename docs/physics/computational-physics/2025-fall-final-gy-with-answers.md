---
title: "2025 年秋季学期计算物理（B）期末试卷（高阳班）（回忆版）及参考解答"
---

# 2025 年秋季学期计算物理（B）期末试卷（高阳班）（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2025-fall-final-gy) / [答案](/physics/computational-physics/2025-fall-final-gy-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2025-fall-final-gy-with-answers.pdf) · [⬇️ 下载 PDF（140 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2025-fall-final-gy-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2025-fall-final-gy/2025-fall-final-gy.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2025-fall-final-gy.pdf) · [🗂️ 原合集（第 29-33 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

<div class="exam-body" v-pre>
<p>注：本卷题面由 AI（Gemini 3）根据评课社区回忆内容结合课程生成，并非真题原文；参考解答取自评课社区回忆整理的解答集，按其回忆题面作答（部分题目据此给出了具体数据）。</p>
</div>

## 一、蒙特卡洛抽样

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑宽度为 <span class="tex-math">L=1</span> 的一维无限深方势阱（<span class="tex-math">0\leqslant x\leqslant 1</span>）. 系统处于混合态，其中有 <span class="tex-math">0.8</span> 的概率位于基态 <span class="tex-math">\psi_1(x)</span>，有 <span class="tex-math">0.2</span> 的概率位于第一激发态 <span class="tex-math">\psi_2(x)</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>写出该混合态的位置概率密度函数 <span class="tex-math">P(x)</span>.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>阐述如何利用<strong>舍选法（Rejection Method）</strong>对该系统的位置 <span class="tex-math">x</span> 进行抽样（需给出具体的比较函数和步骤）.</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>说明如何基于生成的随机样本点，获得观测量 <span class="tex-math">F(x)=x^2</span> 的期望值.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 无限深方势阱取区间 <span class="tex-math">0&lt;x&lt;1</span>，本征态可写为 <span class="tex-math">\psi_n(x)=\sqrt{2}\sin(n\pi x)</span>。题设位置分布为混合分布 <span class="tex-math tex-display">p(x)=0.8|\psi_1(x)|^2+0.2|\psi_2(x)|^2=1.6\sin^2(\pi x)+0.4\sin^2(2\pi x).</span> 按加分布抽样时，先产生 <span class="tex-math">\xi\sim U(0,1)</span>：若 <span class="tex-math">\xi&lt;0.8</span>，选择基态分布 <span class="tex-math">p_1(x)=2\sin^2(\pi x)</span>；否则选择第一激发态分布 <span class="tex-math">p_2(x)=2\sin^2(2\pi x)</span>。对给定的 <span class="tex-math">p_n(x)</span>，可用舍选法抽样：取 <span class="tex-math">x\sim U(0,1),\ u\sim U(0,2)</span>，若 <span class="tex-math">u\le 2\sin^2(n\pi x)</span> 则接受，否则重抽。得到样本 <span class="tex-math">x_k</span> 后，观测量 <span class="tex-math tex-display">\langle F\rangle=\langle x^2\rangle\approx\frac{1}{N}\sum_{k=1}^{N}x_k^2.</span> 解析校验为 <span class="tex-math tex-display">\langle x^2\rangle_n=\int_0^1 2x^2\sin^2(n\pi x)\,dx=\frac{1}{3}-\frac{1}{2n^2\pi^2},</span> 因此混合态下 <span class="tex-math tex-display">\langle x^2\rangle=0.8\Bigl(\frac{1}{3}-\frac{1}{2\pi^2}\Bigr)+0.2\Bigl(\frac{1}{3}-\frac{1}{8\pi^2}\Bigr)=\frac{1}{3}-\frac{17}{40\pi^2}.</span></p>
</dd>
</dl>
</div>

## 二、随机游走与线性方程组

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>2.</span></dt>
<dd>
<p>设 <span class="tex-math">M</span> 为 <span class="tex-math">100</span> 阶三对角方阵，其主对角元为 <span class="tex-math">1-a</span>，次对角元均为 <span class="tex-math">-b</span>. 已知参数满足 <span class="tex-math">a+2b=1</span> <span class="tex-math">(a,b&gt;0)</span>.</p>
<p>请设计一个基于<strong>随机游走（Random Walk）</strong>的算法，求解线性方程组 <span class="tex-math">MX=Y</span>. 请明确定义随机游走的转移概率、边界处理以及解的统计估算方法.</p>
<p><strong>【解答】</strong> 将方程写成随机游走适用的形式。第 <span class="tex-math">i</span> 行为 <span class="tex-math">(1-a)X_i-bX_{i-1}-bX_{i+1}=Y_i</span>。因为 <span class="tex-math">a+2b=1</span>，有 <span class="tex-math">1-a=2b</span>，于是内点满足 <span class="tex-math tex-display">X_i=\frac{1}{2}X_{i-1}+\frac{1}{2}X_{i+1}+\frac{Y_i}{1-a}.</span> 记 <span class="tex-math">g_i=\dfrac{Y_i}{1-a}</span>，则 <span class="tex-math">X_i</span> 等于从 <span class="tex-math">i</span> 出发的对称随机游走沿途源项 <span class="tex-math">g</span> 的期望累积。具体算法为：从待求分量 <span class="tex-math">i</span> 出发，令粒子每步以概率 <span class="tex-math">1/2</span> 向 <span class="tex-math">i-1</span> 走、以概率 <span class="tex-math">1/2</span> 向 <span class="tex-math">i+1</span> 走；走到 <span class="tex-math">0</span> 或 <span class="tex-math">101</span> 时吸收，对应边界贡献取 <span class="tex-math">0</span>。每条路径记录 <span class="tex-math tex-display">W=\sum_{k=0}^{\tau-1}g_{S_k},</span> 其中 <span class="tex-math">S_k</span> 为第 <span class="tex-math">k</span> 步所在位置，<span class="tex-math">\tau</span> 为吸收时刻。重复 <span class="tex-math">N</span> 条路径后 <span class="tex-math tex-display">X_i\approx\frac{1}{N}\sum_{\ell=1}^{N}W_\ell.</span> 对所有 <span class="tex-math">i=1,\dots,100</span> 分别估计即可得到向量 <span class="tex-math">X</span>。</p>
</dd>
</dl>
</div>

## 三、有限差分法

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>在极坐标系 <span class="tex-math">(r,\theta)</span> 下，考虑定义在圆环区域上的 Laplace 方程： <span class="tex-math tex-display">\nabla^2u=\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial u}{\partial r}\right)+\frac{1}{r^2}\frac{\partial^2u}{\partial\theta^2}=0</span> 请给出该方程的有限差分离散格式（中心差分），并说明边界条件的处理方式.</p>
<p><strong>【解答】</strong> 参考解答依据的回忆题面为：区域为圆环 <span class="tex-math">0.2&lt;r&lt;1</span>，内部节点为 <span class="tex-math">r=0.6,\ \theta=0,\dfrac{2\pi}{3},\dfrac{4\pi}{3}</span>，边界条件为 <span class="tex-math">\phi(0.2,\theta)=0.2\sin\theta,\ \phi(1,\theta)=\sin\theta</span>。</p>
<p>极坐标 Laplace 方程为 <span class="tex-math tex-display">\frac{\partial^2\phi}{\partial r^2}+\frac{1}{r}\frac{\partial\phi}{\partial r}+\frac{1}{r^2}\frac{\partial^2\phi}{\partial\theta^2}=0.</span> 在 <span class="tex-math">r=0.6</span> 上取 <span class="tex-math">\Delta r=0.4,\ \Delta\theta=2\pi/3</span>，中心差分给出 <span class="tex-math tex-display">\frac{\phi_j^+-2\phi_j+\phi_j^-}{\Delta r^2}+\frac{1}{r}\,\frac{\phi_j^+-\phi_j^-}{2\Delta r}+\frac{1}{r^2}\,\frac{\phi_{j+1}-2\phi_j+\phi_{j-1}}{\Delta\theta^2}=0,</span> 其中角向按周期边界处理，<span class="tex-math">\phi_j^-=0.2\sin\theta_j,\ \phi_j^+=\sin\theta_j</span>。由于边界条件均正比于 <span class="tex-math">\sin\theta</span>，设内点 <span class="tex-math">\phi(0.6,\theta_j)=K\sin\theta_j</span>。对三点角网格有 <span class="tex-math">\phi_{j+1}-2\phi_j+\phi_{j-1}=-3K\sin\theta_j</span>。代入差分方程得 <span class="tex-math tex-display">K=\frac{1.2/\Delta r^2+0.8/(2r\Delta r)}{2/\Delta r^2+3/(r^2\Delta\theta^2)}\approx 0.636584.</span> 因此三个内点近似为 <span class="tex-math tex-display">\phi(0.6,0)=0,\qquad \phi\Bigl(0.6,\frac{2\pi}{3}\Bigr)\approx 0.551298,\qquad \phi\Bigl(0.6,\frac{4\pi}{3}\Bigr)\approx -0.551298.</span></p>
</dd>
</dl>
</div>

## 四、线性代数迭代法

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>4.</span></dt>
<dd>
<p>考虑一个三阶线性方程组 <span class="tex-math">Ax=b</span>（注：此处回忆版未给出具体数值，考试时请代入试卷给定的具体矩阵 <span class="tex-math">A</span> 和向量 <span class="tex-math">b</span>）.</p>
<p>要求使用 <strong>Gauss-Seidel 迭代法</strong>，给定初值 <span class="tex-math">x^{(0)}</span>，请手动计算前两步迭代结果 <span class="tex-math">x^{(1)}</span> 和 <span class="tex-math">x^{(2)}</span>.</p>
<p><strong>【解答】</strong> 参考解答依据的回忆题面给出 <span class="tex-math tex-display">A=\begin{pmatrix}4&amp;-1&amp;0\\-1&amp;4&amp;-1\\0&amp;-1&amp;3\end{pmatrix},\qquad
b=\begin{pmatrix}15\\10\\10\end{pmatrix},\qquad
x^{(0)}=\begin{pmatrix}0\\0\\0\end{pmatrix}.</span> 对线性方程组 <span class="tex-math">Ax=b</span>，Gauss–Seidel 迭代格式为 <span class="tex-math tex-display">x_i^{(k+1)}=\frac{1}{a_{ii}}\Bigl(b_i-\sum_{j&lt;i}a_{ij}x_j^{(k+1)}-\sum_{j&gt;i}a_{ij}x_j^{(k)}\Bigr).</span> 第一次迭代由 <span class="tex-math">x^{(0)}=(0,0,0)^T</span> 得 <span class="tex-math tex-display">x_1^{(1)}=\frac{15}{4}=3.75,\qquad x_2^{(1)}=\frac{10+x_1^{(1)}}{4}=3.4375,\qquad x_3^{(1)}=\frac{10+x_2^{(1)}}{3}\approx 4.479167.</span> 第二次迭代为 <span class="tex-math tex-display">x_1^{(2)}=\frac{15+x_2^{(1)}}{4}=4.609375,\quad x_2^{(2)}=\frac{10+x_1^{(2)}+x_3^{(1)}}{4}\approx 4.772135,\quad x_3^{(2)}=\frac{10+x_2^{(2)}}{3}\approx 4.924045.</span> 所以两次迭代后 <span class="tex-math">x^{(2)}\approx(4.609375,4.772135,4.924045)^T</span>。</p>
</dd>
</dl>
</div>

## 五、网格剖分

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>5.</span></dt>
<dd>
<p>给定平面上的点集，包含单位圆边界上的 <span class="tex-math">8</span> 个点： <span class="tex-math tex-display">P_n=\left(\cos\frac{n\pi}{4},\sin\frac{n\pi}{4}\right),\quad n=0,1,\cdots,7</span> 以及圆内部的 <span class="tex-math">2</span> 个点：<span class="tex-math">Q_1=(0.1,0)</span>，<span class="tex-math">Q_2=(-0.1,0)</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>请画出或描述一种合适的 <strong>Delaunay 三角剖分</strong>方案.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>阐述在计算机程序中应如何设计数据结构来有效地存储此剖分（包括节点信息、单元连接关系等）.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 记边界点 <span class="tex-math">P_n=\left(\cos\dfrac{n\pi}{4},\sin\dfrac{n\pi}{4}\right),\ n=0,\dots,7</span>，内点 <span class="tex-math">Q_-=(-0.1,0)</span>、<span class="tex-math">Q_+=(0.1,0)</span>。一种合适剖分为 <span class="tex-math tex-display">\begin{gather*}
(Q_+,P_0,P_1),\ (Q_+,P_1,P_2),\ (Q_+,P_2,Q_-),\ (Q_-,P_2,P_3),\ (Q_-,P_3,P_4),\\
(Q_-,P_4,P_5),\ (Q_-,P_5,P_6),\ (Q_-,P_6,Q_+),\ (Q_+,P_6,P_7),\ (Q_+,P_7,P_0).
\end{gather*}</span> 这 <span class="tex-math">10</span> 个三角形覆盖圆内多边形近似区域，且不交叉。计算机中可用三类表存储：节点坐标表 <span class="tex-math">\mathrm{coord}[i]=(x_i,y_i)</span>，单元连接表 <span class="tex-math">\mathrm{elem}[e]=(i_e,j_e,k_e)</span>，以及边界边表 <span class="tex-math">\mathrm{bdryEdge}=(P_0P_1,P_1P_2,\dots,P_7P_0)</span>。若需要快速查邻接关系，可再由单元连接表生成“边到单元”的哈希表或每个单元的邻居表。</p>
</dd>
</dl>
</div>

## 六、一维有限元

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>6.</span></dt>
<dd>
<p>考虑定义在区间 <span class="tex-math">[0,1]</span> 上的边值问题： <span class="tex-math tex-display">y''+\pi^2y=0</span> 边界条件为：<span class="tex-math">y(0)=1/2</span>、<span class="tex-math">y(1)+0.2y'(1)=-0.67</span>.</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给出该微分方程对应的泛函 <span class="tex-math">J[y]</span>，并证明该泛函取极值的条件即为原微分方程成立（需包含自然边界条件的推导）.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>选取节点 <span class="tex-math">x_i\in\{0,0.2,0.5,1\}</span> 进行离散，请列出求解该问题的有限元线性方程组（刚度矩阵和载荷向量的形式，不必算出最终数值解）.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 取泛函 <span class="tex-math tex-display">I[y]=\int_0^1\Bigl[\frac{1}{2}(y')^2-\frac{\pi^2}{2}y^2\Bigr]dx+\frac{5}{2}y(1)^2+\frac{67}{20}y(1),</span> 并将 <span class="tex-math">y(0)=1/2</span> 作为本质边界条件。对任意满足 <span class="tex-math">\delta y(0)=0</span> 的变分，有 <span class="tex-math tex-display">\delta I=-\int_0^1(y''+\pi^2y)\delta y\,dx+\Bigl[y'(1)+5y(1)+\frac{67}{20}\Bigr]\delta y(1).</span> 因而极值条件给出 <span class="tex-math tex-display">y''+\pi^2y=0,\qquad y'(1)+5y(1)+\frac{67}{20}=0,</span> 后者等价于 <span class="tex-math">y(1)+0.2y'(1)=-0.67</span>。</p>
<p>对节点 <span class="tex-math">0,0.2,0.5,1</span> 采用分片线性基函数。元素 <span class="tex-math">[x_i,x_{i+1}]</span> 上 <span class="tex-math tex-display">K^{(e)}=\frac{1}{h}\begin{pmatrix}1&amp;-1\\-1&amp;1\end{pmatrix}-\frac{\pi^2h}{6}\begin{pmatrix}2&amp;1\\1&amp;2\end{pmatrix}.</span> 组装后把 <span class="tex-math">y_0=0.5</span> 移到右端，并加入右端边界项，未知量 <span class="tex-math">(y_1,y_2,y_3)^T</span> 满足 <span class="tex-math tex-display">\begin{pmatrix}6.688399&amp;-3.826814&amp;0\\-3.826814&amp;2.701439&amp;-2.822467\\0&amp;-2.822467&amp;5.355066\end{pmatrix}
\begin{pmatrix}y_1\\y_2\\y_3\end{pmatrix}
=\begin{pmatrix}2.664493\\0\\-3.35\end{pmatrix}.</span> 解得节点近似值 <span class="tex-math tex-display">y(0)=0.5,\quad y(0.2)\approx 0.539789,\quad y(0.5)\approx 0.247160,\quad y(1)\approx -0.495307.</span></p>
</dd>
</dl>
</div>

## 七、分子动力学与自旋模型

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>7.</span></dt>
<dd>
<p>考虑类似于 Ising 模型的自旋系统，哈密顿量 <span class="tex-math">H</span> 仅包含相邻自旋的相互作用. 自旋的时间演化遵从如下方程（Landau-Lifshitz-Gilbert 方程形式）： <span class="tex-math tex-display">\frac{d\mathbf{S}_i}{dt}=\alpha(\mathbf{S}_i\times\mathbf{B}_i)+\beta\left(\mathbf{S}_i\times\frac{d\mathbf{S}_i}{dt}\right)</span> 其中有效场 <span class="tex-math">\mathbf{B}_i=-\frac{\partial H}{\partial\mathbf{S}_i}</span>.</p>
<p>请结合<strong>分子动力学（Molecular Dynamics）</strong>的思想，设计一套数值算法求解一维链状系统中的平衡态构型.</p>
<p><strong>【解答】</strong> 不指定 <span class="tex-math">H</span> 的具体形式，只要求它是相邻自旋项之和，例如程序中提供函数 <span class="tex-math">H=H(S_1,\dots,S_N)</span>，<span class="tex-math">B_i=\partial H/\partial S_i</span>。初始化一维链长 <span class="tex-math">N</span>、边界条件、参数 <span class="tex-math">\alpha,\beta</span>、时间步长 <span class="tex-math">\Delta t</span>，并给出满足 <span class="tex-math">|S_i|=1</span> 的初始自旋构型。每一步先由当前自旋计算局域场 <span class="tex-math">B_i</span>。为避免方程右端含有 <span class="tex-math">\dot{S}_i</span>，可将 <span class="tex-math tex-display">\dot{S}_i=\alpha(S_i\times B_i)+\beta(S_i\times\dot{S}_i)</span> 改写为 <span class="tex-math tex-display">\dot{S}_i=\frac{\alpha}{1+\beta^2}\bigl[S_i\times B_i+\beta\,S_i\times(S_i\times B_i)\bigr],</span> 其中默认 <span class="tex-math">|S_i|=1</span>。用显式四阶 Runge–Kutta、中点法或预测–校正法推进所有自旋，每步后归一化 <span class="tex-math">S_i^{n+1}=S_i^{n+1,*}/|S_i^{n+1,*}|</span> 以抑制数值误差。重复迭代直到满足平衡判据，例如 <span class="tex-math">\max_i|\dot{S}_i|&lt;\varepsilon</span> 或 <span class="tex-math">|H^{n+1}-H^n|&lt;\varepsilon</span>。若要避免陷入局部极小，可从多组随机初态出发，或在早期加入退火噪声，最后取能量最低且满足收敛条件的构型。</p>
</dd>
</dl>
</div>

## 八、最小像力约定与邻近搜索

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>8.</span></dt>
<dd>
<p>在二维正方形区域 <span class="tex-math">\varOmega=[0,1]\times[0,1]</span> 中采用周期性边界条件. 设有五个粒子，坐标分别为： <span class="tex-math tex-display">1{:}\ (0.1,0.1)\qquad 2{:}\ (0.2,0.3)\qquad 3{:}\ (0.3,0.9)\qquad 4{:}\ (0.4,0.4)\qquad 5{:}\ (0.8,0.8)</span> 设定相互作用的截断距离为 <span class="tex-math">r_c=0.4</span>. 根据<strong>最小像力约定（Minimum Image Convention）</strong>：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断哪些粒子（或其像）会对粒子 <span class="tex-math">1</span> 产生作用力.</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>给出这些对粒子 <span class="tex-math">1</span> 施加力的源粒子（或其像）在计算力时使用的实际坐标.</p>
</dd>
</dl>
<p><strong>【解答】</strong> 对边长 <span class="tex-math">L=1</span> 的周期正方形，粒子 <span class="tex-math">i</span> 看粒子 <span class="tex-math">j</span> 时的最小像位移为 <span class="tex-math tex-display">\Delta x=x_j-x_i-\mathrm{round}(x_j-x_i),\qquad \Delta y=y_j-y_i-\mathrm{round}(y_j-y_i).</span> 若 <span class="tex-math">\sqrt{\Delta x^2+\Delta y^2}\le 0.4</span>，则二者相互作用。逐对计算得到有效相互作用对为 <span class="tex-math">(1,2),(1,3),(2,4)</span>。因此各粒子看到的相互作用对象及其像坐标为：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">粒子</th>
<th style="text-align: left;">截断半径内的其他粒子或像</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: left;"><span class="tex-math">2(0.2,0.3),\ 3(0.3,-0.1)</span></td>
</tr>
<tr>
<td style="text-align: center;">2</td>
<td style="text-align: left;"><span class="tex-math">1(0.1,0.1),\ 4(0.4,0.4)</span></td>
</tr>
<tr>
<td style="text-align: center;">3</td>
<td style="text-align: left;"><span class="tex-math">1(0.1,1.1)</span></td>
</tr>
<tr>
<td style="text-align: center;">4</td>
<td style="text-align: left;"><span class="tex-math">2(0.2,0.3)</span></td>
</tr>
<tr>
<td style="text-align: center;">5</td>
<td style="text-align: left;">无</td>
</tr>
</tbody>
</table>
</div>
<p>例如 <span class="tex-math">1</span> 到 <span class="tex-math">3</span> 的最小像位移为 <span class="tex-math">(0.2,-0.2)</span>，距离 <span class="tex-math">0.2828&lt;0.4</span>；而 <span class="tex-math">1</span> 到 <span class="tex-math">5</span> 的最小像距离为 <span class="tex-math">0.4243&gt;0.4</span>，故不相互作用。</p>
</dd>
</dl>
</div>
