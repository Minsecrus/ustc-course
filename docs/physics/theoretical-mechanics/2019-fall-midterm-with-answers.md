---
title: "2019 年秋季学期理论力学期中试卷及参考解答"
---

# 2019 年秋季学期理论力学期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2019-fall-midterm) / [答案](/physics/theoretical-mechanics/2019-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2019-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（122 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2019-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2019-fall-midterm/2019-fall-midterm.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2019-fall-midterm-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2019-fall-midterm-2.pdf) · [🗂️ 原始文件 3](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/2019-fall-midterm-3.pdf)

</div>

### 一、（20%）

弹性圈的自然长度为 $l_0$，劲度系数为 $k$，质量为 $m$，水平地套在垂直放置的光滑锥面上，锥顶朝上，锥顶角为 $2\alpha$。利用虚功原理，求在平衡时圆锥顶点与弹性圈所在平面的距离。

<div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2019-fall-midterm-with-answers-fig-01.svg" alt="图 1" /></div>

**【解答】**

<div class="tikz-fig"><img src="/assets/physics/theoretical-mechanics/2019-fall-midterm-with-answers-fig-02.svg" alt="图 2" /></div>

**解法 1：**势能（注：原题弹性圈自然长度记作 $l_0$，参考解答中简记为 $l$。）

$$
\begin{aligned}
V &= -mgz + \frac{1}{2}k(2\pi z\tan\alpha - l)^2 \tag*{\gmark{10分} } \\
  \delta V &= \{-mg + k(2\pi z\tan\alpha - l)2\pi\tan\alpha\}\delta z = 0 \tag*{\gmark{8分} } \\
  2\pi z\tan\alpha &= \frac{mg}{2\pi k\tan\alpha} + l \tag*{\gmark{2分} }
\end{aligned}
$$

**解法 2：**如图，取一小段橡皮绳微元来分析。这段绳受到三个主动力的作用。其中有两个主动力为弹性张力，其方向在水平面内，大小为 $k(2\pi z\tan\alpha - l)$；这两个力的合力为 $2 \times k(2\pi z\tan\alpha - l)\cos\left(\dfrac{\pi}{2} - \dfrac{\,\mathrm{d}\theta}{2}\right) = k(2\pi z\tan\alpha - l)\,\mathrm{d}\theta$ （3分），方向在水平面内，指向橡皮圈的圆心。另一个主动力是重力，垂直向下，大小为 $\dfrac{m}{2\pi}\,\mathrm{d}\theta\, g$ （2分）。（共 5 分）

设橡皮绳微元沿侧面向下发生虚位移，其 $z$ 分量为 $\delta z$ （2分），水平分量为 $\delta z\tan\alpha$ （3分），由虚功原理 （共 5 分）

$$
\begin{aligned}
\sum_i \vec{F}_i \cdot \delta\vec{r}_i &= 0 \tag*{\gmark{4分} } \\
  -k(2\pi z\tan\alpha - l)\,\mathrm{d}\theta \cdot \delta z\tan\alpha + \frac{m}{2\pi}\,\mathrm{d}\theta\, g \cdot \delta z &= 0 \tag*{\gmark{4分} } \\
  -k(2\pi z\tan\alpha - l)\tan\alpha + \frac{mg}{2\pi} &= 0 \\
  2\pi z\tan\alpha &= \frac{mg}{2\pi k\tan\alpha} + l \tag*{\gmark{2分} }
\end{aligned}
$$

**【手写评分批注】**笔误扣 1 分，每个式子笔误限 1 处。

### 二、（20 分）

两个质点构成的系统拉氏量为

$$
L = \frac{1}{2}m_1\dot{\vec{r} }_1^{\,2} + \frac{1}{2}m_2\dot{\vec{r} }_2^{\,2} - V(\vec{r}_1 - \vec{r}_2)
$$

- (1) 证明伽利略推动

  $$
  \vec{r}_i \to \vec{r}_i + \vec{v}_0 t
  $$

  是准对称变换，其中 $\vec{v}_0$ 是常数。
- (2) 求此变换对应的诺特守恒量。

**【解答】** **解：**

- (1) 变换为

  $$
  \begin{aligned}
  t' &= t \quad \gmark{(1)} \\
      \vec{r}_i' &= \vec{r}_i + \vec{v}_0 t \quad \gmark{(2)} \tag*{\gmark{共 5 分} } \\
      \dot{\vec{r} }_i' &= \dot{\vec{r} }_i + \vec{v}_0 \quad \gmark{(2)}
  \end{aligned}
  $$

  得（注：原卷解答第二行取无穷小参数 $\vec{v}_0 = \vec{\epsilon}$，且第二项印刷为 $\frac{1}{2}m_2(\dot{\vec{r} }_1 + \vec{\epsilon})^2$，实应为 $\frac{1}{2}m_2(\dot{\vec{r} }_2 + \vec{\epsilon})^2$。）

  $$
  \begin{aligned}
  L'\,\mathrm{d} t' &= \left\{\frac{1}{2}m_1\dot{\vec{r} }_1^{\prime\,2} + \frac{1}{2}m_2\dot{\vec{r} }_2^{\prime\,2} - V(\vec{r}_1' - \vec{r}_2')\right\}\,\mathrm{d} t' \\
      &= \left\{\frac{1}{2}m_1(\dot{\vec{r} }_1 + \vec{\epsilon})^2 + \frac{1}{2}m_2(\dot{\vec{r} }_1 + \vec{\epsilon})^2 - V(\vec{r}_1 - \vec{r}_2)\right\}\,\mathrm{d} t \quad \gmark{(3)} \tag*{\gmark{共 5 分} } \\
      &= L\,\mathrm{d} t + (m_1\dot{\vec{r} }_1 + m_2\dot{\vec{r} }_2)\cdot \vec{\epsilon}\,\mathrm{d} t + \mathcal{O}(\epsilon^2) \quad \gmark{(2)} \\
      &= L\,\mathrm{d} t + \,\mathrm{d}\big\{(m_1\vec{r}_1 + m_2\vec{r}_2)\cdot \vec{\epsilon}\big\} + \mathcal{O}(\epsilon^2) \tag*{\gmark{正负号等笔误扣 1 分} }
  \end{aligned}
  $$

  所以是准对称变换。

- (2) 由

  $$
  \begin{aligned}
  \Delta t &= 0\ \gmark{(1)}, \qquad \Delta\vec{r}_i = \vec{\epsilon} t\ \gmark{(1)}, \qquad \Delta\varphi = (m_1\vec{r}_1 + m_2\vec{r}_2)\cdot \vec{\epsilon}\ \gmark{(1)} \tag*{\gmark{共 5 分} } \\
      \vec{p}_i &= \frac{\partial L}{\partial \dot{\vec{r} }_i} = m_i\dot{\vec{r} }_i \quad (\text{$i$ 不求和})\ \gmark{(2)}
  \end{aligned}
  $$

  $$
  \begin{aligned}
  \underline{-H\Delta t + \vec{p}_i \cdot \Delta\vec{r}_i - \Delta\varphi} &= (m_1\dot{\vec{r} }_1 + m_2\dot{\vec{r} }_2)\cdot \vec{\epsilon} t - (m_1\vec{r}_1 + m_2\vec{r}_2)\cdot \vec{\epsilon} \tag*{\gmark{下划线式 2 分} }
  \end{aligned}
  $$

  守恒量为（注：原卷末项印刷为 $M\vec{r}_c(0)$；由质心匀速运动 $\vec{r}_c(t) = \vec{r}_c(0) + \vec{v}_c t$，严格应为 $-M\vec{r}_c(0)$。）

  $$
  \begin{aligned}
  (m_1\dot{\vec{r} }_1 + m_2\dot{\vec{r} }_2)t - (m_1\vec{r}_1 + m_2\vec{r}_2) &= M(\vec{v}_C t - \vec{r}_c) = M\vec{r}_c(0) \tag*{\gmark{3分} }
  \end{aligned}
  $$

**【手写评分批注】**笔误扣 1 分；每个式子笔误限 1 处。

### 三、（20 分）

自聚焦光线具有轴对称的折射率

$$
n = n_0\sqrt{1 - \alpha^2 r}
$$

柱坐标 $(r, \theta, z)$ 中，$z$ 为光纤轴向坐标，$r$ 为点到光纤中轴的距离。

设在光纤中传播的光线轨迹为 $r = r(z),\,\theta = \theta(z)$。利用费马原理写出相应的拉氏量和拉氏方程。

**【解答】** **解：**光程

$$
\begin{aligned}
S[r, \theta] &= \int_{z_1}^{z_2} n_0\sqrt{1 - \alpha^2 r}\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2} }\,\mathrm{d} z \tag*{\gmark{(5)} }
\end{aligned}
$$

拉氏量为

$$
\begin{aligned}
L &= n_0\sqrt{(1 - \alpha^2 r)(1 + r^{\prime 2} + r^2\theta^{\prime 2})} \tag*{\gmark{(10)} }
\end{aligned}
$$

拉氏方程

$$
\begin{gathered}
\frac{\,\mathrm{d} }{\,\mathrm{d} z}\frac{r'\sqrt{1 - \alpha^2 r} }{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2} } } + \frac{\alpha^2(1 + r^{\prime 2}) + (3\alpha^2 r^2 - 2r)\theta^{\prime 2} }{2\sqrt{(1 - \alpha^2 r)(1 + r^{\prime 2} + r^2\theta^{\prime 2})} } = 0 \tag*{\gmark{(4)} } \\
  \frac{\,\mathrm{d} }{\,\mathrm{d} z}\left(r^2\theta'\sqrt{\frac{1 - \alpha^2 r}{1 + r^{\prime 2} + r^2\theta^{\prime 2} } }\right) = 0 \tag*{\gmark{(4)} }
\end{gathered}
$$

**【手写等价形式与求导展开】**

第一个方程亦可写作（or）：

$$
\gmark{
  \frac{\,\mathrm{d} }{\,\mathrm{d} z}\frac{r'\sqrt{1 - \alpha^2 r} }{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2} } } - \left[-\frac{\alpha^2\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2} } }{2\sqrt{1 - \alpha^2 r} } + \frac{\sqrt{1 - \alpha^2 r}\,\theta^{\prime 2} r}{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2} } }\right] = 0
}
$$

第一式首项对 $z$ 求导展开：

$$
\gmark{
  \begin{aligned}
    \frac{\,\mathrm{d} }{\,\mathrm{d} z}\frac{r'\sqrt{1 - \alpha^2 r} }{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2} } }
    &= \frac{r''\sqrt{1 - \alpha^2 r} }{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2} } } + \frac{r'}{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2} } }\cdot\frac{\left(\frac{1}{2}\right)(-\alpha^2)r'}{\sqrt{1 - \alpha^2 r} } \\
    &\quad + \frac{r'\sqrt{1 - \alpha^2 r}\cdot\left(-\frac{1}{2}\right)(2r'r'' + 2rr'\theta^{\prime 2} + 2r^2\theta'\theta'')}{(1 + r^{\prime 2} + r^2\theta^{\prime 2})^{\frac{3}{2} } }
  \end{aligned}
}
$$

第二式对 $z$ 求导展开：

$$
\gmark{
  \begin{aligned}
    \frac{\,\mathrm{d} }{\,\mathrm{d} z}\left(r^2\theta'\sqrt{\frac{1 - \alpha^2 r}{1 + r^{\prime 2} + r^2\theta^{\prime 2} } }\right)
    &= \sqrt{\frac{1 - \alpha^2 r}{1 + r^{\prime 2} + r^2\theta^{\prime 2} } }\cdot (2rr'\theta' + r^2\theta'') + \frac{r^2\theta'\left(-\frac{\alpha^2}{2}\right)}{\sqrt{1 + r^{\prime 2} + r^2\theta^{\prime 2} } }\cdot\frac{r'}{\sqrt{1 - \alpha^2 r} } \\
    &\quad + r^2\theta'\sqrt{1 - \alpha^2 r}\cdot\frac{-\frac{1}{2}(2r'r'' + 2rr'\theta^{\prime 2} + 2r^2\theta'\theta'')}{(1 + r^{\prime 2} + r^2\theta^{\prime 2})^{\frac{3}{2} } }
  \end{aligned}
}
$$

{**【手写评分批注】**

- **1** 仅写 Lagrange 方程形式给 2 分，每个方程写对给 4 分 / 仅一个方程正确给 6 分。
- **2** 写成含时形式拉氏量给 8 分。

}

### 四、（20 分）

在库伦势 $V = \dfrac{\alpha}{r}$ 中运动的带电粒子，作平面运动，$(r, \theta)$ 为平面的极坐标。令广义坐标 $u = \dfrac{1}{r}$，利用莫培督原理，求粒子的轨迹 $u = u(\theta)$ 满足的方程。

**【解答】** **解：**莫培督原理

$$
\begin{aligned}
0 = \delta\int_{s_1}^{s_2} \,\mathrm{d} s &= \delta\int_{\theta_1}^{\theta_2} \sqrt{2m[E - V(r)]}\sqrt{r^{\prime 2} + r^2}\,\mathrm{d}\theta \\
  &= \delta\int_{\theta_1}^{\theta_2} \sqrt{2m(E - \alpha u)}\sqrt{\frac{1}{u^4}u^{\prime 2} + \frac{1}{u^2} }\,\mathrm{d}\theta \\
  &= \delta\int_{\theta_1}^{\theta_2} \frac{1}{u^2}\sqrt{2m(E - \alpha u)}\sqrt{u^{\prime 2} + u^2}\,\mathrm{d}\theta \tag*{\gmark{(10)} }
\end{aligned}
$$

（写出拉氏方程形式 5 分；以下具体展开与化简共 5 分：$\frac{\partial F}{\partial u'}$ 1 分，$\frac{\partial F}{\partial u}$ 2 分，化简 2 分）
{2pt

$$
\begin{aligned}
&\frac{\,\mathrm{d} }{\,\mathrm{d}\theta}\frac{1}{u^2}\sqrt{E - \alpha u}\frac{u'}{\sqrt{u^{\prime 2} + u^2} } + \frac{2}{u^3}\sqrt{E - \alpha u}\sqrt{u^{\prime 2} + u^2} + \frac{1}{2u^2}\frac{\alpha}{\sqrt{E - \alpha u} }\sqrt{u^{\prime 2} + u^2} \\
  &\qquad - \frac{1}{u}\sqrt{E - \alpha u}\frac{1}{\sqrt{u^{\prime 2} + u^2} } = 0 \\
  &\frac{2}{u}\frac{\sqrt{E - \alpha u} }{\sqrt{u^{\prime 2} + u^2} } + \frac{\alpha}{2\sqrt{E - \alpha u}\sqrt{u^{\prime 2} + u^2} } + \frac{1}{u^2}\sqrt{E - \alpha u}\left(\frac{\,\mathrm{d} }{\,\mathrm{d}\theta}\frac{u'}{\sqrt{u^{\prime 2} + u^2} } - \frac{u}{\sqrt{u^{\prime 2} + u^2} }\right) = 0 \\
  &\frac{2}{u}\frac{\sqrt{E - \alpha u} }{\sqrt{u^{\prime 2} + u^2} } + \frac{\alpha}{2\sqrt{E - \alpha u}\sqrt{u^{\prime 2} + u^2} } \\
  &\qquad + \frac{\sqrt{E - \alpha u} }{u^2}\left(\frac{u''}{\sqrt{u^{\prime 2} + u^2} } - \frac{u^{\prime 2}(u'' + u)}{(u^{\prime 2} + u^2)^{\frac{3}{2} } } - \frac{u}{\sqrt{u^{\prime 2} + u^2} }\right) = 0 \\
  &\frac{2}{u}\frac{\sqrt{E - \alpha u} }{\sqrt{u^{\prime 2} + u^2} } + \frac{\alpha}{2\sqrt{E - \alpha u}\sqrt{u^{\prime 2} + u^2} } + \frac{\sqrt{E - \alpha u} }{u^2}\frac{1}{(u^{\prime 2} + u^2)^{\frac{3}{2} } }(uu'' - 2u^{\prime 2} - u^2) = 0 \\
  &4(E - \alpha u)(u^{\prime 2} + u^2) + \alpha u(u^{\prime 2} + u^2) + 2(E - \alpha u)(uu'' - 2u^{\prime 2} - u^2) = 0 \\
  &2(E - \alpha u)(u^{\prime 2} + u^2) + \alpha u(u^{\prime 2} + u^2) + 2(E - \alpha u)(uu'' - u^{\prime 2}) = 0 \\
  &2(E - \alpha u)uu'' + \alpha uu^{\prime 2} + 2Eu^2 - \alpha u^3 = 0 \\
  &2(E - \alpha u)u'' + \alpha(u^{\prime 2} + u^2) + 2(E - \alpha u)u = 0 \\
  &2(E - \alpha u)u'' + \alpha u^{\prime 2} + 2Eu - \alpha u^2 = 0 \qquad\text{（原卷黑笔手写等价形式）}
\end{aligned}
$$

}
**（注：原卷第四式第三项系数印刷为 $\frac{\sqrt{E - \alpha u} }{u^2}$，通分约去公因子 $u$ 后实应为 $\frac{\sqrt{E - \alpha u} }{u}$，第五式去分母后结果已恢复正确。）**
注：如果把广义能量积分

$$
\begin{gathered}
J = \sqrt{2m(E - \alpha u)}\frac{1}{\sqrt{u^{\prime 2} + u^2} } \quad \gmark{(= C)}, \qquad
  \frac{u^{\prime 2} + u^2}{2(E - \alpha u)} = \frac{m}{J^2}
\end{gathered}
$$

代入，则方程化简为 Binet 方程：$u'' + u = \dfrac{m\alpha}{J^2}$。

**【手写旁注（先用 $r$，后换成 $u$）】**$\displaystyle \sqrt{2m(E - V)}\cdot\frac{-r^2}{\sqrt{r^2 + r^{\prime 2} } } = \mathrm{const}$

{ {**【手写评分批注】**

- **1** 写出首次积分亦视为正确；结果不正确扣 5 分。
- **2** 写出拉氏方程的形式，但没有具体写出表达式扣 5 分。
- **3** 仅用经典形式莫培督原理，无法得出轨迹方程，只给原理分（10）。
- **4** 仅写出莫培督原理形式给 2 分；仅写出 Lagrange 方程形式给两分（2）。
- **5** 使用广义能量，计算出错扣 5 分，未化简扣 2。

} }

### 五、（20%）

考虑弦的横向振动 $\psi = \psi(t, x)$（$x \in [-a, a]$），在小曲率近似下，Lagrange 密度为

$$
\mathcal{L} = \frac{1}{2}\rho(\partial_t \psi)^2 - \frac{1}{2}Y(\partial_x \psi)^2
$$

设弦的两端固定，则任意时刻弦的形状可写成 $(x^2 - a^2)f(x)$，低频近似下可展开为

$$
\psi(t, x) = q_1(t)(x^2 - a^2) + q_2(t)(x^2 - a^2)x
$$

其中 $q_1(t),\,q_2(t)$ 为展开系数，可作为描述弦振动的广义坐标。

- (1) 求拉氏量 $L(t, q, \dot{q})$。
- (2) 写出 $q_1(t),\,q_2(t)$ 满足的运动方程。

**【解答】** **解：**

- (1) （10%）

  $$
  \begin{aligned}
  \partial_t \psi &= \dot{q}_1(t)(x^2 - a^2) + \dot{q}_2(t)(x^2 - a^2)x \\
      \partial_x \psi &= q_1(t)\cdot 2x + q_2(t)(3x^2 - a^2)
  \end{aligned}
  $$

  作用量 $S = \displaystyle\int_{t_1}^{t_2} \,\mathrm{d} t \int_{-a}^{a} \,\mathrm{d} x\,\mathcal{L}$，拉氏量为

  $$
  \begin{aligned}
  L &= \int_{-a}^{a} \,\mathrm{d} x\,\mathcal{L} \\
      &= \frac{1}{2}\rho\dot{q}_1^2 \int_{-a}^{a} (x^2 - a^2)^2 \,\mathrm{d} x + \rho\dot{q}_1\dot{q}_2 \int_{-a}^{a} (x^2 - a^2)^2 x \,\mathrm{d} x + \frac{1}{2}\rho\dot{q}_2^2 \int_{-a}^{a} (x^2 - a^2)^2 x^2 \,\mathrm{d} x \\
      &\quad - \frac{1}{2}Yq_1^2 \int_{-a}^{a} 4x^2 \,\mathrm{d} x - Yq_1 q_2 \int_{-a}^{a} 2x(3x^2 - a^2)\,\mathrm{d} x - \frac{1}{2}Yq_2^2 \int_{-a}^{a} (3x^2 - a^2)^2 \,\mathrm{d} x \\
      &= \frac{1}{2}\rho\dot{q}_1^2 \cdot \frac{16a^5}{15} + \rho\dot{q}_1\dot{q}_2 \cdot 0 + \frac{1}{2}\rho\dot{q}_2^2 \cdot \frac{16a^7}{105} - \frac{1}{2}Yq_1^2 \cdot \frac{8a^3}{3} - Yq_1 q_2 \cdot 0 - \frac{1}{2}Yq_2^2 \cdot \frac{8a^5}{5} \\
      &= \frac{8\rho a^5}{105}(7\dot{q}_1^2 + a^2\dot{q}_2^2) - \frac{4Ya^3}{15}(5q_1^2 + 3a^2 q_2^2) \\
      &\gmark{= \frac{8}{15}\rho a^5 \dot{q}_1^2 + \frac{8}{105}\rho a^7 \dot{q}_2^2 - \frac{4}{3}Ya^3 q_1^2 - \frac{4}{5}a^5 q_2^2}
  \end{aligned}
  $$

**（注：此处红笔手写展开式末项漏写系数 $Y$，实应为 $-\frac{4}{5}Ya^5 q_2^2$。）**
- (2) 运动方程 （10%）

  $$
  \begin{aligned}
  2\rho a^2 \ddot{q}_1 + 5Yq_1 &= 0 \\
      2\rho a^2 \ddot{q}_2 + 21Yq_2 &= 0
  \end{aligned}
  $$

{ {**【手写评分批注】**

- 错一个系数扣 2 分（拉氏量）。
- 没有拉氏量，写出拉氏方程不得分。
- $L$ 未化简扣 4 分；部分化简且方程对扣 2 分。
- 方程错 1 个系数扣 2 分。
- 用场方程 $\rho\partial_t^2 \psi - Y\partial_x^2 \psi = 0$ 推导不出，给 2 分。
- 拉氏量交叉项算错（不为 $0$），$-2$；方程多交叉项 $-2$。
- 错正负号，每个扣 1 分。

} }
