---
title: "2004 年春季学期热学期中试卷（物理系 1、2 班及材料系）及参考解答"
---

# 2004 年春季学期热学期中试卷（物理系 1、2 班及材料系）及参考解答

<div class="exam-links">

[试题](/physics/thermal-physics/2004-spring-midterm) / [答案](/physics/thermal-physics/2004-spring-midterm-answers) / **试题+答案** · [下载 PDF（125 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/2004-spring-midterm-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/2004-spring-midterm/2004-spring-midterm.tex)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（一）</span></dt>
<dd>
<p>（1）试估计水的分子数密度和水分子直径的数量级．（2）试估计 100℃ 的饱和水蒸汽的平均自由程和黏性系数．</p>
<p><strong>【解答】</strong> 答：（1）<span class="tex-math">18\,\mathrm{cm}^3</span> 的水中有 <span class="tex-math">6.02\times10^{23}</span> 个水分子，所以水的分子数密度为 <span class="tex-math tex-display">n=\frac{6.02\times10^{23}}{18\times10^{-6}}\,\mathrm{m}^{-3}=3.3\times10^{28}\,\mathrm{m}^{-3}</span> 水的分子数密度的倒数就是在水中每个分子所分摊到的体积．可以认为它近似等于水分子直径的 3 次方． <span class="tex-math tex-display">d=\left(\frac{1}{n}\right)^{1/3}=\left(\frac{1}{3.3\times10^{28}}\right)^{1/3}=3.1\times10^{-10}\,(\mathrm{m})</span> （2）100℃ 的饱和水蒸汽的压强为 <span class="tex-math">1\,\mathrm{atm}</span>，由于 <span class="tex-math">p=nkT</span>， <span class="tex-math tex-display">\begin{aligned}
\overline{\lambda}&amp;=\frac{1}{\sqrt{2}\,n\pi d^2}=\frac{kT}{\sqrt{2}\,p\pi d^2}\\
&amp;=\frac{1.4\times10^{-23}\times373}{1.4\times1.0\times10^{5}\times3.14\times3.1^2\times10^{-20}}=1.2\times10^{-9}\,(\mathrm{m})
\end{aligned}</span> <span class="exam-errata">（勘误：数值计算指数有误，上式结果约为 <span class="tex-math">1.2\times10^{-7}\,\mathrm{m}</span>）</span></p>
</dd>
<dt><span>（二）</span></dt>
<dd>
<p>若麦克斯韦速率分布为 <span class="tex-math">f(v)\,\mathrm{d}v</span>，（1）试求出 <span class="tex-math">v_1\sim v_2</span> 范围内分子的平均速率．（2）气体分子速率与最概然速率之差不超过 1% 的分子占全部分子的百分之几？（允许使用近似方法）</p>
<p><strong>【解答】</strong> 答：（1）从 <span class="tex-math">v_1\sim v_2</span> 范围内分子的速率之和为 <span class="tex-math tex-display">N\int_{v_1}^{v_2}vf(v)\,\mathrm{d}v</span> 从 <span class="tex-math">v_1\sim v_2</span> 范围内分子的平均速率为 <span class="tex-math tex-display">\frac{\displaystyle\int_{v_1}^{v_2}vf(v)\,\mathrm{d}v}{\displaystyle\int_{v_1}^{v_2}f(v)\,\mathrm{d}v}</span> （2）气体分子速率与最概然速率之差不超过 1% 的分子占全部分子的百分比为 <span class="tex-math tex-display">P=4\pi\left(\frac{m}{2\pi kT}\right)^{-\frac{2}{3}}v_p^2\cdot\exp\left[\frac{mv_p^2}{2kT}\right]\cdot0.01v_p=\frac{0.04}{e\sqrt{\pi}}=1.9\%</span> <span class="exam-errata">（勘误：上式幂次 <span class="tex-math">-\frac{2}{3}</span> 应为 <span class="tex-math">\frac{3}{2}</span>，指数应带负号，宽度应为 <span class="tex-math">0.02v_p</span>，且 <span class="tex-math">\frac{0.04}{e\sqrt{\pi}}\approx0.83\%</span> 而非 <span class="tex-math">1.9\%</span>（取 <span class="tex-math">0.02v_p</span> 则约为 <span class="tex-math">1.66\%</span>））</span></p>
</dd>
<dt><span>（三）</span></dt>
<dd>
<p>处于低温下的真空容器器壁可吸附气体分子，这叫做“低温泵”，它是提高真空度的一种简便方法．考虑一半径为 <span class="tex-math">0.1\,\mathrm{m}</span> 的球形容器，器壁上有一面积为 <span class="tex-math">1\,\mathrm{cm}^3</span><span class="exam-errata">（勘误：面积单位应为 <span class="tex-math">\mathrm{cm}^2</span>）</span>的区域被冷却到液氮温度（77 K），其余部分及整个容器均保持 300 K．初始时刻容器中的水蒸气压强为 <span class="tex-math">1.33\,\mathrm{Pa}</span>，设每个水分子碰到这一小区域上均能被吸附或被凝结在上面，试问要使容器的压强减小为 <span class="tex-math">1.33\times10^{-4}\,\mathrm{Pa}</span>，需多少时间？</p>
<p><strong>【解答】</strong> 设 <span class="tex-math">t</span> 时刻分子数密度为 <span class="tex-math">n(t)</span>，则 <span class="tex-math">\mathrm{d}t</span> 时间内碰在 <span class="tex-math">\Delta A</span> 面积上的分子数 <span class="tex-math tex-display">\mathrm{d}n(t)=-\frac{n(t)}{4V}\,\overline{v}\,\Delta A\,\mathrm{d}t,\qquad
\frac{\mathrm{d}n(t)}{n(t)}=-\frac{\overline{v}}{4V}\,\Delta A\,\mathrm{d}t</span> 由于 <span class="tex-math">p=nkT</span>，所以 <span class="tex-math tex-display">\frac{\mathrm{d}p(t)}{p(t)}=\frac{\mathrm{d}n(t)}{\mathrm{d}t}=-\frac{\overline{v}}{4V}\,\Delta A\,\mathrm{d}t</span> <span class="exam-errata">（勘误：中间项分母 <span class="tex-math">\mathrm{d}t</span> 应为 <span class="tex-math">n(t)</span>）</span> 经过积分可得 <span class="tex-math tex-display">p(t)=p_0\exp\left(-\frac{\overline{v}}{4V}\Delta A\cdot t\right)=p_0\exp\left(-\frac{\Delta A}{V}\sqrt{\frac{RT}{2\pi M_{\mathrm{m}}}}\cdot t\right)</span> <span class="tex-math tex-display">\frac{1.33\times10^{-4}\,\mathrm{Pa}}{1.33\,\mathrm{Pa}}=10^{-4}=\exp\left(-\frac{\Delta A}{V}\sqrt{\frac{RT}{2\pi M_{\mathrm{m}}}}\cdot t\right)</span> <span class="tex-math tex-display">\therefore\ t=\frac{4V\ln10}{\Delta A}\sqrt{\frac{2\pi M_{\mathrm{m}}}{RT}}=2.60\,(\mathrm{s})</span></p>
</dd>
<dt><span>（四）</span></dt>
<dd>
<p>热容为 <span class="tex-math">C</span> 的物体处于温度为 <span class="tex-math">T_0</span> 的媒质中，若以 <span class="tex-math">P_0</span> 的功率加热，它能够达到的最高温度为 <span class="tex-math">T_1</span>，而系统的漏热遵从牛顿冷却定律 <span class="tex-math">\dfrac{\mathrm{d}Q}{\mathrm{d}t}=-A(T-T_0)</span>．其中 <span class="tex-math">A</span> 是一个常数．试问当加热电路切断以后，物体温度从 <span class="tex-math">T_1</span> 降低到 <span class="tex-math">\dfrac{T_1+T_0}{2}</span> 所需要的时间是多少？</p>
<p><strong>【解答】</strong> 答：系统达到最高温度时加热功率等于漏热功率．所以 <span class="tex-math tex-display">P_0=A(T_1-T_0)\tag{1}</span> 可以得到 <span class="tex-math tex-display">A=\frac{P_0}{T_1-T_0}\tag{2}</span> 又 <span class="tex-math">\mathrm{d}Q=C\,\mathrm{d}T</span>，所以 <span class="tex-math tex-display">-\frac{C\,\mathrm{d}T}{A(T-T_0)}=\mathrm{d}t</span> <span class="tex-math tex-display">\int_0^t\mathrm{d}t=-\int_{T_1}^{\frac{T_1+T_0}{2}}\frac{C(T_1-T_0)\,\mathrm{d}T}{P_0(T-T_0)}</span> <span class="tex-math tex-display">t=\frac{C\ln(T_1-T_0)}{P_0}</span> <span class="exam-errata">（勘误：积分结果应为 <span class="tex-math">t=\dfrac{C(T_1-T_0)\ln 2}{P_0}</span>）</span></p>
</dd>
<dt><span>（五）</span></dt>
<dd>
<p>某种单原子理想气体按照能量的概率分布可表示为： <span class="tex-math tex-display">F(\varepsilon)\,\mathrm{d}\varepsilon=A\exp\{-\varepsilon/kT)\,\mathrm{d}\varepsilon</span> <span class="exam-errata">（勘误：原文左花括号与右圆括号不匹配，应为 <span class="tex-math">\exp(-\varepsilon/kT)</span>）</span> 其中 <span class="tex-math">A</span> 为归一化因子．试计算：（1）<span class="tex-math">A=?</span>；（2）能量 <span class="tex-math">\varepsilon</span> 高于 <span class="tex-math">kT</span> 的分子百分数；（3）气体分子的平均能量；（4）这种气体分子有些什么自由度，并举出可适用于这种气体模型的一个实例；（5）这种气体分子的速率分布表达式及速度分布表达式．</p>
<p><strong>【解答】</strong> 答：（1） <span class="tex-math tex-display">\int_0^{\infty}A\exp(-\varepsilon/kT)\,\mathrm{d}\varepsilon=AkT=1</span> 所以 <span class="tex-math">A=1/kT</span>．</p>
<p>（2） <span class="tex-math tex-display">\int_{kT}^{\infty}\frac{1}{kT}\exp\left(-\frac{\varepsilon}{kt}\right)\mathrm{d}\varepsilon=\frac{1}{e}</span> <span class="exam-errata">（勘误：分母中 <span class="tex-math">kt</span> 应为 <span class="tex-math">kT</span>）</span> （3） <span class="tex-math tex-display">\overline{\varepsilon}=\int_0^{\infty}\varepsilon\cdot\frac{1}{kT}\exp\left(-\frac{\varepsilon}{kT}\right)\mathrm{d}\varepsilon=kT</span> （4）有 2 个自由度．因为是气体，所以是 2 个平动自由度．例如在低温下固体表面吸附的单分子层，假如能够忽略衬底分子与被吸附分子间相互作用，则单分子层可近似认为是 2 维理想气体．</p>
<p>（5）这是 2 维理想气体的麦克斯韦速度分布，所以速度分布表达式为 <span class="tex-math tex-display">f(v_x)\,\mathrm{d}v_xf(v_y)\,\mathrm{d}v_y=\left[\frac{m}{2\pi kT}\right]\exp\left[-\frac{m(v_x^2+v_y^2)}{2kT}\right]\mathrm{d}v_x\,\mathrm{d}v_y</span> 速率分布表达式为 <span class="tex-math tex-display">f(v)\,\mathrm{d}v=2\pi v\,\mathrm{d}v\cdot\left[\frac{m}{2\pi kT}\right]\exp\left[-\frac{mv^2}{2kT}\right]=\left[\frac{m}{kT}\right]\exp\left[\frac{mv^2}{2kT}\right]v\,\mathrm{d}v</span> <span class="exam-errata">（勘误：右端指数漏写负号，应为 <span class="tex-math">\exp\bigl[-\frac{mv^2}{2kT}\bigr]</span>）</span></p>
</dd>
<dt><span>（六）</span></dt>
<dd>
<p>（1）麦克斯韦速度分布与速率分布分别表示在速度空间中怎样一个空间范围内的概率？</p>
<p>（2）试举出气体分子与器壁作非弹性碰撞的一个例子．</p>
<p><strong>【解答】</strong> 答：（1）麦克斯韦速度分布表示在速度空间中一个气体分子的代表点在 <span class="tex-math">v_x\sim v_x+\mathrm{d}v_x</span>，<span class="tex-math">v_y\sim v_y+\mathrm{d}v_y</span>，<span class="tex-math">v_z\sim v_z+\mathrm{d}v_z</span> 空间范围内的概率． 麦克斯韦速率分布表示 <span class="tex-math">v\sim v+\mathrm{d}v</span> 的球壳空间范围内的概率．</p>
<p>（2）气体分子与器壁作非弹性碰撞的例子如：1．例如若室内温度与室外温度不同时，热量从室内传递到室外是先通过室内气体分子与器壁作非弹性碰撞，把能量从室内传递给器壁，然后室外气体分子与器壁又发生非弹性碰撞，器壁又把能量传递给室外气体．</p>
<p>2．又如真空喷镀，在玻璃上喷镀上一薄层金属，它是通过从真空加热炉的金属中蒸发出来的气体分子，去碰撞其温度远低于气体的玻璃，这时金属原子被粘附在玻璃表面上．显然金属原子与玻璃器壁之间的碰撞是完全非弹性碰撞，气体分子与器壁作非弹性碰撞的一个例子．</p>
</dd>
<dt><span>（七）</span></dt>
<dd>
<p>试确定小虫的自由度：（1）小虫在平面上爬，分两种情况讨论：小虫可看作质点；小虫不可看作质点．（2）小虫在一根直圆棒上爬，棒的直径比小虫大得多．也分小虫可看为质点及小虫不可看作质点两种情况讨论．（3）小虫在一根弹簧表面上爬，弹簧丝的直径比小虫的线度大得多，小虫不可视作质点．分弹簧在振动与弹簧不在振动两种情况讨论．</p>
<p><strong>【解答】</strong> 答：（1）小虫在平面上爬，小虫若看作质点，则它有 2 个平动自由度；若小虫不可看作质点，小虫还有一个作定轴转动的转动自由度，其自由度数为 3 个．</p>
<p>（2）小虫在一根直圆棒上爬，棒的直径比小虫大得多．若小虫可看作质点，则小虫在直杆上运动有 2 个自由度（沿柱面圆周运动有 1 个自由度，沿直杆纵轴上运动又有 1 个自由度）；若小虫不可看作质点，则还应该附加上小虫在圆柱面上作定轴转动的自由度．</p>
<p>（3）小虫在一根弹簧表面上爬，弹簧丝的直径比小虫的线度大得多，小虫不可看作质点．若弹簧不在振动，小虫在弹簧丝上爬与在直圆棒上爬的自由度数是相同的，也是 2 个平动自由度再加上 1 个转动自由度；若弹簧在振动，则还应该附加上弹簧振动而具有的振动自由度，因而总的自由度数是 4 个．</p>
</dd>
<dt><span>（八）</span></dt>
<dd>
<p>一细金属丝将一质量为 <span class="tex-math">m</span>、半径为 <span class="tex-math">R</span> 的均质圆盘沿中心轴铅垂吊住．盘能绕轴自由转动．盘面平行于一大的水平板，盘与平板间充满了黏度为 <span class="tex-math">\eta</span> 的液体．初始时盘以角速度 <span class="tex-math">\omega_0</span> 旋转．假定圆盘面与大平板间距离为 <span class="tex-math">d</span>，且在圆盘下方任一竖直直线上液体的速度梯度都处处相等．试问在 <span class="tex-math">t</span> 秒时盘的旋转角速度是多少？</p>
<p><strong>【解答】</strong> 解：因为圆盘与水平板之间存在相对运动，因而存在黏性力，其黏性力可以表示为 <span class="tex-math tex-display">f=-\eta\cdot\frac{\mathrm{d}u}{\mathrm{d}z}\cdot A</span> 由于在不同 <span class="tex-math">r</span> 处的线速度 <span class="tex-math">u(r)=\omega\cdot r</span> 不同，但是圆盘下方任一竖直直线上的速度梯度都处处相等，所以在 <span class="tex-math">r</span> 处任一竖直直线上液体的速度梯度是 <span class="tex-math">\dfrac{\omega\cdot r}{d}</span>．现在以离开中心轴距离 <span class="tex-math">r\sim r+\mathrm{d}r</span> 的小圆环上，中心角为 <span class="tex-math">\mathrm{d}\theta</span> 的一小块圆盘为研究对象（计算它的面积时可以近似认为它是底边为 <span class="tex-math">r\,\mathrm{d}\theta</span> 高为 <span class="tex-math">\mathrm{d}r</span> 的矩形）．它受到的黏性力以及这一黏性力所施予中心轴的力矩分别为 <span class="tex-math tex-display">\mathrm{d}f=-\eta\frac{\omega\cdot r}{d}\times r\,\mathrm{d}\theta\,\mathrm{d}r,\qquad
\mathrm{d}M=r\times\left(-\eta\frac{\omega\cdot r}{d}\times r\,\mathrm{d}\theta\,\mathrm{d}r\right)=-\eta\frac{\omega\cdot r}{d}r^2\,\mathrm{d}r\,\mathrm{d}\theta</span> 对上式中的 <span class="tex-math">\mathrm{d}\theta</span> 从 <span class="tex-math">0\sim2\pi</span> 积分，再对 <span class="tex-math">\mathrm{d}r</span> 从 <span class="tex-math">0\sim R</span> 积分．可以得到 <span class="tex-math tex-display">M=-\frac{\omega}{d}\int_0^R r^3\,\mathrm{d}r\int_0^{2\pi}\mathrm{d}\theta=-\frac{2\pi\omega\cdot R^4}{4d}</span> <span class="exam-errata">（勘误：两处漏写黏度系数 <span class="tex-math">\eta</span>）</span> 按照刚体动力学中的转动定律 <span class="tex-math">M=J\dfrac{\mathrm{d}\omega}{\mathrm{d}t}</span>，其中 <span class="tex-math">J</span> 为圆盘转动惯量，现在 <span class="tex-math">J=\dfrac{1}{2}mR^2</span>，所以 <span class="tex-math tex-display">\frac{\pi\omega\cdot R^4}{2d}=\frac{1}{2}mR^2\frac{\mathrm{d}\omega}{\mathrm{d}t},\qquad
\mathrm{d}t=\frac{d\times m}{\pi\cdot R^2}\cdot\frac{\mathrm{d}\omega}{\omega}</span> 两边积分，设 <span class="tex-math">t</span> 秒时圆盘的旋转角速度为 <span class="tex-math">\omega</span> <span class="tex-math tex-display">\int_0^t\mathrm{d}t=\int_{\omega_0}^{\omega}\frac{d\times m}{\pi\cdot R^2}\cdot\frac{\mathrm{d}\omega}{\omega},\qquad
\ln\frac{\omega}{\omega_0}=-\eta\frac{\pi R^2}{md}t</span> <span class="tex-math tex-display">\omega=\omega_0\cdot\exp\left(-\frac{\eta\pi R^2t}{md}\right)</span></p>
</dd>
</dl>
</div>
