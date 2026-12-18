---
title: "2025 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）参考解答"
---

# 2025 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2025-fall-final-wyf) / **答案** / [试题+答案](/physics/computational-physics/2025-fall-final-wyf-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2025-fall-final-wyf-answers.pdf) · [⬇️ 下载 PDF（115 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2025-fall-final-wyf-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2025-fall-final-wyf/2025-fall-final-wyf.tex) · [🗂️ 原合集（第 33-38 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>题 1.</span></dt>
<dd>
<p><strong>蒙特卡洛方法</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>线性同余法采用 <span class="tex-math">x_{n+1}=(5x_n+3)\bmod 32,\ \xi_n=x_n/32</span>。由 <span class="tex-math">x_0=6</span> 得 <span class="tex-math tex-display">x_1=1,\qquad x_2=8,\qquad x_3=11,</span> 因而 <span class="tex-math tex-display">(\xi_1,\xi_2,\xi_3)=\Bigl(\frac{1}{32},\frac{1}{4},\frac{11}{32}\Bigr).</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>Metropolis 抽样中，若用 <span class="tex-math">y=x_i-\delta+2\delta\xi</span> 产生试探点，则从 <span class="tex-math">x_0=0</span> 出发有 <span class="tex-math tex-display">y=-2+4\cdot\frac{1}{32}=-\frac{15}{8}.</span> 接受概率为 <span class="tex-math tex-display">A=\min\Bigl\{1,\frac{f(y)}{f(0)}\Bigr\}=\exp\Bigl(-\frac{y^2}{2}\Bigr)=\exp\Bigl(-\frac{225}{128}\Bigr)\approx 0.173.</span> 因为 <span class="tex-math">\xi_2=1/4&gt;A</span>，故拒绝试探点，本步后仍取 <span class="tex-math">x_1=0</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>归一化常数在比值 <span class="tex-math">f(y)/f(x_i)</span> 中相消，因此接受率只依赖未归一化密度的比值。这一步体现了 Metropolis 方法不需要知道分布密度的归一化因子。</p>
</dd>
</dl>
</dd>
<dt><span>题 2.</span></dt>
<dd>
<p><strong>蒙特卡洛方法</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>第一类舍选法可取 <span class="tex-math">x\sim U(0,1),\ u\sim U(0,L)</span>，当 <span class="tex-math">u\le p(x)</span> 时接受。由于 <span class="tex-math tex-display">p(x)=6x(1-x),\qquad p_{\max}=p(1/2)=\frac{3}{2},</span> 取 <span class="tex-math">L=3/2</span>，舍选效率为 <span class="tex-math tex-display">\eta_1=\frac{\int_0^1 p(x)\,dx}{L}=\frac{2}{3}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>第二类舍选法取比较分布 <span class="tex-math">g(x)=2x</span>，先按 <span class="tex-math">g</span> 抽样，即 <span class="tex-math">x=\sqrt{\xi}</span>，再按 <span class="tex-math tex-display">\frac{p(x)}{Lg(x)}=\frac{6x(1-x)}{3\cdot 2x}=1-x</span> 接受。这里 <span class="tex-math">L=\max_{0&lt;x\le 1}\dfrac{p(x)}{g(x)}=3</span>，<span class="tex-math">\eta_2=\dfrac{1}{L}=\dfrac{1}{3}</span>。本题中第一类舍选法效率更高；原因是 <span class="tex-math">g(x)=2x</span> 在 <span class="tex-math">x</span> 接近 1 处权重较大，而目标分布在 <span class="tex-math">x=1</span> 处为零，比较分布与目标分布形状不够贴合。</p>
</dd>
</dl>
</dd>
<dt><span>题 3.</span></dt>
<dd>
<p><strong>有限差分法</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对内点 <span class="tex-math">(x_i,y_j)</span>，二阶中心差分为 <span class="tex-math tex-display">\frac{\partial^2\phi}{\partial x^2}\Big|_{i,j}\approx\frac{\phi_{i+1,j}-2\phi_{i,j}+\phi_{i-1,j}}{h^2},\qquad
\frac{\partial^2\phi}{\partial y^2}\Big|_{i,j}\approx\frac{\phi_{i,j+1}-2\phi_{i,j}+\phi_{i,j-1}}{h^2}.</span> 因而五点差分格式为 <span class="tex-math tex-display">\frac{\phi_{i+1,j}+\phi_{i-1,j}+\phi_{i,j+1}+\phi_{i,j-1}-4\phi_{i,j}}{h^2}=f_{i,j}.</span> 若把中心点记为 0，四个相邻点记为 E, W, N, S，则 <span class="tex-math">\phi_0=\dfrac{\phi_E+\phi_W+\phi_N+\phi_S-h^2f_0}{4}</span>，边界上的点直接由 <span class="tex-math">\phi|_{\Gamma}=F(s)</span> 给出。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>有限差分法直接在规则网格上离散微分算子，形式简单、实现方便；有限元法先构造弱形式和基函数，可自然处理复杂区域、非均匀网格和复杂边界，但组装矩阵与积分过程更复杂。</p>
</dd>
</dl>
</dd>
<dt><span>题 4.</span></dt>
<dd>
<p><strong>有限元法</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>在单元 <span class="tex-math">[x_i,x_{i+1}]</span> 上令 <span class="tex-math">h=1/4</span>，线性插值为 <span class="tex-math tex-display">u(x)=N_i(x)u_i+N_{i+1}(x)u_{i+1},\quad N_i=\frac{x_{i+1}-x}{h},\quad N_{i+1}=\frac{x-x_i}{h},\quad u'(x)=\frac{u_{i+1}-u_i}{h}.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>元素子泛函为 <span class="tex-math tex-display">I_i=\int_{x_i}^{x_{i+1}}\Bigl[\frac{1}{2}(u')^2+u\Bigr]dx=\frac{(u_{i+1}-u_i)^2}{2h}+\frac{h}{2}(u_i+u_{i+1}).</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>边界条件 <span class="tex-math">u_0=u_4=0</span>。令未知量为 <span class="tex-math">u_1,u_2,u_3</span>，对总泛函求偏导为零，得到 <span class="tex-math tex-display">\begin{pmatrix}2&amp;-1&amp;0\\-1&amp;2&amp;-1\\0&amp;-1&amp;2\end{pmatrix}
\begin{pmatrix}u_1\\u_2\\u_3\end{pmatrix}
=\begin{pmatrix}-1/16\\-1/16\\-1/16\end{pmatrix}.</span> 解得 <span class="tex-math tex-display">u(0.25)=-\frac{3}{32},\qquad u(0.5)=-\frac{1}{8},\qquad u(0.75)=-\frac{3}{32}.</span></p>
</dd>
</dl>
</dd>
<dt><span>题 5.</span></dt>
<dd>
<p><strong>分子动力学</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对周期边界，最小像位移可写为 <span class="tex-math tex-display">\Delta r_{ij}=r_j-r_i-L\,\mathrm{round}\Bigl(\frac{r_j-r_i}{L}\Bigr),\qquad L=10.</span> 逐对计算距离并与 <span class="tex-math">r_c=3</span> 比较，只有 <span class="tex-math tex-display">B(7,1)\leftrightarrow E(6,2),\qquad D(8,4)\leftrightarrow E(6,2)</span> 两对需要考虑相互作用；其余粒子对的最小像距离均大于 3。因此 <span class="tex-math">A</span> 与 <span class="tex-math">C</span> 无相互作用对象，<span class="tex-math">B</span> 与 <span class="tex-math">E</span> 相互作用，<span class="tex-math">D</span> 与 <span class="tex-math">E</span> 相互作用，<span class="tex-math">E</span> 与 <span class="tex-math">B,D</span> 相互作用。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>速度 Verlet 的基本递推为 <span class="tex-math tex-display">r(t+\Delta t)=r(t)+v(t)\Delta t+\frac{F(t)}{2m}\Delta t^2,\qquad
v(t+\Delta t)=v(t)+\frac{F(t)+F(t+\Delta t)}{2m}\Delta t.</span> 流程为：初始化位置和速度；按周期边界与最小像约定计算力；更新位置；重新计算新位置处的力；更新速度；进入下一步。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>沿用第 (1) 问条件，初始时 <span class="tex-math">B</span> 只与 <span class="tex-math">E</span> 相互作用，<span class="tex-math">D</span> 也与 <span class="tex-math">E</span> 相互作用。对 <span class="tex-math">B</span> 粒子，<span class="tex-math">r_B-r_E=(1,-1)</span>，<span class="tex-math">F_B^{(0)}=(-1.125,1.125)</span>。因为 <span class="tex-math">v_B^{(0)}=0,\ m=1,\ \Delta t=0.1</span>，位置更新为 <span class="tex-math tex-display">r_B^{(1)}=r_B^{(0)}+\frac{F_B^{(0)}}{2}\Delta t^2=(6.994375,1.005625).</span> 为了按全体系速度 Verlet 重算新时刻的力，还需同步更新与 <span class="tex-math">B</span> 力有关的 <span class="tex-math">E</span> 粒子。初始时 <span class="tex-math">F_D^{(0)}\approx{}</span> <span class="tex-math">(-0.011673,-0.011673)</span>，<span class="tex-math">F_E^{(0)}\approx{}</span> <span class="tex-math">(1.136673,-1.113327)</span>，因而 <span class="tex-math">r_E^{(1)}\approx{}</span> <span class="tex-math">(6.005683,1.994433)</span>。用新位置和截断条件重新计算 <span class="tex-math">B</span> 受到 <span class="tex-math">E</span> 的力，得 <span class="tex-math">F_B^{(1)}\approx{}</span> <span class="tex-math">(-1.189138,1.189278)</span>。因此速度更新为 <span class="tex-math tex-display">v_B^{(1)}=v_B^{(0)}+\frac{F_B^{(0)}+F_B^{(1)}}{2}\Delta t\approx(-0.115707,0.115714).</span></p>
</dd>
</dl>
</dd>
<dt><span>题 6.</span></dt>
<dd>
<p><strong>机器学习</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>a. <span class="tex-math">\times</span>；b. <span class="tex-math">\checkmark</span>；c. <span class="tex-math">\times</span>；d. <span class="tex-math">\checkmark</span>；e. <span class="tex-math">\times</span>。</p>
<p>理由：神经网络既可用于监督学习，也可用于无监督学习，但普通前馈分类网络不是无监督学习的典型例子；增加模型复杂度通常会降低偏差但可能增大方差；梯度下降的梯度给出更新方向，学习率通常是超参数，不能简单由梯度自动给出；正则化用于约束模型复杂度、缓解过拟合；决策树分类希望划分后节点不纯度降低，而不是越大越好。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>单隐藏层网络结构为：输入层含 3 个变量 <span class="tex-math">x_1,x_2,x_3</span>，隐藏层含 4 个神经元 <span class="tex-math">h_1,\dots,h_4</span>，输出层含 2 个 Softmax 变量 <span class="tex-math">\hat{y}_1,\hat{y}_2</span>： <span class="tex-math tex-display">x\in\mathbb{R}^3,\quad h=\sigma(W_1x+b_1),\ W_1\in\mathbb{R}^{4\times3},\quad z=W_2h+b_2,\ W_2\in\mathbb{R}^{2\times4},\quad \hat{y}=\mathrm{softmax}(z).</span> 训练步骤为：准备带标签样本并初始化 <span class="tex-math">W_1,b_1,W_2,b_2</span>；前向传播计算 <span class="tex-math">\hat{y}</span>；用交叉熵等损失函数 <span class="tex-math">J</span> 衡量误差；反向传播求各参数梯度；用梯度下降或其变体更新参数；在训练集/验证集上重复迭代并评估分类准确率。</p>
</dd>
</dl>
</dd>
<dt><span>题 7.</span></dt>
<dd>
<p><strong>机器学习</strong></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>数据均值为 <span class="tex-math tex-display">\bar{y}=\frac{0.12+0.25+0.37+0.52+0.61+0.78+0.95}{7}\approx 0.514286.</span> 回归树中常用的根节点均方方差为 <span class="tex-math tex-display">\frac{1}{7}\sum_{i=1}^{7}(y_i-\bar{y})^2\approx 0.073682.</span> 若按无偏样本方差定义，则结果为 0.085962。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>三个分裂点的左右节点预测值与平方误差和为</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">分裂点</th>
<th style="text-align: center;"><span class="tex-math">\bar{y}_L</span></th>
<th style="text-align: center;"><span class="tex-math">\bar{y}_R</span></th>
<th style="text-align: center;">SSE</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">T\le 30^\circ\mathrm{C}</span></td>
<td style="text-align: center;">0.120000</td>
<td style="text-align: center;">0.580000</td>
<td style="text-align: center;">0.334400</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">T\le 70^\circ\mathrm{C}</span></td>
<td style="text-align: center;">0.246667</td>
<td style="text-align: center;">0.715000</td>
<td style="text-align: center;">0.139767</td>
</tr>
<tr>
<td style="text-align: center;"><span class="tex-math">T\le 110^\circ\mathrm{C}</span></td>
<td style="text-align: center;">0.374000</td>
<td style="text-align: center;">0.865000</td>
<td style="text-align: center;">0.171370</td>
</tr>
</tbody>
</table>
</div>
<p>因此最优分裂点为 <span class="tex-math">T\le 70^\circ\mathrm{C}</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>第一层回归树为：当 <span class="tex-math">T\le 70^\circ\mathrm{C}</span> 时预测 <span class="tex-math">\Delta L=0.246667</span>；当 <span class="tex-math">T&gt;70^\circ\mathrm{C}</span> 时预测 <span class="tex-math">\Delta L=0.715000</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>装袋法用有放回抽样构造多个大小为 7 的 bootstrap 训练集，并分别训练基学习器，最后对回归结果取平均。这样做能增加基学习器之间的差异，降低模型方差，并可利用未被抽中的袋外样本估计泛化误差。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>随机森林进一步在节点分裂时随机选择特征子集，使树之间相关性更低，因此通常比单棵树有更好的泛化能力和更稳定的预测结果。</p>
</dd>
</dl>
</dd>
</dl>
</div>
