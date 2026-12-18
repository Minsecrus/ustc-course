---
title: "2022 年秋季学期计算物理（B）期末试卷（张志勇班）（回忆版）及参考解答"
---

# 2022 年秋季学期计算物理（B）期末试卷（张志勇班）（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2022-fall-final-zzy) / [答案](/physics/computational-physics/2022-fall-final-zzy-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2022-fall-final-zzy-with-answers.pdf) · [⬇️ 下载 PDF（127 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2022-fall-final-zzy-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2022-fall-final-zzy/2022-fall-final-zzy.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2022-fall-final-zzy.pdf) · [🗂️ 原合集（第 12-15 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>线性同余法产生伪随机数，<span class="tex-math">a=5,\ c=1,\ m=16,\ x_0=1</span>，写出公式并计算前两个随机数。</p>
<p><strong>【解答】</strong> 线性同余法递推公式为 <span class="tex-math">x_{n+1}=(ax_n+c)\bmod m</span>。代入 <span class="tex-math">a=5,c=1,m=16,x_0=1</span>，得 <span class="tex-math tex-display">x_1=(5\cdot 1+1)\bmod 16=6,\qquad x_2=(5\cdot 6+1)\bmod 16=15.</span> 因而前两个归一化随机数为 <span class="tex-math tex-display">\xi_1=\frac{x_1}{16}=\frac{3}{8},\qquad \xi_2=\frac{x_2}{16}=\frac{15}{16}.</span></p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>MC 抽样 <span class="tex-math tex-display">f(x)=3x^2,\quad 0\le x\le 1</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>直接抽样法，写出抽样步骤或流程图(5)</p>
<p><strong>【解答】</strong> 分布函数为 <span class="tex-math">F(x)=\int_0^x 3t^2\,dt=x^3</span>。令 <span class="tex-math">F(x)=\xi</span>，得到直接抽样公式 <span class="tex-math tex-display">x=\xi^{1/3},\qquad \xi\sim U(0,1).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>第一类舍选法，写出抽样步骤或流程图(5)</p>
<p><strong>【解答】</strong> 第一类舍选法可在矩形 <span class="tex-math">0\le x\le 1,\ 0\le y\le 3</span> 内均匀取点。令 <span class="tex-math">x=\xi_1,\ y=3\xi_2</span>，若 <span class="tex-math">y\le 3x^2</span> 则接受 <span class="tex-math">x</span>，否则拒绝并重新抽样。接受率为 <span class="tex-math tex-display">\eta=\frac{\int_0^1 3x^2\,dx}{3}=\frac{1}{3}.</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>比较两种方法的优势和不足(5)</p>
<p><strong>【解答】</strong> 直接抽样法效率高，没有拒绝样本，但要求分布函数可积分且反函数容易求出。舍选法更通用，不要求显式反函数，但存在拒绝样本，效率取决于包络区域与目标分布的贴合程度。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>为什么 Metropolis 方法可以应用于无法归一化的分布密度函数(5)用 Metropolis 方法抽样自由度为 4 的 <span class="tex-math">\chi^2</span> 分布 <span class="tex-math tex-display">f(x)=\frac{1}{2^{\frac{n}{2}}\Gamma\left(\frac{n}{2}\right)}x^{\frac{n}{2}-1}e^{-x}\quad\text{（原文如此）}</span> 抽样步骤或流程图(5)</p>
<p><strong>【解答】</strong> Metropolis 方法只用到目标分布在新旧状态处的比值 <span class="tex-math">\pi(x')/\pi(x_i)</span>。若 <span class="tex-math">\pi(x)=C\tilde{\pi}(x)</span>，归一化常数 <span class="tex-math">C</span> 在比值中相消，因此即使 <span class="tex-math">C</span> 不知道，也可以按未归一化密度 <span class="tex-math">\tilde{\pi}(x)</span> 抽样。</p>
<p>自由度为 4 的 <span class="tex-math">\chi^2</span> 分布为 <span class="tex-math">\pi(x)\propto xe^{-x/2},\ x\ge 0</span>。可采用对称随机游走试探：给定当前状态 <span class="tex-math">x_i</span>，产生 <span class="tex-math tex-display">x'=x_i+\delta(2\xi_1-1).</span> 若 <span class="tex-math">x'&lt;0</span>，直接拒绝；若 <span class="tex-math">x'\ge 0</span>，计算接受率 <span class="tex-math tex-display">A=\min\Bigl\{1,\ \frac{x'e^{-x'/2}}{x_ie^{-x_i/2}}\Bigr\}=\min\Bigl\{1,\ \frac{x'}{x_i}e^{-(x'-x_i)/2}\Bigr\}.</span> 再产生 <span class="tex-math">\xi_2\sim U(0,1)</span>。若 <span class="tex-math">\xi_2&lt;A</span>，令 <span class="tex-math">x_{i+1}=x'</span>；否则令 <span class="tex-math">x_{i+1}=x_i</span>。重复迭代，丢弃热化段后得到样本。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>有限差分法解 Laplace(10)<span class="tex-math">x=[0,2,4,6,8],\ y=[0,2,4]</span>，<span class="tex-math">5*3</span> 格点，<span class="tex-math">u(0,y)=u(x,0)=u(x,4)=0,\ u(8,y)=\sin\dfrac{\pi y}{4},\ \Delta u=0</span>，求中间三个格点的值。</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">u_1=u(2,2),\ u_2=u(4,2),\ u_3=u(6,2)</span>。网格步长为 <span class="tex-math">\Delta x=\Delta y=2</span>。五点差分格式为 <span class="tex-math tex-display">u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1}-4u_{i,j}=0.</span> 由于上下边界均为 0，左边界为 0，右边界在 <span class="tex-math">y=2</span> 处为 <span class="tex-math">u(8,2)=\sin\frac{\pi}{2}=1</span>，得到线性方程组 <span class="tex-math tex-display">4u_1-u_2=0,\qquad -u_1+4u_2-u_3=0,\qquad -u_2+4u_3=1.</span> 解得 <span class="tex-math tex-display">u(2,2)=\frac{1}{56},\qquad u(4,2)=\frac{1}{14},\qquad u(6,2)=\frac{15}{56}.</span></p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>比较有限元素法和有限差分法，优势和不足(5)</p>
<p><strong>【解答】</strong> 有限差分法直接在规则网格上用差商近似微分算子，形式简单、实现方便，适合矩形区域和规则网格；不足是处理复杂边界、复杂区域和非均匀材料时不够灵活。有限元法先写出弱形式或变分形式，再选取基函数并组装刚度矩阵，适合复杂几何、非均匀网格和复杂边界条件；不足是推导、网格剖分和矩阵组装更复杂，计算实现成本较高。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>分子动力学</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>周期性边界条件的目的？最小像力原理的定义？(5)</p>
<p><strong>【解答】</strong> 周期性边界条件的目的是用有限大小的模拟盒近似无限体系，减小表面效应和边界效应。最小像力约定是指计算两个粒子间相互作用时，在所有周期性镜像中选取距离最近的一对作为实际相互作用距离，通常要求截断半径不超过盒长的一半。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>二维 <span class="tex-math">10\times 10</span> 正方形区域划分为 100 个元胞，每个元胞中心放置一个粒子，<span class="tex-math">r&lt;r_c=3</span>，求右下角粒子有相互作用的粒子数(5)</p>
<p><strong>【解答】</strong> <span class="tex-math">10\times 10</span> 区域分为 <span class="tex-math">10\times 10</span> 个小格，格距为 1。对右下角粒子，在周期性边界和最小像力约定下，其他粒子对应整数位移 <span class="tex-math">(p,q)</span>。截断条件 <span class="tex-math">r&lt;3</span> 等价于 <span class="tex-math">p^2+q^2&lt;9,\ (p,q)\neq(0,0)</span>。逐项计数：<span class="tex-math">p=0</span> 时 <span class="tex-math">q=\pm1,\pm2</span>，共 4 个；<span class="tex-math">p=\pm1</span> 时 <span class="tex-math">q=0,\pm1,\pm2</span>，共 10 个；<span class="tex-math">p=\pm2</span> 时 <span class="tex-math">q=0,\pm1,\pm2</span>，共 10 个。因此相互作用粒子数为 <span class="tex-math">4+10+10=24</span>。若采用 <span class="tex-math">r\le r_c</span> 的截断约定，则还包括 <span class="tex-math">(\pm3,0),(0,\pm3)</span>，总数为 28。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>LJ 势公式，参数物理意义，在何处取到负数极值(5)</p>
<p><strong>【解答】</strong> Lennard–Jones 势为 <span class="tex-math">U(r)=4\epsilon\bigl[(\sigma/r)^{12}-(\sigma/r)^{6}\bigr]</span>。其中 <span class="tex-math">\epsilon</span> 表示势阱深度，<span class="tex-math">\sigma</span> 是势能过零点对应的长度尺度。势能在 <span class="tex-math">r=2^{1/6}\sigma</span> 处取最小值 <span class="tex-math">U_{\min}=-\epsilon</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>微正则系综定义以及 verlet 速度算法步骤(5)</p>
<p><strong>【解答】</strong> 微正则系综为 <span class="tex-math">N,V,E</span> 不变的系综，即粒子数、体积和总能量保持不变。速度 Verlet 算法步骤为：由当前位置计算力 <span class="tex-math">F_i(t)</span>，先更新位置 <span class="tex-math tex-display">r_i(t+\Delta t)=r_i(t)+v_i(t)\Delta t+\frac{F_i(t)}{2m_i}\Delta t^2,</span> 再由新位置计算 <span class="tex-math">F_i(t+\Delta t)</span>，最后更新速度 <span class="tex-math tex-display">v_i(t+\Delta t)=v_i(t)+\frac{F_i(t)+F_i(t+\Delta t)}{2m_i}\Delta t.</span></p>
</dd>
</dl>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>MMA 计算自由落体 <span class="tex-math">F=-mg-bv</span>，给出微分方程和 mma 代码</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">y(t)</span> 为竖直坐标，竖直向上为正，<span class="tex-math">v(t)=y'(t)</span>。由 <span class="tex-math">F=-mg-bv</span> 得到 <span class="tex-math tex-display">my''(t)=-mg-by'(t).</span> Mathematica 代码可写为：</p>
<pre><code>Clear[y, t, m, g, b, y0, v0]
eqn = m y&#39;&#39;[t] == -m g - b y&#39;[t];
ics = {y[0] == y0, y&#39;[0] == v0};
sol = DSolve[{eqn, ics}, y[t], t]
pars = {m -&gt; 1, g -&gt; 9.8, b -&gt; 0.2, y0 -&gt; 10, v0 -&gt; 0};
nsol = NDSolve[Evaluate[{eqn, ics} /. pars], y, {t, 0, 5}]
Plot[Evaluate[y[t] /. nsol], {t, 0, 5}]</code></pre>
</dd>
<dt><span>八、</span></dt>
<dd>
<p>机器学习</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>判断(5)</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>聚类是监督学习</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>批量梯度下降适用于特征数 <span class="tex-math">n</span> 较大的情况</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>袋装算法需要较大数据量</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p>减小正则化系数可以防止过拟合</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p>决策树的关键是如何分割</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p><span class="tex-math">\times</span>：聚类通常属于无监督学习。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p><span class="tex-math">\checkmark</span>：批量梯度下降可用于特征数较大的优化问题。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p><span class="tex-math">\checkmark</span>：袋装法通常需要足够数据以产生有差异的 bootstrap 训练集。</p>
</dd>
<dt><span>(d)</span></dt>
<dd>
<p><span class="tex-math">\times</span>：防止过拟合通常应增大正则化系数而不是减小。</p>
</dd>
<dt><span>(e)</span></dt>
<dd>
<p><span class="tex-math">\checkmark</span>：决策树训练的核心是选择划分特征和划分点，使节点不纯度下降。</p>
</dd>
</dl>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>BP 流程(5)</p>
<p><strong>【解答】</strong> BP 训练流程为：初始化各层权重和偏置；输入训练样本并进行前向传播，逐层计算神经元输出；用损失函数计算预测值与标签的误差；从输出层向前逐层反向传播误差，计算损失函数对各参数的梯度；用梯度下降或其变体更新参数；重复训练直到损失收敛或达到停止条件。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>PCA 的主要思想，在图中画出两个 PCA 方向(5)</p>
<p><strong>【解答】</strong> PCA 的主要思想是把数据投影到方差最大的正交方向上，以较少的新变量保留尽可能多的信息。具体做法是先对数据中心化，计算协方差矩阵，再求其特征值和特征向量。最大特征值对应的特征向量为第一主成分方向，第二大特征值对应且与第一方向正交的特征向量为第二主成分方向。在二维散点图中，应从数据中心画出沿最大延展方向的第一 PCA 方向，再画出与其正交的第二 PCA 方向。</p>
</dd>
</dl>
</dd>
<dt><span>九、</span></dt>
<dd>
<p>单程序多数据和多程序多数据分别是什么(5)</p>
<p><strong>【解答】</strong> SPMD 是 single program multiple data，即多个处理单元运行同一个程序，但处理不同的数据分块；常见于 MPI 程序中按进程编号区分数据和任务。MPMD 是 multiple program multiple data，即不同处理单元可以运行不同程序，并分别处理不同数据；适合耦合多个功能模块或多物理过程程序的并行计算。</p>
</dd>
<dt><span>十、</span></dt>
<dd>
<p>请谈一谈在这门课教授的<strong>计算方法</strong>中，哪些是你未来可以应用到学习和科研中的？(5)</p>
</dd>
</dl>
<div class="flushright">
<p>By xqq感谢群友补充</p>
</div>
</div>
