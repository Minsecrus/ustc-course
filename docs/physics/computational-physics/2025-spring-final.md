---
title: "2025 年春季学期计算物理（B）期末试卷（张志勇班）"
---

# 2025 年春季学期计算物理（B）期末试卷（张志勇班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/computational-physics/2025-spring-final-answers) / [试题+答案](/physics/computational-physics/2025-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/pdf/2025-spring-final.pdf) · [⬇️ 下载 PDF（111 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/computational-physics/pdf/2025-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/latex/2025-spring-final/2025-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/2025-spring-final.pdf) · [🗂️ 原合集（第 25-29 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/computational-physics/raw/computational-physics-b-final-collection-2021-2025.pdf)

</div>

## 一、蒙特卡洛抽样（10 分，每题 5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>利用线性同余法生成随机数序列，参数 <span class="tex-math">a=5,c=3,m=32</span>，初始值 <span class="tex-math">x_0=6</span>，写出前三个数 <span class="tex-math">\xi_1,\xi_2,\xi_3</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑 Metropolis 方法生成正态分布序列： <span class="tex-math tex-display">f(x)=\frac{1}{\sqrt{2\pi}}\mathrm{e}^{-\frac{x^2}{2}}.</span> 初始值取 <span class="tex-math">x_0</span>，试探区间 <span class="tex-math">[x_i-\delta,x_i+\delta]</span>，<span class="tex-math">\delta=2</span>. 利用 (1) 生成的随机数 <span class="tex-math">\xi_1</span> 进行试探，<span class="tex-math">\xi_2</span> 决定是否接受.</p>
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
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用第一类舍选法进行抽样，写出抽样步骤或画出流程图；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>将第一类舍选法的对象推广到 <span class="tex-math">f(x)=nx^{n-1},\ x\in[0,1]</span>. 证明：抽取的对象可以写为 <span class="tex-math">\eta=\max(\xi_1,\cdots,\xi_n)</span>，其中 <span class="tex-math">\xi_i\in[0,1]</span> 是随机数，<span class="tex-math">i=1,2,\cdots n</span>.</p>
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
</dd>
<dt><span>2.</span></dt>
<dd>
<p>已知方程的解析解为 <span class="tex-math">u(x)=x^2</span>，计算 <span class="tex-math">x=\dfrac12</span> 处数值解与解析解之间的误差. 若步长改为 <span class="tex-math">h=\dfrac13</span>，误差是否有变化？说明原因.</p>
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
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出每个元素内的子泛函；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求总泛函的泛函极值，以此写出节点的函数值 <span class="tex-math">u(0.25),u(0.5),u(0.75)</span>.</p>
</dd>
</dl>
</div>

## 五、分子动力学（25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对于微正则系综进行分子动力学模拟，写出速度 Verlet 算法中位置与速度的递推公式；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑二维平面内的分子动力学模拟，平面尺寸为 <span class="tex-math">10\times10</span>，分为 100 个小格. 两个粒子分别位于 <span class="tex-math">A(2,3)</span> 和 <span class="tex-math">B(3,4)</span>，且初始速度均为 0. 假设粒子质量为 1，粒子间相互作用为 Lennard-Jones 势，参数设为 <span class="tex-math">\varepsilon=\sigma=1</span>. 取时间步长为 <span class="tex-math">\Delta t=0.1</span>，求一步之后 <span class="tex-math">B</span> 的位置与速度.</p>
<p><span>LJ 势下两个粒子 <span class="tex-math">i,j</span> 之间 <span class="tex-math">i</span> 的受力在 <span class="tex-math">x</span> 方向上的分量可以写为：</span> <span class="tex-math tex-display">F_{i,x}=48(x_i-x_j)\left(\frac{\varepsilon}{\sigma^2}\right)\left[\left(\frac{\sigma}{r_{ij}}\right)^{14}-\frac12\left(\frac{\sigma}{r_{ij}}\right)^{8}\right].</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>在考虑下面基团的相互作用时，记 C<span class="tex-math">_\alpha</span> 原子为’marker’ 原子. 比较’marker’ 原子之间的距离与截断距离，判断是否需要考虑基团之间的相互作用. 这种操作可能带来什么问题？如何解决？</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/computational-physics/2025-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>分子动力学模拟 (MD) 与蒙特卡洛模拟 (MC) 是两种不同的模拟方式，有各自的优缺点. 考虑一种结合 MD 与 MC 的模拟方式：在进行一个时间步长的 MD 后，利用 Metropolis 方法判断是否接受这一步，再进行下一步 MD. 试与 MD 和 MC 的特点比较，写出这种模拟可能存在的优点与缺点.</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>为什么在现实的分子动力学模拟中常常将时间步长设置为 1 fs？实验中，往往通过“增加”氢原子质量来增加时间步长，这么做的依据是什么？</p>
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
</dd>
<dt><span>3.</span></dt>
<dd>
<p>下图体现了机器学习中的核心原则，试对此做出解释，并阐述集成学习的优势.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/computational-physics/2025-spring-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p><span>注：原试卷上没有标明 Test Set 和 Training Set，只标注了 Bias 和 Variance.</span></p>
</div>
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
</dd>
</dl>
</div>
