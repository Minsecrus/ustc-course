---
title: "2025 年春季学期计算物理（B）期末试卷（张志勇班）及参考解答"
---

# 2025 年春季学期计算物理（B）期末试卷（张志勇班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2025-spring-final) / [答案](/physics/computational-physics/2025-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2025-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（154 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2025-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2025-spring-final.pdf) · [🗂️ 原合集（第 25-29 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

## 一、蒙特卡洛抽样（10 分，每题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>利用线性同余法生成随机数序列，参数 <span class="tex-math">a=5,c=3,m=32</span>，初始值 <span class="tex-math">x_0=6</span>，写出前三个数 <span class="tex-math">\xi_1,\xi_2,\xi_3</span>；</p>
<p><strong>【解答】</strong> 线性同余递推为 <span class="tex-math">x_{n+1}=(5x_n+3)\bmod 32</span>。由 <span class="tex-math">x_0=6</span> 得 <span class="tex-math tex-display">x_1=1,\qquad x_2=8,\qquad x_3=11,</span> 因而 <span class="tex-math tex-display">\xi_1=\frac{1}{32},\qquad \xi_2=\frac14,\qquad \xi_3=\frac{11}{32}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑 Metropolis 方法生成正态分布序列： <span class="tex-math tex-display">f(x)=\frac{1}{\sqrt{2\pi}}\mathrm{e}^{-\frac{x^2}{2}}.</span> 初始值取 <span class="tex-math">x_0</span>，试探区间 <span class="tex-math">[x_i-\delta,x_i+\delta]</span>，<span class="tex-math">\delta=2</span>. 利用 (1) 生成的随机数 <span class="tex-math">\xi_1</span> 进行试探，<span class="tex-math">\xi_2</span> 决定是否接受.</p>
<p><strong>【解答】</strong> 用 <span class="tex-math">\xi_1</span> 在 <span class="tex-math">[x_0-2,x_0+2]</span> 内作均匀试探，可写为 <span class="tex-math tex-display">x^*=x_0-2+4\xi_1=x_0-\frac{15}{8}.</span> 对正态分布，接受率为 <span class="tex-math tex-display">A=\min\Bigl\{1,\frac{f(x^*)}{f(x_0)}\Bigr\}=\min\Bigl\{1,\exp\Bigl[-\frac{(x^*)^2-x_0^2}{2}\Bigr]\Bigr\}.</span> 若 <span class="tex-math">\xi_2=1/4&lt;A</span>，则接受 <span class="tex-math">x^*</span>；否则保持在 <span class="tex-math">x_0</span>。若题面取 <span class="tex-math">x_0=0</span>，则 <span class="tex-math tex-display">A=\exp\Bigl(-\frac{225}{128}\Bigr)\approx0.172&lt;\frac14,</span> 本步应拒绝。</p>
</dd>
</dl>
</div>

## 二、蒙特卡洛抽样（15 分，每题 5 分）

<div class="exam-body" v-pre>
<p>考虑分布函数： <span class="tex-math tex-display">f(x)=3x^2,\quad x\in[0,1].</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>直接抽样抽取 <span class="tex-math">f(x)</span> 的样本，写出抽样步骤或画出流程图；</p>
<p><strong>【解答】</strong> 分布函数为 <span class="tex-math">F(x)=\int_0^x3t^2\,\mathrm{d}t=x^3</span>。令 <span class="tex-math">F(x)=\xi</span>，直接抽样公式为 <span class="tex-math">x=\xi^{1/3},\ \xi\sim U(0,1)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用第一类舍选法进行抽样，写出抽样步骤或画出流程图；</p>
<p><strong>【解答】</strong> 第一类舍选法可在矩形 <span class="tex-math">0\le x\le1,\ 0\le y\le3</span> 内均匀取点，若 <span class="tex-math">y\le3x^2</span> 则接受 <span class="tex-math">x</span>，否则重新抽样。接受率为 <span class="tex-math tex-display">\eta=\frac{\int_0^13x^2\,\mathrm{d}x}{3}=\frac13.</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>将第一类舍选法的对象推广到 <span class="tex-math">f(x)=nx^{n-1},\ x\in[0,1]</span>. 证明：抽取的对象可以写为 <span class="tex-math">\eta=\max(\xi_1,\cdots,\xi_n)</span>，其中 <span class="tex-math">\xi_i\in[0,1]</span> 是随机数，<span class="tex-math">i=1,2,\cdots n</span>.</p>
<p><strong>【解答】</strong> 若 <span class="tex-math">\eta=\max(\xi_1,\dots,\xi_n)</span>，则 <span class="tex-math tex-display">P(\eta\le x)=P(\xi_1\le x,\dots,\xi_n\le x)=x^n,\qquad 0\le x\le1.</span> 因而 <span class="tex-math">p_\eta(x)=\dfrac{\mathrm{d}}{\mathrm{d}x}x^n=nx^{n-1}</span>，正好得到目标分布。</p>
</dd>
</dl>
</div>

## 三、有限差分法（10 分，每题 5 分）

<div class="exam-body" v-pre>
<p>考虑微分方程： <span class="tex-math tex-display">\begin{cases}
u''(x)=2, &amp; x\in[0,1],\\
u(0)=0, &amp; u(1)=1.
\end{cases}</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>将微分方程离散化，取步长 <span class="tex-math">h=\dfrac12</span>. 写出离散后的差分方程并求出数值解；</p>
<p><strong>【解答】</strong> 中心差分格式为 <span class="tex-math">\dfrac{u_{i+1}-2u_i+u_{i-1}}{h^2}=2</span>。取 <span class="tex-math">h=1/2</span> 时只有一个内部节点 <span class="tex-math">x_1=1/2</span>，且 <span class="tex-math">u_0=0,u_2=1</span>，故 <span class="tex-math tex-display">\frac{1-2u_1}{(1/2)^2}=2,</span> 解得 <span class="tex-math">u(1/2)\approx u_1=\dfrac14</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知方程的解析解为 <span class="tex-math">u(x)=x^2</span>，计算 <span class="tex-math">x=\dfrac12</span> 处数值解与解析解之间的误差. 若步长改为 <span class="tex-math">h=\dfrac13</span>，误差是否有变化？说明原因.</p>
<p><strong>【解答】</strong> 解析解在 <span class="tex-math">x=1/2</span> 处为 <span class="tex-math">u(1/2)=1/4</span>，误差为 <span class="tex-math">0</span>。若 <span class="tex-math">h=1/3</span>，中心差分对二次函数的二阶导数是精确的，数值解仍等于节点上的解析解：<span class="tex-math">u(1/3)=1/9,\ u(2/3)=4/9</span>。因此节点误差仍为 <span class="tex-math">0</span>。</p>
</dd>
</dl>
</div>

## 四、有限元法（15 分，每题 5 分）

<div class="exam-body" v-pre>
<p>考虑微分方程： <span class="tex-math tex-display">\begin{cases}
\dfrac{\mathrm{d}^2u}{\mathrm{d}x^2}=1, &amp; x\in[0,1],\\[4pt]
u(0)=u(1)=0.
\end{cases}</span> 利用有限元素法进行求解，已知微分方程对应的泛函写为： <span class="tex-math tex-display">I=\int_0^1\left[\frac12\left(\frac{\mathrm{d}u}{\mathrm{d}x}\right)^2+u\right]\,\mathrm{d}x.</span> 将区间平均分为四格，即 <span class="tex-math">\Delta x=\dfrac14</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>进行元素内线性插值，写出 <span class="tex-math">u(x)</span> 与 <span class="tex-math">u'(x)</span>；</p>
<p><strong>【解答】</strong> 在元素 <span class="tex-math">[x_i,x_{i+1}]</span> 上令 <span class="tex-math">h=x_{i+1}-x_i=1/4</span>，线性插值为 <span class="tex-math tex-display">u(x)=u_i\frac{x_{i+1}-x}{h}+u_{i+1}\frac{x-x_i}{h},\qquad u'(x)=\frac{u_{i+1}-u_i}{h}.</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出每个元素内的子泛函；</p>
<p><strong>【解答】</strong> 元素子泛函为 <span class="tex-math tex-display">I_i=\int_{x_i}^{x_{i+1}}\Bigl[\frac12(u')^2+u\Bigr]\,\mathrm{d}x=\frac{(u_{i+1}-u_i)^2}{2h}+\frac h2(u_i+u_{i+1}).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求总泛函的泛函极值，以此写出节点的函数值 <span class="tex-math">u(0.25),u(0.5),u(0.75)</span>.</p>
<p><strong>【解答】</strong> 记内部节点值为 <span class="tex-math">u=(u_1,u_2,u_3)^T</span>，由 <span class="tex-math">\partial I/\partial u_i=0</span> 得 <span class="tex-math tex-display">\begin{pmatrix}2&amp;-1&amp;0\\-1&amp;2&amp;-1\\0&amp;-1&amp;2\end{pmatrix}
\begin{pmatrix}u_1\\u_2\\u_3\end{pmatrix}
=-\frac{1}{16}\begin{pmatrix}1\\1\\1\end{pmatrix}.</span> 解得 <span class="tex-math tex-display">u(0.25)=-\frac{3}{32},\qquad u(0.5)=-\frac18,\qquad u(0.75)=-\frac{3}{32}.</span></p>
</dd>
</dl>
</div>

## 五、分子动力学（25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对于微正则系综进行分子动力学模拟，写出速度 Verlet 算法中位置与速度的递推公式；</p>
<p><strong>【解答】</strong> 速度 Verlet 格式为 <span class="tex-math tex-display">r_i(t+\Delta t)=r_i(t)+v_i(t)\Delta t+\tfrac12a_i(t)\Delta t^2,\qquad
v_i(t+\Delta t)=v_i(t)+\tfrac12[a_i(t)+a_i(t+\Delta t)]\Delta t,</span> 其中 <span class="tex-math">a_i=F_i/m_i</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑二维平面内的分子动力学模拟，平面尺寸为 <span class="tex-math">10\times10</span>，分为 100 个小格. 两个粒子分别位于 <span class="tex-math">A(2,3)</span> 和 <span class="tex-math">B(3,4)</span>，且初始速度均为 0. 假设粒子质量为 1，粒子间相互作用为 Lennard-Jones 势，参数设为 <span class="tex-math">\varepsilon=\sigma=1</span>. 取时间步长为 <span class="tex-math">\Delta t=0.1</span>，求一步之后 <span class="tex-math">B</span> 的位置与速度.</p>
<p><span>LJ 势下两个粒子 <span class="tex-math">i,j</span> 之间 <span class="tex-math">i</span> 的受力在 <span class="tex-math">x</span> 方向上的分量可以写为：</span> <span class="tex-math tex-display">F_{i,x}=48(x_i-x_j)\left(\frac{\varepsilon}{\sigma^2}\right)\left[\left(\frac{\sigma}{r_{ij}}\right)^{14}-\frac12\left(\frac{\sigma}{r_{ij}}\right)^{8}\right].</span></p>
<p><strong>【解答】</strong> 初始时 <span class="tex-math">r_B-r_A=(1,1),\ r=\sqrt2</span>。<span class="tex-math">B</span> 粒子受到 <span class="tex-math">A</span> 粒子的力为 <span class="tex-math tex-display">F_B=48(1,1)\Bigl[\Bigl(\frac{1}{\sqrt2}\Bigr)^{14}-\frac12\Bigl(\frac{1}{\sqrt2}\Bigr)^{8}\Bigr]=\Bigl(-\frac98,-\frac98\Bigr).</span> 因 <span class="tex-math">m=1</span>，一步后 <span class="tex-math tex-display">r_B(0.1)=(3,4)+\frac12\Bigl(-\frac98,-\frac98\Bigr)(0.1)^2=(2.994375,3.994375).</span> 同时 <span class="tex-math">r_A(0.1)=(2.005625,3.005625)</span>，重新计算可得 <span class="tex-math">F_B(0.1)\approx(-1.189208,-1.189208)</span>。因而 <span class="tex-math tex-display">v_B(0.1)=\frac12[F_B(0)+F_B(0.1)]\Delta t\approx(-0.115710,-0.115710).</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在考虑下面基团的相互作用时，记 C<span class="tex-math">_\alpha</span> 原子为’marker’ 原子. 比较’marker’ 原子之间的距离与截断距离，判断是否需要考虑基团之间的相互作用. 这种操作可能带来什么问题？如何解决？</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/computational-physics/2025-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> 用 <span class="tex-math">C_\alpha</span> 作为 marker 时，可以先比较 <span class="tex-math">d(C_\alpha,C_\alpha)</span> 与截断半径 <span class="tex-math">r_c</span>：若距离明显大于截断半径，则跳过该基团对；若不大于截断半径，则进一步计算基团内原子对相互作用。问题在于 marker 距离不能完全代表基团真实几何范围，可能出现 marker 较远但侧链原子接近的漏判，也可能出现 marker 较近但所有原子对均超出截断的误判。常用修正是为每个基团建立包围球或包围盒，用 <span class="tex-math">d(C_\alpha,C_\alpha)\le r_c+R_1+R_2</span> 作为预筛选条件，再对通过筛选的基团做精确原子对距离判断。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>分子动力学模拟 (MD) 与蒙特卡洛模拟 (MC) 是两种不同的模拟方式，有各自的优缺点. 考虑一种结合 MD 与 MC 的模拟方式：在进行一个时间步长的 MD 后，利用 Metropolis 方法判断是否接受这一步，再进行下一步 MD. 试与 MD 和 MC 的特点比较，写出这种模拟可能存在的优点与缺点.</p>
<p><strong>【解答】</strong> 这种方法相当于用 MD 产生相关但较大的候选构型，再用 Metropolis 接受率校正统计分布。优点是候选移动比普通随机 MC 更有物理方向性，可能降低随机游走，提高构型空间探索效率；若接受率按目标系综构造，还能保持正确平衡分布。缺点是每次候选移动都要做力计算，代价高；MD 积分误差过大时接受率会下降；若积分器不满足时间可逆和相空间体积守恒，Metropolis 校正会失去严格依据；接受或拒绝也会破坏真实动力学轨迹的连续物理意义。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>为什么在现实的分子动力学模拟中常常将时间步长设置为 1 fs？实验中，往往通过“增加”氢原子质量来增加时间步长，这么做的依据是什么？</p>
<p><strong>【解答】</strong> 常用 1 fs 是因为分子中最快的振动通常来自含氢键，振动周期约为若干到十几飞秒，时间步长必须显著小于最快周期才能稳定积分并保持能量守恒。增大氢原子质量会增大相关振动的约化质量，使 <span class="tex-math">\omega=\sqrt{k/\mu}</span> 下降，最快振动变慢，因此允许更大的时间步长。代价是动力学时间尺度和动力学性质会被改变，通常只应在关注平衡采样或经过验证的近似中使用。</p>
</dd>
</dl>
</div>

## 六、机器学习（25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>判断题（5 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>决策树输入数据前要对数据进行归一化/标准化.</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>集成多个线性分类器也无法进行非线性分类.</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>Sigmoid 函数容易使梯度消失.</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>回归算法给出连续输出，分类算法给出离散输出.</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>L1 正则化用于特征选择.</p>
</dd>
</dl>
<p><strong>【解答】</strong> （1）<span class="tex-math">\times</span>；（2）<span class="tex-math">\times</span>；（3）<span class="tex-math">\checkmark</span>；（4）<span class="tex-math">\checkmark</span>；（5）<span class="tex-math">\checkmark</span>。</p>
<p>理由：决策树按特征阈值划分，通常不要求归一化；多个线性分类器通过投票、分段或提升可以形成非线性决策边界；Sigmoid 在饱和区导数很小，容易造成梯度消失；回归和分类输出类型分别对应连续值和离散类别；L1 正则化能使部分参数变为零，因此可用于特征选择。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>填空题（10 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出三个降维的方法：<span class="blank"></span>、<span class="blank"></span>、<span class="blank"></span>.</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>BP 预测中误差传递的顺序为 <span class="blank"></span> 层、<span class="blank"></span> 层、<span class="blank"></span> 层.</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>(a) 增大正则化系数；(b) 添加新特征；(c) 增加训练集；(d) 增大模型复杂度. 四个操作中用于处理欠拟合的是 <span class="blank"></span>；用于处理过拟合的是 <span class="blank"></span>.</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>机器学习中模型、<span class="blank"></span>、<span class="blank"></span> 和模型评估方法是机器学习的核心要素.</p>
</dd>
</dl>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>PCA、LDA、t-SNE；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>输出层、隐藏层、输入层；</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>欠拟合：(b)、(d)；过拟合：(a)、(c)；</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>模型、策略、算法和模型评估方法。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>下图体现了机器学习中的核心原则，试对此做出解释，并阐述集成学习的优势.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/computational-physics/2025-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p><span>注：原试卷上没有标明 Test Set 和 Training Set，只标注了 Bias 和 Variance.</span></p>
</div>
<p><strong>【解答】</strong> 图中体现的是偏差和方差的权衡。模型过简单时偏差大，训练集和测试集表现都差，属于欠拟合；模型过复杂时训练误差低但方差大，测试误差上升，属于过拟合。集成学习通过组合多个模型改善泛化：Bagging 和随机森林主要通过降低模型相关性来减小方差，Boosting 通过逐步修正前一轮错误来降低偏差，最终常能得到比单个模型更稳定的预测。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>利用聚合聚类对下面数据进行聚类. 采用欧式距离衡量样本间的相似性，最小距离衡量待合并的两类间的相似性。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"></th>
<th style="text-align: center;">P1</th>
<th style="text-align: center;">P2</th>
<th style="text-align: center;">P3</th>
<th style="text-align: center;">P4</th>
<th style="text-align: center;">P5</th>
<th style="text-align: center;">P6</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">X</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">6</td>
</tr>
<tr>
<td style="text-align: center;">Y</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">6</td>
</tr>
</tbody>
</table>
</div>
<p><strong>【解答】</strong> 使用欧氏距离和最小距离准则，首先有 <span class="tex-math">d(P_4,P_6)=1</span>，合并 <span class="tex-math">\{P_4,P_6\}</span>。随后 <span class="tex-math tex-display">d(P_5,\{P_4,P_6\})=\min(\sqrt5,\sqrt2)=\sqrt2,</span> 合并为 <span class="tex-math">\{P_4,P_5,P_6\}</span>。接着 <span class="tex-math">d(P_1,P_2)=\sqrt5</span>，合并为 <span class="tex-math">\{P_1,P_2\}</span>。再有 <span class="tex-math">d(P_3,\{P_4,P_5,P_6\})=3</span>，合并为 <span class="tex-math">\{P_3,P_4,P_5,P_6\}</span>。最后两类 <span class="tex-math">\{P_1,P_2\}</span> 与 <span class="tex-math">\{P_3,P_4,P_5,P_6\}</span> 的最小距离为 <span class="tex-math">d(P_1,P_3)=4</span>，在距离 4 处合并为一类。</p>
</dd>
</dl>
</div>
