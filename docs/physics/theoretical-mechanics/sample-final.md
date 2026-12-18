---
title: "理论力学期末试卷（样卷）"
---

# 理论力学期末试卷（样卷）

<div class="exam-links">

阅读：**试题** / [答案](/physics/theoretical-mechanics/sample-final-answers) / [试题+答案](/physics/theoretical-mechanics/sample-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/sample-final.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/sample-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/sample-final/sample-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/sample-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/sample-final-2.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>可能用到的一些公式：</strong></p>
<p>刚体的欧拉动力学方程与欧拉运动学方程： <span class="tex-math tex-display">\begin{aligned}
I_1\dot\omega_1-(I_2-I_3)\omega_2\omega_3&amp;=M_1\\
I_2\dot\omega_2-(I_3-I_1)\omega_3\omega_1&amp;=M_2\\
I_3\dot\omega_3-(I_1-I_2)\omega_1\omega_2&amp;=M_3
\end{aligned}
\qquad\qquad
\begin{aligned}
\omega_1&amp;=\dot\varphi\sin\theta\sin\psi+\dot\theta\cos\psi\\
\omega_2&amp;=\dot\varphi\sin\theta\cos\psi-\dot\theta\sin\psi\\
\omega_3&amp;=\dot\varphi\cos\theta+\dot\psi
\end{aligned}</span> 球坐标系中的速度分解：<span class="tex-math">\dot{\vec r}=\dot r\vec e_r+r\dot\theta\vec e_\theta+r\sin\theta\,\dot\varphi\vec e_\varphi</span></p>
<p>电磁场中运动的带电粒子的拉格朗日函数：<span class="tex-math">L=\frac12mv^2-e(\phi-\vec v\cdot\vec A)</span></p>
<p>正则变换生成函数的四种常用形式： <span class="tex-math tex-display">\begin{aligned}
&amp;F_1=F_1(q,Q,t), &amp;&amp; p_\alpha=\frac{\partial F_1}{\partial q_\alpha}, &amp;&amp; P_\alpha=-\frac{\partial F_1}{\partial Q_\alpha}, &amp;&amp; H'=H+\frac{\partial F_1}{\partial t}\\
&amp;F_2=F_2(q,P,t), &amp;&amp; p_\alpha=\frac{\partial F_2}{\partial q_\alpha}, &amp;&amp; Q_\alpha=\frac{\partial F_2}{\partial P_\alpha}, &amp;&amp; H'=H+\frac{\partial F_2}{\partial t}\\
&amp;F_3=F_3(p,Q,t), &amp;&amp; q_\alpha=-\frac{\partial F_3}{\partial p_\alpha}, &amp;&amp; P_\alpha=-\frac{\partial F_3}{\partial Q_\alpha}, &amp;&amp; H'=H+\frac{\partial F_3}{\partial t}\\
&amp;F_4=F_4(p,P,t), &amp;&amp; q_\alpha=-\frac{\partial F_4}{\partial p_\alpha}, &amp;&amp; Q_\alpha=\frac{\partial F_4}{\partial P_\alpha}, &amp;&amp; H'=H+\frac{\partial F_4}{\partial t}
\end{aligned}</span></p>
</div>

## 一、（20 分）

<div class="exam-body" v-pre>
<p>位于坐标原点具有磁荷 <span class="tex-math">b</span> 的磁单极子产生磁场，其矢势在球坐标系 <span class="tex-math">(r,\theta,\varphi)</span> 中可以表示为 <span class="tex-math tex-display">\vec A=\frac{b(1-\cos\theta)}{r\sin\theta}\vec e_\varphi</span> 其中 <span class="tex-math">\vec e_\varphi</span> 为方位角的单位矢量。考虑一个电荷为 <span class="tex-math">e</span>、质量为 <span class="tex-math">m</span> 的粒子在该磁场中的运动。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出球坐标系中该带电粒子的拉格朗日函数表达式，并找出至少两个独立的运动积分。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在直角坐标系 <span class="tex-math">(x,y,z)</span> 中写下相应的哈密顿函数 <span class="tex-math">H</span> 以及关于第三个自由度 <span class="tex-math">(z,p_z)</span> 的哈密顿正则方程。</p>
</dd>
</dl>
</div>

## 二、（20 分）

<div class="exam-body" v-pre>
<p>质量为 <span class="tex-math">m</span> 的拉格朗日陀螺，即重力场中绕定点转动的对称重陀螺，三个主转动惯量为 <span class="tex-math">I_1=I_2\neq I_3</span>，质心到固定点的距离为 <span class="tex-math">l</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>选取三个欧拉角作为广义坐标，写出哈密顿函数 <span class="tex-math">H(\phi,\theta,\psi,p_\varphi,p_\theta,p_\psi)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用哈密顿-雅可比方程，求哈密顿主函数 <span class="tex-math">S(t,\phi,\theta,\psi)</span>。（可保留积分形式，无需求积）</p>
</dd>
</dl>
</div>

## 三、（20 分）

<div class="exam-body" v-pre>
<p>以向下为 <span class="tex-math">x</span> 轴的正方向，讨论落体运动。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>设初始时刻的位移为 <span class="tex-math">x(t=0)=x_0</span>，动量为 <span class="tex-math">p(t=0)=p_0</span>，证明 <span class="tex-math tex-display">x(t),\,p(t)\to x_0,\,p_0</span> 是正则变换。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>对此变换逐个判断四种常用生成函数是否存在；若存在，则求出各生成函数表达式和哈密顿函数 <span class="tex-math">K(t,x_0,p_0)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>分别求出初值 <span class="tex-math">x_0,p_0</span> 这两个守恒量所对应的（准）对称变换。</p>
</dd>
</dl>
</div>

## 四、（10 分）

<div class="exam-body" v-pre>
<p>用弹性势能为 <span class="tex-math tex-display">mgl(\theta_1-\theta_2)^2</span> 的轻弹簧连接两个平面单摆。单摆的刚性杆长度分别为 <span class="tex-math">2l,\ l</span>；质点质量分别为 <span class="tex-math">m,\ m</span>；与垂直方向夹角为 <span class="tex-math">\theta_1,\theta_2</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/sample-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出微振动拉氏量。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求模态矩阵和自然频率。</p>
</dd>
</dl>
</div>

## 五、（15 分）

<div class="exam-body" v-pre>
<p>取平面直角坐标系，以水平为 <span class="tex-math">x</span> 轴，向下为 <span class="tex-math">y</span> 轴。利用相空间的莫培督原理求抛物问题的相轨道。</p>
</div>

## 六、（15 分）

<div class="exam-body" v-pre>
<p>自然长度为 <span class="tex-math">l</span>、弹性系数为 <span class="tex-math">k</span> 的轻弹簧，两端连结质量分别为 <span class="tex-math">m_1</span> 和 <span class="tex-math">m_2</span> 的质点，整个系统放置在光滑桌面上运动。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出系统的拉格朗日函数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>找出足够多的循环坐标，用劳斯变换降阶，求出径向运动的一维等效拉氏量。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求一维等效运动的平衡点和微振动频率。</p>
</dd>
</dl>
</div>
