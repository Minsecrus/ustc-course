---
title: "2018 年秋季学期理论力学期末试卷（第二套）"
---

# 2018 年秋季学期理论力学期末试卷（第二套）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2018-fall-final-2.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2018-fall-final-2.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2018-fall-final-2/2018-fall-final-2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2018-fall-final-2.pdf)

</div>

## 第一题（10 分）

请问常数 $\alpha$、$\beta$ 满足什么条件时，变换 $Q=\alpha p/q$、$P=\beta q^2$ 是关于一个自由度系统的正则变换，并写出相应的第一类生成函数 $F_1(q,Q)$。

## 第二题（20 分）

一维谐振子的哈密顿量为：$H=\dfrac{p^2}{2m}+\dfrac12m\omega^2x^2$，引入如下的复变量：

$$
a=\sqrt{\frac{m\omega}{2} }\left(x+i\frac{p}{m\omega}\right)\text{、}\quad a^*=\sqrt{\frac{m\omega}{2} }\left(x-i\frac{p}{m\omega}\right)\text{。}
$$

1. （4 分）用 $a$、$a^*$ 来表示哈密顿量：$H=H(a,a^*)$；
2. （12 分）计算泊松括号 $[a,a^*]$、$[a,H]$、$[a^*,H]$ 的值；
3. （4 分）用泊松括号计算得到 $a(t)$、$a^*(t)$ 随时间的演化方程并求解。

## 第三题（12 分）

已知体系的哈密顿量为 $H=p\left(q^2+1\right)$，试通过哈密顿-雅可比方法求解 $q(t)$ 和 $p(t)$。

## 第四题（18 分）

1. （8 分）右图是重力场中单摆在一段时间间隔里的一条相轨迹。其中 $\theta$ 是摆与竖直向下方向的夹角。试在图中用箭头标出相点运动的方向；在此时间间隔里，单摆转动的方向改变了几次？单摆转过了几个完整的圈？单摆的机械能是在增加还是减少？

   <div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2018-fall-final-2-fig-01.svg" alt="图 1" /></div>

2. （4 分）质量为 $m=1$ 的粒子沿着 $x$ 轴作一维运动，考察初始时刻由 $-2\le x\le2$ 和 $-1\le p_x\le1$ 所定义的相空间的一个区域（图中阴影部分），它代表一组可能的初始状态。如果粒子不受任何力作用，试在图 1 中画出 $t=2\,\mathrm{s}$ 时刻可能状态所占据的区域；如果粒子运动过程中只受到恒力 $F=-x$ 的作用，试在图 2 中画出 $t=0.5\pi$ 时刻可能状态所占据的区域。（本题所有物理量均取国际单位制。）

   <div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2018-fall-final-2-fig-02.svg" alt="图 2" /></div>

   <div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2018-fall-final-2-fig-03.svg" alt="图 3" /></div>

3. （6 分）质量为 $m$ 的粒子在正 $x$ 轴上运动，势能如图所示，试在 $(x,p_x)$ 平面内定性画出典型的相轨迹。

   <div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2018-fall-final-2-fig-04.svg" alt="图 4" /></div>

## 第五题（20 分）

在中心力作用下的质量为 $m$ 的粒子，当其角动量为 $l_0=2\sqrt{m\alpha}$ 时可以沿着轨道 $r=\dfrac{p}{1+\varepsilon\cos\Gamma\theta}$ 运动，其中 $\varepsilon=1/2$、$\Gamma=1/\sqrt2$，而 $\alpha$、$p$ 均为正常数。设无穷远处为势能零点。

1. （6 分）确定描述该中心力的势能函数；
2. （4 分）粒子沿着题目给定的轨道运动时的机械能 $E$ 等于多大？
3. （4 分）试确定在该中心力作用下，粒子沿着圆轨道 $r=p$ 运动时的角动量 $l$，并确定在轨道 $r=p$ 附近运动时径向微振动的角频率 $\omega_r$；
4. （6 分）如果粒子从无穷远处以速度 $v_0$ 开始靠近力心，试确定其“落向”力心的截面 $\sigma$。

## 第六题（20 分）

一个圆锥密度均匀为 $\rho$，底部的圆半径为 $R$，高为 $h$。

1. （4 分）求相对于圆锥顶点的主转动惯量 $I_1$（$I_2=I_1$）、$I_3$。
2. （6 分）以圆锥顶点为固定点，求该重对称陀螺的拉格朗日函数及三个守恒量方程。
3. （4 分）章动角 $\theta$ 随时间的演化可以等效地视为“质量”为 $I_1$ 的粒子的一维运动，试写出该等效运动的有效势能 $V(\theta)$，并将进动角速度 $\dot\phi$ 用章动角 $\theta$ 表示出来；
4. （6 分）重对称陀螺也能均匀进动（章动角 $\theta$ 和进动角速度 $\dot\phi$ 保持不变）。以圆锥顶点为固定点，求该重对称陀螺可以均匀进动的角速度 $\dot\phi$，并由此说明 $p_\psi$ 满足什么条件时该均匀进动解存在。
