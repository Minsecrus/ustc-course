---
title: "2024 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）及参考解答"
---

# 2024 年秋季学期计算物理（B）期末试卷（魏逸丰班）（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/physics/computational-physics/2024-fall-final) / [答案](/physics/computational-physics/2024-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2024-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（118 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2024-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原合集（第 21-24 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

### 题 1. 蒙特卡洛方法

<div class="exam-body" v-pre>
<p>取 <span class="tex-math">a=137,\ c=187,\ m=256,\ x_0=1</span>，用线性同余法产生伪随机数。令 <span class="tex-math tex-display">x_{n+1}=(ax_n+c)\bmod m,\qquad \xi_n=\frac{x_n}{m}.</span> 写出二维点列 <span class="tex-math">\{(\xi_n,\xi_{n+1})\}_{n\ge0}</span> 的生成方法，并给出前若干个点。</p>
<p><strong>【解答】</strong> 线性同余递推为 <span class="tex-math tex-display">x_{n+1}=(137x_n+187)\bmod 256,\qquad \xi_n=\frac{x_n}{256}.</span> 由 <span class="tex-math">x_0=1</span> 开始，前若干项为</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;"><span class="tex-math">n</span></th>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">7</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;"><span class="tex-math">x_n</span></td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">68</td>
<td style="text-align: center;">31</td>
<td style="text-align: center;">82</td>
<td style="text-align: center;">157</td>
<td style="text-align: center;">192</td>
<td style="text-align: center;">123</td>
<td style="text-align: center;">142</td>
</tr>
</tbody>
</table>
</div>
<p>因此二维点列的前若干个点为 <span class="tex-math tex-display">\Bigl(\frac{1}{256},\frac{68}{256}\Bigr),\ \Bigl(\frac{68}{256},\frac{31}{256}\Bigr),\ \Bigl(\frac{31}{256},\frac{82}{256}\Bigr),\ \Bigl(\frac{82}{256},\frac{157}{256}\Bigr),\ \dots</span> 因为 <span class="tex-math">c=187</span> 与 <span class="tex-math">256</span> 互素，且 <span class="tex-math">a-1=136</span> 可被 <span class="tex-math">4</span> 整除，该线性同余序列对模 <span class="tex-math">2^8</span> 满足满周期条件，周期为 <span class="tex-math">256</span>。生成二维数组时只需按递推依次生成 <span class="tex-math">x_n</span>，再把相邻归一化随机数组成点 <span class="tex-math">(\xi_n,\xi_{n+1})</span>。</p>
</div>

### 题 2. 蒙特卡洛方法

<div class="exam-body" v-pre>
<p>描述抽样与估计步骤。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>抽样指数分布 <span class="tex-math">f(x)=\lambda e^{-\lambda x},\ x\in[0,\infty),\ \lambda&gt;0</span>。</p>
<p><strong>【解答】</strong> 指数分布的分布函数为 <span class="tex-math">F(x)=\int_0^x\lambda e^{-\lambda t}dt=1-e^{-\lambda x}</span>。令 <span class="tex-math">F(x)=\xi</span>，其中 <span class="tex-math">\xi\sim U(0,1)</span>，得到反函数抽样公式 <span class="tex-math tex-display">x=-\frac1\lambda\ln(1-\xi).</span> 由于 <span class="tex-math">1-\xi</span> 与 <span class="tex-math">\xi</span> 同分布，实际计算中常写为 <span class="tex-math">x=-\dfrac1\lambda\ln\xi</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>重要抽样法：用第一问的指数随机数产生器求积分 <span class="tex-math">\displaystyle\int_0^{+\infty}x^{3/2}e^{-x}\,dx</span>。</p>
<p><strong>【解答】</strong> 令 <span class="tex-math">I=\int_0^\infty x^{3/2}e^{-x}dx</span>。用指数分布 <span class="tex-math">p_\lambda(x)=\lambda e^{-\lambda x}</span> 做重要抽样，则 <span class="tex-math tex-display">I=\int_0^\infty\frac{x^{3/2}e^{-x}}{\lambda e^{-\lambda x}}p_\lambda(x)\,dx=\mathbb{E}_{p_\lambda}\Bigl[\frac1\lambda X^{3/2}e^{-(1-\lambda)X}\Bigr].</span> 生成 <span class="tex-math">N</span> 个指数样本 <span class="tex-math">X_k</span> 后，估计量为 <span class="tex-math tex-display">\hat I_N=\frac1N\sum_{k=1}^N\frac1\lambda X_k^{3/2}e^{-(1-\lambda)X_k}.</span> 若取 <span class="tex-math">\lambda=1</span>，则 <span class="tex-math">X_k\sim e^{-x}</span>，估计量化为 <span class="tex-math">\hat I_N=\frac1N\sum_{k=1}^N X_k^{3/2}</span>。解析值可作为校验： <span class="tex-math tex-display">I=\Gamma\Bigl(\frac52\Bigr)=\frac{3\sqrt\pi}{4}.</span></p>
</dd>
</dl>
</div>

### 题 3. 蒙特卡洛方法

<div class="exam-body" v-pre>
<p>二维 Ising 模型中，设 <span class="tex-math">H(s)=-J\sum_{\langle i,j\rangle}s_is_j,\ P(s)\propto e^{-H(s)/(k_BT)}</span>。用 Metropolis 方法求总磁矩 <span class="tex-math">M=\sum_i s_i</span> 的期望。讨论配分函数 <span class="tex-math">Z</span> 未知是否会影响抽样。</p>
<p><strong>【解答】</strong> 二维 Ising 模型的目标分布可写为 <span class="tex-math tex-display">\pi(s)=\frac1Ze^{-H(s)/(k_BT)},\qquad H(s)=-J\sum_{\langle i,j\rangle}s_is_j.</span> Metropolis 抽样步骤为：</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>给定初始自旋构型 <span class="tex-math">s</span>，每个 <span class="tex-math">s_i=\pm1</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>随机选取一个格点 <span class="tex-math">i</span>，提出翻转 <span class="tex-math">s_i\to-s_i</span>，得到候选构型 <span class="tex-math">s'</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>只计算局部能量差 <span class="tex-math">\Delta H=H(s')-H(s)=2Js_i\sum_{j\in\mathrm{nn}(i)}s_j</span>。</p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>以概率 <span class="tex-math">A(s\to s')=\min\{1,e^{-\Delta H/(k_BT)}\}</span> 接受翻转；否则保持原构型。</p>
</dd>
<dt><span>(5)</span></dt>
<dd>
<p>热化后记录样本构型的总磁矩 <span class="tex-math">M(s)=\sum_i s_i</span>，用样本平均估计 <span class="tex-math">\langle M\rangle\approx\frac1N\sum_k M(s^{(k)})</span>。</p>
</dd>
</dl>
<p>配分函数 <span class="tex-math">Z</span> 未知不影响 Metropolis 抽样，因为接受率只用到概率比 <span class="tex-math tex-display">\frac{\pi(s')}{\pi(s)}=\frac{e^{-H(s')/(k_BT)}/Z}{e^{-H(s)/(k_BT)}/Z}=e^{-\Delta H/(k_BT)},</span> 归一化常数完全抵消。</p>
</div>

### 题 4. 数值微分方程

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>对 <span class="tex-math">\nabla^2u=f(x,y)</span>，设二维均匀直角网格步长为 <span class="tex-math">h_x,h_y</span>，写出二阶中心差分形式和五点差分格式。</p>
<p><strong>【解答】</strong> 对二维网格函数 <span class="tex-math">u_{i,j}</span>，二阶中心差分为 <span class="tex-math tex-display">u_{xx}(x_i,y_j)\approx\frac{u_{i+1,j}-2u_{i,j}+u_{i-1,j}}{h_x^2},\qquad
u_{yy}(x_i,y_j)\approx\frac{u_{i,j+1}-2u_{i,j}+u_{i,j-1}}{h_y^2}.</span> 因而 <span class="tex-math tex-display">\frac{u_{i+1,j}-2u_{i,j}+u_{i-1,j}}{h_x^2}+\frac{u_{i,j+1}-2u_{i,j}+u_{i,j-1}}{h_y^2}=f_{i,j}.</span> 若 <span class="tex-math">h_x=h_y=h</span>，得到五点差分格式 <span class="tex-math tex-display">\frac{u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1}-4u_{i,j}}{h^2}=f_{i,j},</span> 或 <span class="tex-math">u_{i,j}=\dfrac14\bigl(u_{i+1,j}+u_{i-1,j}+u_{i,j+1}+u_{i,j-1}-h^2f_{i,j}\bigr)</span>。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>比较有限差分法和有限元法的异同。</p>
<p><strong>【解答】</strong> 有限差分法直接用差商近似微分算子，推导和程序实现简单，适合规则区域、规则网格和简单边界；不足是复杂几何、非均匀材料和复杂边界条件处理不灵活。有限元法从弱形式或变分形式出发，在单元上选取基函数并组装整体矩阵，适合复杂区域、非均匀网格和多种边界条件；不足是网格剖分、基函数选择和矩阵组装更复杂。</p>
</dd>
</dl>
</div>

### 题 5. 分子动力学

<div class="exam-body" v-pre>
<p>设二维正方形周期元胞边长为 <span class="tex-math">L=10</span>，均匀划分为 <span class="tex-math">10\times10</span> 个小格，每个小格中心放置一个粒子，目标粒子为右下角粒子。考虑最小像力约定和周期性边界条件，截断距离为 <span class="tex-math">r_c=3</span>。判断目标粒子和哪些粒子有相互作用，并写出 Verlet 方法。</p>
<p><strong>【解答】</strong> 设目标粒子在右下角格心。由于盒长 <span class="tex-math">L=10</span>、格距为 <span class="tex-math">1</span>，在最小像约定下，其他粒子相对目标粒子的最小像位移可写为整数对 <span class="tex-math">(p,q)</span>。截断条件为 <span class="tex-math">p^2+q^2&lt;3^2,\ (p,q)\ne(0,0)</span>。满足条件的相对位移为 <span class="tex-math tex-display">(\pm1,0),(0,\pm1),\ (\pm1,\pm1),\ (\pm2,0),(0,\pm2),\ (\pm2,\pm1),(\pm1,\pm2),\ (\pm2,\pm2).</span> 共 <span class="tex-math">4+4+4+8+4=24</span> 个粒子与目标粒子相互作用。若采用 <span class="tex-math">r\le r_c</span> 的截断约定，则还会包括 <span class="tex-math">(\pm3,0),(0,\pm3)</span>，总数变为 <span class="tex-math">28</span>。</p>
<p>速度 Verlet 方法可写为 <span class="tex-math tex-display">r_i(t+\Delta t)=r_i(t)+v_i(t)\Delta t+\tfrac12a_i(t)\Delta t^2,</span> 先由新位置计算 <span class="tex-math">F_i(t+\Delta t)</span> 和 <span class="tex-math">a_i(t+\Delta t)=F_i(t+\Delta t)/m_i</span>，再更新速度 <span class="tex-math tex-display">v_i(t+\Delta t)=v_i(t)+\tfrac12[a_i(t)+a_i(t+\Delta t)]\Delta t.</span> 若使用位置 Verlet，也可写成 <span class="tex-math">r_i(t+\Delta t)=2r_i(t)-r_i(t-\Delta t)+a_i(t)\Delta t^2</span>。</p>
</div>

### 题 6. 机器学习

<div class="exam-body" v-pre>
<p>判断下列操作可以改善欠拟合还是过拟合：增大正则化系数、减小正则化系数、增加训练样本、添加新特征、增大模型复杂度。</p>
<p><strong>【解答】</strong> 各操作对应的主要作用为</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">操作</th>
<th style="text-align: left;">主要改善的问题</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">增大正则化系数</td>
<td style="text-align: left;">过拟合</td>
</tr>
<tr>
<td style="text-align: left;">减小正则化系数</td>
<td style="text-align: left;">欠拟合</td>
</tr>
<tr>
<td style="text-align: left;">增加训练样本</td>
<td style="text-align: left;">过拟合</td>
</tr>
<tr>
<td style="text-align: left;">添加新特征</td>
<td style="text-align: left;">欠拟合</td>
</tr>
<tr>
<td style="text-align: left;">增大模型复杂度</td>
<td style="text-align: left;">欠拟合</td>
</tr>
</tbody>
</table>
</div>
<p>理由是：过拟合通常表现为模型方差过大、训练误差低但测试误差高，因此可通过更强正则化或更多训练样本降低方差；欠拟合通常表现为模型表达能力不足、训练误差和测试误差都较高，因此可通过减弱正则化、添加有效特征或增大模型复杂度降低偏差。</p>
</div>

### 题 7. 机器学习

<div class="exam-body" v-pre>
<p>给定 <span class="tex-math">x,w_1,w_2,w_3,b_1,b_2,b_3,y</span>，网络结构取为一维前馈链 <span class="tex-math tex-display">x\longrightarrow a^{[1]}\longrightarrow a^{[2]}\longrightarrow\hat y,</span> 其中隐藏层 <span class="tex-math">g(z)=\dfrac{1}{1+e^{-z}}</span>，输出层 <span class="tex-math">f(z)=z</span>，误差函数 <span class="tex-math">J=\dfrac12(\hat y-y)^2</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>求隐藏层和输出层的值 <span class="tex-math">a^{[1]},a^{[2]},\hat y</span>。</p>
<p><strong>【解答】</strong> 记 <span class="tex-math tex-display">z^{[1]}=w_1x+b_1,\quad a^{[1]}=g(z^{[1]}),\quad z^{[2]}=w_2a^{[1]}+b_2,\quad a^{[2]}=g(z^{[2]}),</span> <span class="tex-math tex-display">z^{[3]}=w_3a^{[2]}+b_3,\quad \hat y=f(z^{[3]})=z^{[3]}.</span> 因此 <span class="tex-math tex-display">a^{[1]}=\frac{1}{1+e^{-(w_1x+b_1)}},\qquad a^{[2]}=\frac{1}{1+e^{-(w_2a^{[1]}+b_2)}},\qquad \hat y=w_3a^{[2]}+b_3.</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>写出反向传播的表达式，并说明其中超参数 <span class="tex-math">\alpha</span> 是什么。</p>
<p><strong>【解答】</strong> 反向传播就是从损失函数开始，按链式法则由输出层向输入层逐层计算梯度。令 <span class="tex-math">\delta^{[3]}=\partial J/\partial z^{[3]},\ \delta^{[2]}=\partial J/\partial z^{[2]},\ \delta^{[1]}=\partial J/\partial z^{[1]}</span>，先求 <span class="tex-math">\delta^{[3]}</span>，再求 <span class="tex-math">\delta^{[2]}</span>，最后求 <span class="tex-math">\delta^{[1]}</span>，并由这些量得到各权重和偏置的梯度。超参数 <span class="tex-math">\alpha</span> 是学习率，用于控制梯度下降更新步长：<span class="tex-math">\theta\leftarrow\theta-\alpha\,\partial J/\partial\theta</span>。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>计算 <span class="tex-math">J</span> 对 <span class="tex-math">\hat y,a^{[2]},a^{[1]}</span> 的偏导：<span class="tex-math">\dfrac{\partial J}{\partial\hat y},\dfrac{\partial J}{\partial a^{[2]}},\dfrac{\partial J}{\partial a^{[1]}}</span>。</p>
<p><strong>【解答】</strong> 由于 <span class="tex-math">J=\frac12(\hat y-y)^2</span>，有 <span class="tex-math tex-display">\frac{\partial J}{\partial\hat y}=\hat y-y,\qquad \frac{\partial J}{\partial a^{[2]}}=(\hat y-y)w_3,</span> <span class="tex-math tex-display">\frac{\partial J}{\partial a^{[1]}}=(\hat y-y)w_3\,g'(z^{[2]})\,w_2=(\hat y-y)w_3w_2a^{[2]}(1-a^{[2]}).</span></p>
</dd>
<dt><span>(4)</span></dt>
<dd>
<p>计算 <span class="tex-math">J</span> 对 <span class="tex-math">w_1,w_2,w_3,b_1,b_2,b_3</span> 的偏导。</p>
<p><strong>【解答】</strong> 因 <span class="tex-math">f(z)=z</span>，有 <span class="tex-math">\delta^{[3]}=\hat y-y</span>。输出层参数梯度为 <span class="tex-math tex-display">\frac{\partial J}{\partial w_3}=\delta^{[3]}a^{[2]},\qquad \frac{\partial J}{\partial b_3}=\delta^{[3]}.</span> 第二层隐藏层误差项为 <span class="tex-math">\delta^{[2]}=\delta^{[3]}w_3g'(z^{[2]})=(\hat y-y)w_3a^{[2]}(1-a^{[2]})</span>，因而 <span class="tex-math tex-display">\frac{\partial J}{\partial w_2}=\delta^{[2]}a^{[1]},\qquad \frac{\partial J}{\partial b_2}=\delta^{[2]}.</span> 第一层隐藏层误差项为 <span class="tex-math">\delta^{[1]}=\delta^{[2]}w_2g'(z^{[1]})=\delta^{[2]}w_2a^{[1]}(1-a^{[1]})</span>，所以 <span class="tex-math tex-display">\frac{\partial J}{\partial w_1}=\delta^{[1]}x,\qquad \frac{\partial J}{\partial b_1}=\delta^{[1]}.</span></p>
</dd>
</dl>
</div>
