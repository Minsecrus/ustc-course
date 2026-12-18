---
title: "2020 年秋季学期理论力学期末试卷（袁业飞班）"
---

# 2020 年秋季学期理论力学期末试卷（袁业飞班）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2020-fall-final-yyf.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2020-fall-final-yyf.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2020-fall-final-yyf/2020-fall-final-yyf.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2020-fall-final-yyf.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>质量、电量分别为 <span class="tex-math">m,q</span> 的电荷在给定的电磁场中运动时的广义势能为：<span class="tex-math">V=q\phi(\vec r,t)-q\,\vec v\cdot\vec A(\vec r,t)</span>，其中 <span class="tex-math">\phi(\vec r,t)</span>，<span class="tex-math">\vec A(\vec r,t)</span> 分别为标量势和矢量势，对应的电磁场分别为：<span class="tex-math">\vec E=-\vec\nabla\phi-\partial_t\vec A</span>；<span class="tex-math">\vec B=\vec\nabla\times\vec A</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试求系统的哈密定量 <span class="tex-math">H\big(\vec r,\vec p;\vec A(\vec r,t),\phi(\vec r,t)\big)</span>，其中 <span class="tex-math">\vec A(\vec r,t)</span>，<span class="tex-math">\phi(\vec r,t)</span> 为外场；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试根据正则方程求带电粒子在电磁场中的运动方程。</p>
</dd>
</dl>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>电磁势 <span class="tex-math">\phi(\vec r,t)</span>，<span class="tex-math">\vec A(\vec r,t)</span> 在如下的变换（规范变换）下保持电场和磁场（<span class="tex-math">\vec E,\vec B</span>）不变：<span class="tex-math">\vec A'=\vec A+\vec\nabla\psi</span>，<span class="tex-math">\phi'=\phi-\partial_t\psi</span>，其中 <span class="tex-math">\psi(\vec r,t)</span> 为任一函数。在规范变换下，带电粒子的哈密顿量将发生变化（因为它是以电磁势作为外场，而不是直接以电磁场作为外场）。试说明规范变换等价于如下形式的正则变换：<span class="tex-math">\vec r'=\vec r</span>，<span class="tex-math">\vec p'=\vec p+q\vec\nabla\psi</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>证明以上相空间坐标变换的确是正则变换；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出该正则变化的母函数（生成函数）；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>写出新的哈密顿函数 <span class="tex-math">\widetilde H\big(\vec r',\vec p';\vec A(\vec r,t),\phi(\vec r,t)\big)</span>。</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>讨论行星的运动。一质量为 <span class="tex-math">m</span> 的质点在引力势 <span class="tex-math">V(r)=-\dfrac{k}{r}\ (k&gt;0)</span> 中做束缚态平面轨道运动 <span class="tex-math">(E&lt;0)</span>，根据对称性，采用极坐标 <span class="tex-math">(r,\theta)</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>作用量 <span class="tex-math">I_r,I_\theta</span> 分别定义为：<span class="tex-math">I_r\equiv\oint p_r(r)\,\mathrm{d}r</span>；<span class="tex-math">I_\theta\equiv\oint p_\theta(\theta)\,\mathrm{d}\theta</span>，环路积分沿着轨道积分。试根据位力（Virial）定理证明：<span class="tex-math">I_r+I_\theta=\oint k/r\,\mathrm{d}t</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>试根据求解哈密顿-雅克比方程，求解哈密度主函数 <span class="tex-math">W(r,\theta)=W_r(r)+W_\theta(\theta)</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>根据哈密顿主函数 <span class="tex-math">W_r(r),W_\theta(\theta)</span>，计算相应的作用量 <span class="tex-math">I_r,I_\theta</span>（你可能用到的公式：<span class="tex-math tex-display">\int_{x_{\min}}^{x_{\max}}\frac{\sqrt{-a+2bx-x^2}}{x}\,\mathrm{d}x=\pi\big(b-\sqrt a\big),</span>其中积分上下限为被积函数的两个根）。</p>
</dd>
</dl>
</dd>
</dl>
<div class="center">
<p><strong>附录：可能用到的公式</strong></p>
</div>
<p>欧拉-拉格朗日方程：<span class="tex-math">\dfrac{\,\mathrm{d}}{\,\mathrm{d}t}\Big(\dfrac{\partial L}{\partial\dot q_\alpha}\Big)-\dfrac{\partial L}{\partial q_\alpha}=0</span>；哈密顿正则方程：<span class="tex-math">\dot q_\alpha=\dfrac{\partial H}{\partial p_\alpha}</span>，<span class="tex-math">\dot p_\alpha=-\dfrac{\partial H}{\partial q_\alpha}</span></p>
<p>泊松括号的定义：<span class="tex-math">[f(q_\alpha,p_\alpha;t),g(q_\alpha,p_\alpha;t)]\equiv\sum_\alpha\Big(\dfrac{\partial f}{\partial q_\alpha}\dfrac{\partial g}{\partial p_\alpha}-\dfrac{\partial f}{\partial p_\alpha}\dfrac{\partial g}{\partial q_\alpha}\Big)</span></p>
<p>总角度速度 <span class="tex-math">\vec\omega</span> 在本体坐标系（随动惯性系）中的分量： <span class="tex-math tex-display">\omega_x=\dot\varphi\sin\theta\sin\psi+\dot\theta\cos\psi;\quad
\omega_y=\dot\varphi\sin\theta\cos\psi-\dot\theta\sin\psi;\quad
\omega_z=\dot\varphi\cos\theta+\dot\psi</span> 刚体运动的欧拉方程： <span class="tex-math tex-display">I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3=N_1,\quad
I_2\dot\omega_2-(I_3-I_1)\omega_3\omega_1=N_2,\quad
I_3\dot\omega_3-(I_1-I_2)\omega_1\omega_2=N_3</span> 正则变换（第一类母函数）： <span class="tex-math tex-display">\,\mathrm{d}F_1(q,Q,t)=p\,\mathrm{d}q-P\,\mathrm{d}Q+\frac{\partial F_1}{\partial t}\,\mathrm{d}t</span> 哈密顿-雅克比方程：<span class="tex-math">\dfrac{\partial}{\partial t}S(q_\alpha,t)+H\Big(q_\alpha,\dfrac{\partial S}{\partial q_\alpha},t\Big)=0</span> <span class="tex-math tex-display">S=-Et+W(q_\alpha)+A,\quad H\Big(q_\alpha,\frac{\partial W}{\partial q_\alpha}\Big)=E</span> 在笛卡尔坐标系 <span class="tex-math">(x,y,z)</span>，柱坐标系 <span class="tex-math">(r,\phi,z)</span> 以及球坐标系 <span class="tex-math">(r,\theta,\phi)</span> 中两点之间的距离分别为： <span class="tex-math tex-display">\,\mathrm{d}s^2=\,\mathrm{d}x^2+\,\mathrm{d}y^2+\,\mathrm{d}x^2=\,\mathrm{d}r^2+r^2\,\mathrm{d}\phi^2+\,\mathrm{d}z^2=\,\mathrm{d}r^2+r^2\,\mathrm{d}\theta^2+r^2\sin^2\theta\,\mathrm{d}\phi^2</span></p>
</div>
