---
title: "2021 年秋季学期理论力学第一次期中试卷（袁业飞班）"
---

# 2021 年秋季学期理论力学第一次期中试卷（袁业飞班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2021-fall-midterm1-yyf.pdf) · [⬇️ 下载 PDF（70 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2021-fall-midterm1-yyf.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2021-fall-midterm1-yyf/2021-fall-midterm1-yyf.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2021-fall-midterm1-yyf.pdf)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>考试时间：2021 年 10 月 22 日，9:45–11:45（120 分钟）</p>
</div>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2021-fall-midterm1-yyf-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1：第 1 题和第 3 题：最小回转面和转动参考系中的运动。</p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><strong>变分法（25 分）。</strong>讨论经典的最小回转面问题。在 <span class="tex-math">x</span>–<span class="tex-math">y</span> 平面寻找连接两个固定点 <span class="tex-math">(0,y_0)</span> 和 <span class="tex-math">(x_1,y_1)</span> 的平面曲线：<span class="tex-math">y=y(x)</span>，让该曲线绕 <span class="tex-math">x</span> 轴旋转，形成的曲面的面积最小。试根据变分原理，得到该平面曲线的函数形式。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><strong>最小作用量原理（25 分）。</strong>考虑某一维物理系统的运动。如果系统的物理状态由该质点的位置、速度和加速度决定（注意：仅仅是假定！考完就忘掉。），即系统的拉格朗日量为：<span class="tex-math">L=L(x(t),\dot x(t),\ddot x(t))</span>，定义系统的作用量 <span class="tex-math">S[x(t)]</span> 为： <span class="tex-math tex-display">\begin{equation}
S[x(t)]=\int_{t_1}^{t_2}L(x(t),\dot x(t),\ddot x(t))\,dt
\end{equation}</span> 试根据最小作用量原理 <span class="tex-math">\delta S=0</span>，得到系统的动力学方程，即新的欧拉-拉格朗日方程。在等时变分过程中，在 <span class="tex-math">t_1,t_2</span> 处的 <span class="tex-math">x(t),\dot x(t)</span> 保持不变，即：<span class="tex-math">\delta x(t_1)=\delta x(t_2)=\delta\dot x(t_1)=\delta\dot x(t_2)=0</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><strong>拉格朗日力学（25 分）。</strong>在无摩擦的光滑水平面内有一半径为 <span class="tex-math">R</span>、圆心固定的圆盘，以角速度 <span class="tex-math">\omega</span> 绕圆心转动，在转盘边缘挂了一长度为 <span class="tex-math">l</span>、质量可以忽略的轻杆，杆的末端挂了一质量为 <span class="tex-math">m</span> 的小球（像个单摆）。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>写出小球 <span class="tex-math">m</span> 的拉格朗日量；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>通过欧拉-拉格朗日方程，讨论在随着圆盘一起转动的参考系中，该小球的运动可以等价于在加速度为 <span class="tex-math">g=\omega^2R</span> 的引力场中的运动（等效原理！）。</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><strong>运动积分（25 分）。</strong>带电粒子在均匀磁场中做螺旋线运动。假设带电粒子的质量为 <span class="tex-math">m</span>，电荷为 <span class="tex-math">q</span>。磁场沿着 <span class="tex-math">z</span> 方向，磁场强度为 <span class="tex-math">B</span>，采用柱坐标系 <span class="tex-math">(r,\theta,z)</span>，静磁场可以用磁矢量势 <span class="tex-math">\vec A(r,\theta,z)</span> 代替，比如在本问题中，取：<span class="tex-math">A_r=A_z=0</span>，<span class="tex-math">A_\theta=\frac12 Br</span>。电荷在磁场中的势能为：<span class="tex-math">-\frac{q}{c}\vec v\cdot\vec A</span>，其中 <span class="tex-math">\vec v</span> 为电荷的速度。</p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>验证 <span class="tex-math">\vec B=\vec\nabla\times\vec A</span>；</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>写出电荷的拉格朗日量，并代入欧拉-拉格朗日方程得到运动方程；</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>试找出电荷在均匀磁场中运动时的三个首积分常数，即三个含广义速度的积分常数。</p>
</dd>
</dl>
<p>附：柱坐标中的旋度公式。 <span class="tex-math tex-display">\begin{equation}
\vec B=\vec\nabla\times\vec A=\left(\frac1r\frac{\partial A_z}{\partial\theta}-\frac{\partial A_\theta}{\partial z}\right)\vec e_r+\left(\frac{\partial A_r}{\partial z}-\frac{\partial A_z}{\partial r}\right)\vec e_\theta+\frac1r\left(\frac{\partial(rA_\theta)}{\partial r}-\frac{\partial A_r}{\partial\theta}\right)\vec e_z
\end{equation}</span></p>
</dd>
</dl>
</div>
