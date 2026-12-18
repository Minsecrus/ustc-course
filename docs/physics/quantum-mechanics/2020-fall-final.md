---
title: "2020 年秋季学期量子力学（A）期末试卷（杨焕雄班）"
---

# 2020 年秋季学期量子力学（A）期末试卷（杨焕雄班）

<div class="exam-links">

阅读：**试题** / [答案](/physics/quantum-mechanics/2020-fall-final-answers) / [试题+答案](/physics/quantum-mechanics/2020-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2020-fall-final.pdf) · [⬇️ 下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2020-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2020-fall-final.pdf)

</div>

## 一、必做题（共 3 题，总分 52）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>某微观粒子的量子态由球坐标系中的波函数 <span class="tex-math tex-display">\psi(\vec r)=\frac{1}{\sqrt{4\pi}}F(r)\left[\sin\theta\exp(i\phi)+\cos\theta\right]</span> 描写，式中 <span class="tex-math">\theta</span> 与 <span class="tex-math">\phi</span> 分别是位置矢量 <span class="tex-math">\vec r</span> 的极角和方位角，<span class="tex-math">r=|\vec r|</span>. 假设径向波函数 <span class="tex-math">F(r)</span> 已满足归一化条件： <span class="tex-math tex-display">\int_0^\infty\left[F(r)\right]^2r^2dr=1</span></p>
<p>① （5 分）倘若在 <span class="tex-math">\psi(\vec r)</span> 态下测量粒子的轨道角动量第三分量 <span class="tex-math">L_z</span>，请问有哪些可能的测量值？（5 分）各个测量值出现的概率是多少？</p>
<p>② （5 分）请计算 <span class="tex-math">\psi(\vec r)</span> 态下 <span class="tex-math">L_z</span> 的系综平均值。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>一个电荷为 <span class="tex-math">q</span> 的带电粒子在 <span class="tex-math">x,y</span> 平面运动。沿 <span class="tex-math">z</span> 方向外加匀强磁场。该系统的哈密顿量为， <span class="tex-math tex-display">H=\frac{1}{2m}(p_x+qyB/2)^2+\frac{1}{2m}(p_y-qxB/2)^2</span> 其中 <span class="tex-math">B</span> 为磁感应强度。</p>
<p>①（10 分）证明哈密顿量与角动量算符第三分量对易，<span class="tex-math">[H,\ L_3]=0</span>，其中 <span class="tex-math tex-display">L_3=xp_y-yp_x</span></p>
<p>②（10 分）量子态 <span class="tex-math">|\psi\rangle</span> 满足， <span class="tex-math tex-display">H|\psi\rangle=\frac12\frac{qB\hbar}{m}|\psi\rangle,\quad L_3|\psi\rangle=\hbar|\psi\rangle</span> 求解 <span class="tex-math">|\psi\rangle</span> 的波函数 <span class="tex-math">\psi(x,y)</span>（不必归一化）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑一维简谐振子，其哈密顿算符是： <span class="tex-math tex-display">\hat H=\frac{\hat p^2}{2m}+\frac12m\omega^2\hat x^2</span> 式中 <span class="tex-math">m</span> 与 <span class="tex-math">\omega</span> 分别是振子的质量和角频率。假设 <span class="tex-math">t=0</span> 时刻振子的状态可以表达为波函数 <span class="tex-math tex-display">\psi(x,0)=\cos\alpha\,\psi_0(x)+i\sin\alpha\,\psi_1(x)</span> 此处 <span class="tex-math">\alpha</span> 为一实参数，<span class="tex-math">\psi_0(x)</span> 和 <span class="tex-math">\psi_1(x)</span> 分别是简谐振子基态和第一激发态的归一化能量本征函数。</p>
<p>③（5 分）求 <span class="tex-math">t&gt;0</span> 时刻的状态波函数 <span class="tex-math">\psi(x,\ t)</span>.</p>
<p>④（10 分）给出 <span class="tex-math">t&gt;0</span> 时刻振子位置坐标与动量的期望值。这两个期望值各自在什么条件下达到它们的最大值？</p>
<p>⑤（2 分）描写该量子体系随时间演化过程中的表现行为。</p>
<p>（本题小问编号 ③④⑤ 原文如此）</p>
</dd>
</dl>
</div>

## 二、选做题（请在如下 4 题中任选 3 题进行解答，每题 16 分，共 48 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>4.</span></dt>
<dd>
<p>两个质量为 <span class="tex-math">m</span>、自旋为 <span class="tex-math">\dfrac12</span> 的全同费米子被限制在一维无限深势阱中运动， <span class="tex-math tex-display">V(x,\ \vec s_1,\ \vec s_2)=\begin{cases}+\infty, &amp; x\le0\ \&amp;\ x\ge a\\[4pt] -\alpha\dfrac{4\pi^2}{ma^2}\ \vec s_1\cdot\vec s_2, &amp; 0&lt;x&lt;a\end{cases}</span> 其中 <span class="tex-math">\vec s_1</span> 和 <span class="tex-math">\vec s_2</span> 分别是二费米子的自旋角动量算符，<span class="tex-math">\alpha</span> 为一无量纲的耦合常数且 <span class="tex-math">\alpha&gt;0</span>. 假设对此体系的总自旋角动量的 <span class="tex-math">z</span> 分量进行了一次测量并得到了测量值 <span class="tex-math">S_z=\hbar</span>. 请求出本次测量结束瞬间（约定为 <span class="tex-math">t=0</span> 时刻）体系完整的基态波函数（10 分）与基态能量（6 分）。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>质量为 <span class="tex-math">\mu</span> 的微观粒子被势能为 <span class="tex-math tex-display">V(x)=\frac12\mu\omega^2x^2+\alpha\sqrt{\frac{8\mu^3\omega^5}{\hbar}}\ x^3</span> 的势场限制在 <span class="tex-math">x</span> 轴上运动并处于束缚态，式中 <span class="tex-math">\alpha</span> 为一无量纲常数且 <span class="tex-math">0&lt;\alpha\ll1</span>.</p>
<p>① （8 分）已知辅助哈密顿算符 <span class="tex-math tex-display">\hat H_0=\frac{\hat p^2}{2\mu}+\frac12\mu\omega^2x^2</span> 的本征值方程是 <span class="tex-math">\hat H_0|n\rangle=\left(n+\dfrac12\right)\hbar\omega|n\rangle</span>，<span class="tex-math">n=0,\ 1,\ 2,\ \cdots</span>. 请计算力学量算符 <span class="tex-math">x^3</span> 在 <span class="tex-math">\hat H_0</span> 的任意两个本征态 <span class="tex-math">|m\rangle</span> 与 <span class="tex-math">|n\rangle</span> 之间的矩阵元 <span class="tex-math">\langle m|x^3|n\rangle</span>.</p>
<p>② （8 分）精确到非简并微扰论的二级近似，求出哈密顿算符 <span class="tex-math tex-display">\hat H=\frac{\hat p^2}{2\mu}+\frac12\mu\omega^2x^2+\alpha\sqrt{\frac{8\mu^3\omega^5}{\hbar}}\ x^3</span> 的本征值。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>质量为 <span class="tex-math">\mu</span>、动量为 <span class="tex-math">\hbar\vec k</span> 的非相对论微观粒子在中心力场 <span class="tex-math tex-display">V(r)=\frac{V_0}{\alpha r}\exp(-\alpha r),\qquad V_0&gt;0,\quad\alpha&gt;0</span> 中与靶粒子发生了弹性碰撞。请使用波恩一级近似计算散射振幅（10 分）与微分散射截面（6 分）。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>假设在自旋为 <span class="tex-math">\dfrac12</span> 的微观粒子的自旋态上相继进行了两次测量。</p>
<p>① 第一次测量中我们企图测量粒子自旋角动量的笛卡尔直角分量代数和 <span class="tex-math">S_x+S_z</span>，请问有哪些可能的测量值（6 分）？</p>
<p>② 倘若第一次测量结束后粒子处在自旋态 <span class="tex-math tex-display">\psi_1=\frac12\begin{pmatrix}\sqrt{2+\sqrt2}\\\sqrt{2-\sqrt2}\end{pmatrix}</span> 请问 <span class="tex-math">S_x+S_z</span> 的测量值是什么（5 分）？</p>
<p>③ 对于处在 <span class="tex-math">\psi_1</span> 态的粒子我们进行第二次测量，但这次测量的力学量是粒子的自旋角动量直角分量 <span class="tex-math">S_z</span>. 请问测量结果为 <span class="tex-math">\pm\hbar/2</span> 的概率分别是多少（5 分）？</p>
</dd>
</dl>
</div>
