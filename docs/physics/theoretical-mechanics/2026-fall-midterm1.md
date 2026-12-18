---
title: "2026 年秋季学期理论力学第一次期中试卷（杨睿智班）"
---

# 2026 年秋季学期理论力学第一次期中试卷（杨睿智班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2026-fall-midterm1.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2026-fall-midterm1.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2026-fall-midterm1/2026-fall-midterm1.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2026-fall-midterm1.pdf)

</div>

<div class="exam-body" v-pre>
<p>考试形式：开卷。</p>
<p>说明：本试卷为整理人在考试时誊抄所得，故其语言表述与原卷保持一致。</p>
</div>

## 1变分法（25分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>（10分）在二维平直平面上，若采用笛卡尔坐标：<span class="tex-math">(x,y)</span>，则两点之间的距离公式为：<span class="tex-math">\mathrm{d}s^2=\mathrm{d}x^2+\mathrm{d}y^2</span>。试求给定两点之间的最短路径。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>（15分）在二维球面上，采用球面坐标 <span class="tex-math">(\theta,\phi)</span>，则两点之间的距离公式为：<span class="tex-math">\mathrm{d}s^2=\mathrm{d}\theta^2+\sin^2\theta\,\mathrm{d}\phi^2</span>。试求给定两点之间的最短路径。（提示：由于对称性，不妨取其中一点为 <span class="tex-math">(0,0)</span>。）</p>
</dd>
</dl>
</div>

## 2哈密顿原理（25分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>（10分）证明对于等时变分，微分和变分可以交换顺序，即 <span class="tex-math">\mathrm{d}(\delta q_\alpha)=\delta(\mathrm{d}q_\alpha)</span>。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>（15分）由哈密顿原理推导出欧拉拉格朗日方程。</p>
</dd>
</dl>
</div>

## 3拉格朗日力学（25分）

<div class="exam-body" v-pre>
<p>如图 1 所示的球面摆：质点的质量为 <span class="tex-math">m</span>，摆长为 <span class="tex-math">\ell</span>，重力加速度为 <span class="tex-math">g</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2026-fall-midterm1-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1：球面摆</p>
</div>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>（5分）采用球面坐标 <span class="tex-math">(\theta,\phi)</span>，试写出球面摆的拉格朗日量（<span class="tex-math">L</span>）。</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>（10分）根据欧拉—拉格朗日方程，推导出系统的动力学方程。</p>
</dd>
<dt><span>(c)</span></dt>
<dd>
<p>（10分）根据拉格朗日函数的形式找出该系统存在的运动积分（守恒量）。</p>
</dd>
</dl>
</div>

## 4诺特定理（25分）

<div class="exam-body" v-pre>
<p>诺特定理：对于连续变换 <span class="tex-math">q_\alpha\to q_\alpha+\delta q_\alpha</span>，若体系的拉格朗日量仅改变一个函数对于时间的全导数 <span class="tex-math">L\to L+\delta L</span>，<span class="tex-math">\delta L=\frac{\mathrm{d}J}{\mathrm{d}t}</span>，则体系的运动方程不变，称这种变换为对称变换，存在相应的守恒量 <span class="tex-math">Q=\frac{\partial L}{\partial\dot{q}_\alpha}\delta q_\alpha-J</span>。</p>
<p>现考察如下系统，质量为 <span class="tex-math">m</span>，带电量为 <span class="tex-math">e</span> 的电荷在均匀磁场中运动，磁场方向为 <span class="tex-math">z</span> 方向，磁场强度为 <span class="tex-math">B</span>，则该电荷的拉格朗日量为： <span class="tex-math tex-display">L=\frac{1}{2}m\left(\dot{x}^2+\dot{y}^2+\dot{z}^2\right)+\frac{eB}{2c}\left(x\dot{y}-y\dot{x}\right)</span></p>
<dl class="exam-list">
<dt><span>(a)</span></dt>
<dd>
<p>（15分）说明该系统沿着任一方向平行移动都保持不变，并找到相应的守恒量；（提示：对于沿任意方向 <span class="tex-math">(\alpha,\beta,\gamma)</span> 的移动，<span class="tex-math">(\delta x,\delta y,\delta z)=(\alpha,\beta,\gamma)\,\varepsilon</span>）</p>
</dd>
<dt><span>(b)</span></dt>
<dd>
<p>（10分）说明该系统存在沿着 <span class="tex-math">z</span> 轴转动的对称性，并找到相应的守恒量。（提示：对于沿 <span class="tex-math">z</span> 轴转动，<span class="tex-math">x'=x\cos\varepsilon+y\sin\varepsilon</span>，<span class="tex-math">y'=-x\sin\varepsilon+y\cos\varepsilon</span>，其中 <span class="tex-math">\varepsilon</span> 为小量）</p>
</dd>
</dl>
</div>
