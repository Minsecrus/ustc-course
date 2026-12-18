---
title: "2024 年秋季学期理论力学第一次期中试卷（袁业飞班）"
---

# 2024 年秋季学期理论力学第一次期中试卷（袁业飞班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/theoretical-mechanics/2024-fall-midterm1-yyf-answers) / [试题+答案](/physics/theoretical-mechanics/2024-fall-midterm1-yyf-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2024-fall-midterm1-yyf.pdf) · [⬇️ 下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2024-fall-midterm1-yyf.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2024-fall-midterm1-yyf/2024-fall-midterm1-yyf.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2024-fall-midterm1-yyf-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2024-fall-midterm1-yyf-2.pdf)

</div>

## 一、变分法与莫陪督原理（25 分）

<div class="exam-body" v-pre>
<p>莫陪督原理说给定空间中的两个点 <span class="tex-math">A</span> 和 <span class="tex-math">B</span>，能量（守恒）为 <span class="tex-math">E</span> 的粒子的轨道由以下的作用量取极值决定； <span class="tex-math tex-display">S=\int_A^B p(x,y,z)\,\mathrm{d}s=\int_A^B\sqrt{2m\bigl(E-V(x,y,z)\bigr)}\,\mathrm{d}s</span> 其中 <span class="tex-math">V</span> 为粒子的势能，<span class="tex-math">s</span> 为粒子轨道的长度. 考虑粒子在万有引力场中的抛体运动，其中 <span class="tex-math">x</span> 为水平坐标，<span class="tex-math">y</span> 为垂向坐标（垂直向上），粒子的势能函数为 <span class="tex-math">V=mgy</span>. 试根据变分原理 <span class="tex-math">\delta S=0</span>，得到欧拉-拉格朗日方程以及轨道满足的方程，进一步积分得到粒子的运动轨道.</p>
</div>

## 二、最小作用量原理（25 分）

<div class="exam-body" v-pre>
<p>讨论相空间中的最小作用量原理. 相空间就是由系统的广义坐标 <span class="tex-math">(q_\alpha)</span> 和正则动量 <span class="tex-math">(p_\alpha)</span> 张成的 <span class="tex-math">2s</span> 为流形（空间）. 假定系统的哈密顿量为 <span class="tex-math">H=H(q_\alpha,p_\alpha,t)</span>，引入如下作用量： <span class="tex-math tex-display">S[q_\alpha,p_\alpha]\equiv\int_{t_0}^{t_1}(\dot q_\alpha p_\alpha-H)\,\mathrm{d}t</span> 即 <span class="tex-math">S[q_\alpha,p_\alpha]</span> 是定义在向空间的泛函. 分别对 <span class="tex-math">q_\alpha,p_\alpha</span> 变分： <span class="tex-math tex-display">q_\alpha\to q_\alpha+\delta q_\alpha,\qquad p_\alpha\to p_\alpha+\delta p_\alpha</span> 这里 <span class="tex-math">\delta q_\alpha</span> 与 <span class="tex-math">\delta p_\alpha</span> 是独立的. 系统的初值和终值条件分别为 <span class="tex-math">\delta q_\alpha(t_0)=0</span>, <span class="tex-math">\delta q_\alpha(t_1)=0</span>. 试根据最小作用量原理推导出系统的动力学方程. 请问：为什么我们不需要 <span class="tex-math">\delta p_\alpha(t_0)=0</span>, <span class="tex-math">\delta p_\alpha(t_1)=0</span> 这样的初值和终值条件？</p>
</div>

## 三、拉格朗日力学（25 分）

<div class="exam-body" v-pre>
<p>讨论行星在球对称太阳引力场中的运动. 在牛顿力学框架内，为了模拟广义相对论效应，Paczynski &amp; Witta (1980) 提出著名的牛顿势： <span class="tex-math tex-display">V(r)=-\frac{GM_\odot}{r-R_s}</span> 其中 <span class="tex-math">R_s\equiv 2GM_\odot/c^2</span> 为太阳的 Schwarzschild 半径.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出行星的拉格朗日量，并根据欧拉-拉格朗日方程得到行星运动的动力学方程；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>得到所有的首积分（运动积分），以及径向运动的等效势，大致画出角动量不为零时等效势的示意图.</p>
</dd>
</dl>
</div>

## 四、运动积分与对称性（25 分）

<div class="exam-body" v-pre>
<p>一维谐振子的拉格朗日量为： <span class="tex-math tex-display">L=\frac12 m\dot x^2-\frac12 m\omega^2x^2</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>验证在如下的双参数 <span class="tex-math">(A,B)</span> 变换下， <span class="tex-math tex-display">x'=x+A\sin\omega t+B\cos\omega t</span> 系统的作用量不变（对称性！）；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用以上发现的对称定找到系统的两个运动积分，并解释他们的物理含义；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用以上的两个运动积分，写出谐振子的解：<span class="tex-math">x=x(t)</span>.</p>
</dd>
</dl>
</div>
