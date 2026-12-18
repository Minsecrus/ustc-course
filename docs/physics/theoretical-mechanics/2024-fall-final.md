---
title: "2024 年秋季学期理论力学期末试卷"
---

# 2024 年秋季学期理论力学期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2024-fall-final.pdf) · [⬇️ 下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2024-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2024-fall-final/2024-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2024-fall-final.pdf)

</div>

## 一、力学量的泰勒展开（15 分）

<div class="exam-body" v-pre>
<p>已知体系的哈密顿量为 <span class="tex-math tex-display">H=\Big(\frac{p_1-p_2}{2q_1}\Big)^2+p_2+(q_1+q_2)^2</span> 试用力学量的泰勒展开求 <span class="tex-math">q_1^2(t)</span> 和 <span class="tex-math">q_1(t)+q_2(t)</span> 随时间的演化. 已知 <span class="tex-math">t=0</span> 时，<span class="tex-math">q_1=p_1=1</span>，<span class="tex-math">q_2=p_2=0</span>.</p>
</div>

## 二、哈密顿正则方程（15 分）

<div class="exam-body" v-pre>
<p>已知某一维体系的运动学方程可以写为 <span class="tex-math tex-display">\ddot{q}+F(q)\dot{q}^2+G(q)=0</span> 其中 <span class="tex-math">F(q),G(q)</span> 是已知函数.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对于上述体系，我们取哈密顿量为 <span class="tex-math tex-display">H=\frac{p^2}{2f(q)}+g(q)</span> 其中 <span class="tex-math">f(q)=\mathrm{e}^{-2\int F(q)\,\mathrm{d}q}</span>，<span class="tex-math">g(q)</span> 是某种形式的函数. 试证明运动学方程可由哈密顿量 <span class="tex-math">H</span> 对应的正则方程导出，并求出 <span class="tex-math">g(q)</span> 的具体形式；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若某一维体系的运动学方程为 <span class="tex-math">\ddot{q}+\dot{q}^2+q=0</span>，试由上述结果写出体系对应的哈密顿量.</p>
</dd>
</dl>
</div>

## 三、正则变换（20 分）

<div class="exam-body" v-pre>
<p>已知某一维体系中质量为 <span class="tex-math">m</span> 的粒子哈密顿量为 <span class="tex-math">H=\dfrac{p^2}{2m}-mgq</span> 的体系，考虑正则变换 <span class="tex-math tex-display">Q=q-\frac{pt}{m}+\frac{gt^2}{2},\qquad P=p-mgt</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求正则变换对应的第二类生成函数 <span class="tex-math">F_2(q,P,t)</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>根据第二类生成函数 <span class="tex-math">F_2</span> 求出变换后的新哈密顿量（用 <span class="tex-math">Q,P,t</span> 表示）.</p>
</dd>
</dl>
</div>

## 四、哈密顿-雅可比方程（10 分）

<div class="exam-body" v-pre>
<p>已知质量为 <span class="tex-math">m</span> 电荷量为 <span class="tex-math">e</span> 的带电粒子在静磁场 <span class="tex-math">\overrightarrow{B}=B\hat{e}_z</span> 中的哈密顿量可以写成如下形式（采用高斯单位制）： <span class="tex-math tex-display">H=\frac{1}{2m}\big(\vec{p}-e\overrightarrow{A}\big)^2</span> 在合适的规范下我们选取 <span class="tex-math">\overrightarrow{A}=(-By,0,0)</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求体系的哈密顿特征函数所满足的条件，即哈密顿主函数 <span class="tex-math">S=W+T</span> 中 <span class="tex-math">W(x,y,z)</span> 所满足的方程；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>利用分离变量法，求出 <span class="tex-math">W(x,y,z)</span> 的具体形式；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用哈密顿-雅可比方程求解粒子位置随时间的演化，即 <span class="tex-math">x(t),y(t),z(t)</span> 的具体形式.</p>
</dd>
</dl>
</div>

## 五、刚体动力学（20 分）

<div class="exam-body" v-pre>
<p>如图所示，半径为 <span class="tex-math">R</span>、质量为 <span class="tex-math">m</span> 的均匀球体与顶部 <span class="tex-math">O</span> 被轻杆连接，顶点 <span class="tex-math">O</span> 到球体中心 <span class="tex-math">C</span> 的距离为 <span class="tex-math">l=2R</span>. 以球心为原点建立本体系，<span class="tex-math">OC</span> 连线方向为 <span class="tex-math">z</span> 轴，球以角速度 <span class="tex-math">\vec{\omega}=\omega_0\hat{z}</span> 自转. 从 <span class="tex-math">O</span> 点作竖直向下的直线 <span class="tex-math">OO'</span>，定为空间系的 <span class="tex-math">z'</span> 轴. 球的章动角 <span class="tex-math">\theta=\theta_0</span>.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2024-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出球在本体系的转动惯量张量；（提示：球的主转动惯量为 <span class="tex-math">\dfrac{2}{5}mR^2</span>）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出球的哈密顿量，证明进动角、自转角对应的共轭动量 <span class="tex-math">p_\varphi,p_\psi</span> 为守恒量，并计算其具体值；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>若 <span class="tex-math">\theta_0=60^\circ</span>，<span class="tex-math">R\omega_0^2=132g</span>，其中 <span class="tex-math">g</span> 为重力加速度，求球在运动过程中动能的最大值.</p>
</dd>
</dl>
</div>

## 六、中心力与散射（20 分）

<div class="exam-body" v-pre>
<p>已知空间中存在一中心力，其势能为半径为 <span class="tex-math">R</span> 的球形势阱，即势能函数满足 <span class="tex-math tex-display">U(r)=\begin{cases}
    -U_0, &amp; 0\leqslant r\leqslant R\\
    0, &amp; r&gt;R
  \end{cases}</span> 已知粒子从无穷远处射入，无穷远处粒子动量为 <span class="tex-math">p_0</span>，动量臂 <span class="tex-math">b&lt;R</span> 时粒子会进入势阱，势阱中粒子的动量为 <span class="tex-math">p=2p_0</span>.</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>画出粒子在 <span class="tex-math">b&lt;R</span> 时的运动轨迹，并计算粒子进入势阱后距离力心的最小距离 <span class="tex-math">d</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出散射角 <span class="tex-math">\varTheta</span> 与动量臂 <span class="tex-math">b</span> 之间的关系 <span class="tex-math">\varTheta(b)</span>，并画出 <span class="tex-math">\varTheta(b)</span> 的图像；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>利用 <span class="tex-math">\varTheta(b)</span> 反解出 <span class="tex-math">b(x)</span>，其中 <span class="tex-math">x=\cos\dfrac{\varTheta}{2}</span>；</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>求微分散射截面 <span class="tex-math">\dfrac{\mathrm{d}\sigma}{\mathrm{d}\varOmega}</span> 与散射角 <span class="tex-math">\varTheta</span> 的关系，并画出图像；</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>将 <span class="tex-math">\dfrac{\mathrm{d}\sigma}{\mathrm{d}\varOmega}</span> 对立体角 <span class="tex-math">\mathrm{d}\varOmega</span> 积分计算散射截面 <span class="tex-math">\sigma</span>.</p>
</dd>
</dl>
</div>
