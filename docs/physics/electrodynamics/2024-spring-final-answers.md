---
title: "2024 年春季学期电动力学期末试卷参考解答"
---

# 2024 年春季学期电动力学期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/electrodynamics/2024-spring-final) / **答案** / [试题+答案](/physics/electrodynamics/2024-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/pdf/2024-spring-final-answers.pdf) · [⬇️ 下载 PDF（84 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/electrodynamics/pdf/2024-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/latex/2024-spring-final/2024-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/electrodynamics/raw/2024-spring-final.pdf)

</div>

## 简答（40分）

1. 此拉氏密度具有规范变换$A_\mu(x)\to A'_\mu(x)=A_\mu(x)+\partial_\mu\alpha(x)$下的不变性。所以，它适用于任一规范。

2. 电偶极子的电荷体密度为$\rho(\bm{r})=-\bm{p}\cdot\bm{\nabla}\delta^{(3)}(\bm{r})$. 电场强度分布的散度与旋度分别为$\bm{\nabla}\cdot\bm{E}(\bm{r})=-\bm{p}\cdot\bm{\nabla}\delta^{(3)}(\bm{r})/\epsilon_0$和$\bm{\nabla}\times\bm{E}(\bm{r})=0$.

3. 磁偶极子与外磁场之间的相互作用有效势能为$U=-\bm{\mu}\cdot\bm{B}$. 所以，外磁场施加给磁偶极子的洛伦兹力是：$\bm{F}=-\bm{\nabla}U=\bm{\nabla}(\bm{\mu}\cdot\bm{B})$. 答案$\bm{F}=(\bm{\mu}\cdot\bm{\nabla})\bm{B}$也算正确.

4. 库仑规范中有推迟势：

   $$
   \bm{A}(t,\bm{x})=\frac{\mu_0}{4\pi}\int_V\mathrm{d}^3x'\,\frac{\bm{j}_T(t-|\bm{x}-\bm{x}'|/c,\ \bm{x}')}{|\bm{x}-\bm{x}'|}
   $$

   式中$\bm{j}_T(t',\bm{x}')$是电流密度矢量的横分量(无散分量)。

5. 理想导体的特点是体内无电磁场分布。所以，电磁波在绝缘电磁介质和导体分界面$S$上的边界条件是：

   $$
   \bm{n}\times\bm{E}_1\Big|_S=0,\qquad \frac{\partial E_{1n} }{\partial n}\Big|_S=0,\qquad \bm{n}\times\bm{H}_1\Big|_S=\bm{\alpha}
   $$

   式中$\bm{n}$为分界面的单位法矢量，从导体指向介质。

6. 时空平移对称性。

7. $w$的取值与惯性系的选择无关。这是因为

   $$
   w=\frac{1}{2}\epsilon_0\left(\bm{E}^2-\frac{\bm{B}^2}{\mu_0\epsilon_0}\right)=\frac{1}{2}\epsilon_0\left(\bm{E}^2-c^2\bm{B}^2\right)
   $$

   是一个4-标量。因为$w\neq-\Theta^{00}$，不能把$w$解释为电磁场的能量体密度。

8. 利用电磁学恒等式

   $$
   \int_V\mathrm{d}^3x(x_iJ_j+x_jJ_i)=\frac{1}{3}\dot{\widetilde{\mathscr{D} } }_{ij}
   $$

   可知：

   $$
   \begin{aligned}
   \int_V\mathrm{d}^3x\ x_iJ_j&=\frac{1}{2}\int_V\mathrm{d}^3x(x_iJ_j-x_jJ_i)+\frac{1}{2}\int_V\mathrm{d}^3x(x_iJ_j+x_jJ_i)\\
   &=\epsilon_{ijk}\left[\frac{1}{2}\int_V\mathrm{d}^3x\ \bm{r}\times\bm{J}(t,\bm{r})\right]^k+\frac{1}{6}\dot{\widetilde{\mathscr{D} } }_{ij}\\
   &=\epsilon_{ijk}m^k+\frac{1}{6}\dot{\widetilde{\mathscr{D} } }_{ij}
   \end{aligned}
   $$

   式中

   $$
   \bm{m}=\frac{1}{2}\int_V\mathrm{d}^3x\ \bm{r}\times\bm{J}(t,\bm{r})
   $$

   是电流分布的磁偶极矩矢量。

## 计算（60分）

1. 电磁场的能量体密度和能流密度矢量分别是

   $$
   u=\frac{1}{2}\epsilon_0\bm{E}^2+\frac{1}{2\mu_0}\bm{B}^2,\qquad \bm{S}=\frac{1}{\mu_0}\bm{E}\times\bm{B}
   $$

   所以，

   $$
   \begin{aligned}
   \bm{S}^2&=\frac{1}{\mu_0^2}(\bm{E}\times\bm{B})\cdot(\bm{E}\times\bm{B})=\frac{1}{\mu_0^2}\bm{E}\cdot\Big[\bm{B}\times(\bm{E}\times\bm{B})\Big]\\
   &=\frac{1}{\mu_0^2}\bm{E}\cdot\Big[\bm{B}^2\bm{E}-(\bm{E}\cdot\bm{B})\bm{B}\Big]\\
   &=\frac{1}{\mu_0^2}\Big[\bm{E}^2\bm{B}^2-(\bm{E}\cdot\bm{B})^2\Big]
   \end{aligned}
   $$

   $$
   u^2=\frac{1}{4\mu_0^2}\left(\bm{B}^2+\frac{\bm{E}^2}{c^2}\right)^2=\frac{1}{4\mu_0^2}\left(\bm{B}^2-\frac{\bm{E}^2}{c^2}\right)^2+\frac{1}{\mu_0^2c^2}\bm{E}^2\bm{B}^2
   $$

   以上两式联立可知：

   $$
   \bm{S}^2-c^2u^2=-\frac{1}{\mu_0^2}(\bm{E}\cdot\bm{B})^2-\frac{c^2}{4\mu_0^2}\left(\bm{B}^2-\frac{\bm{E}^2}{c^2}\right)^2
   $$

   注意到$\bm{E}\cdot\bm{B}$和$\bm{B}^2-\bm{E}^2/c^2$是两个著名的4-标量，我们得到结论：$\bm{S}^2-c^2u^2$在洛伦兹推动变换下保持不变。

2. 振荡偶极子的电偶极矩矢量可写成如下复数形式，

   $$
   \bm{p}=\bm{p}_0e^{-i\omega t}=ql\bm{e}_3e^{-i\omega t}
   $$

   它激发的电偶极辐射电磁场的推迟矢势为：

   $$
   \begin{aligned}
   \bm{A}(t,\bm{r})&=\frac{\mu_0e^{ikR} }{4\pi R}\dot{\bm{p} }\\
   &=-i\frac{\mu_0\omega\ ql\ e^{i(kR-\omega t)} }{4\pi R}\bm{e}_3\\
   &=-i\frac{\mu_0\omega\ ql\ e^{i(kR-\omega t)} }{4\pi R}\big(\cos\theta\bm{e}_R-\sin\theta\bm{e}_\theta\big)
   \end{aligned}
   $$

   辐射场的磁感应强度与电场强度分别为：

   $$
   \begin{aligned}
   \bm{B}(t,\bm{r})&=\bm{\nabla}\times\bm{A}(t,\bm{r})\\
   &=ik\bm{e}_R\times\bm{A}(t,\bm{r})\\
   &=\frac{\mu_0\omega^2\ ql\ e^{i(kR-\omega t)} }{4\pi cR}\bm{e}_R\times\big(\cos\theta\bm{e}_R-\sin\theta\bm{e}_\theta\big)\\
   &=-\frac{\mu_0\omega^2\ ql\ e^{i(kR-\omega t)} }{4\pi cR}\sin\theta\bm{e}_\phi\\
   \bm{E}(t,\bm{r})&=\frac{ic^2}{\omega}\bm{\nabla}\times\bm{B}(t,\bm{r})\\
   &=-c\bm{e}_R\times\bm{B}(t,\bm{r})\\
   &=-\frac{\mu_0\omega^2\ ql\ e^{i(kR-\omega t)} }{4\pi R}\sin\theta\bm{e}_\theta
   \end{aligned}
   $$

   $t>0$时刻能流密度矢量的瞬时值是：

   $$
   \bm{S}(t,\bm{r})=\frac{1}{\mu_0}\bm{E}(t,\bm{r})\times\bm{B}(t,\bm{r})=\frac{\mu_0\omega^4q^2l^2\sin^2\theta}{16\pi^2cR^2}\bm{e}_R\cos^2(kR-\omega t)
   $$

   相应的辐射功率瞬时值是：

   $$
   P=\oint_S R^2\mathrm{d}\Omega\bm{e}_R\cdot\bm{S}(t,\bm{r})=\frac{\mu_0\omega^4q^2l^2}{6\pi c}\cos^2(kR-\omega t)
   $$

   其在一个周期内的平均值是：

   $$
   \langle P\rangle=\frac{\omega}{2\pi}\int_0^{2\pi/\omega}P\mathrm{d}t=\frac{\mu_0\omega^4q^2l^2}{12\pi c}
   $$

3. 电场强度复矢量的实部是：

   $$
   \bm{E}(\bm{r},t)=E_0\Big[\bm{e}_1\cos(\omega t-kz)-\bm{e}_2\sin(\omega t-kz)\Big]
   $$

   我们看到：若较早时刻$t_1$的位相$\omega t_1-kz=0$，则$\bm{E}=E_0\bm{e}_1$. 若下一时刻$t_2$的位相$\omega t_2-kz=\pi/2$，则$\bm{E}=-E_0\bm{e}_2$. 这表明逆着电磁波传播方向看，电场强度矢量以角速度$\omega$顺时针旋转。所以，此平面电磁波的极化特性是右旋偏振。

   对于时谐电磁波而言，Faraday电磁感应定律表达为：

   $$
   \bm{\nabla}\times\bm{E}(\bm{r},t)=i\omega\bm{B}(\bm{r},t),\qquad \rightsquigarrow\quad \bm{B}(\bm{r},t)=-\frac{i}{\omega}\bm{\nabla}\times\bm{E}(\bm{r},t)
   $$

   此平面电磁波的磁感应强度和平均能流密度矢量分别为：

   $$
   \begin{aligned}
   \bm{B}(\bm{r},t)&=\frac{k}{\omega}\bm{e}_3\times E_0(\bm{e}_1-i\bm{e}_2)\exp[i(kz-\omega t)]\\
   &=\frac{E_0}{c}(\bm{e}_2+i\bm{e}_1)\exp[i(kz-\omega t)]\\
   \langle\bm{S}\rangle&=\frac{1}{2\mu_0}\mathrm{Re}\Big[\bm{E}^*(\bm{r},t)\times\bm{B}(\bm{r},t))\Big]\\
   &=\frac{E_0^2}{2\mu_0c}\mathrm{Re}\big[(\bm{e}_1+i\bm{e}_2)\times(\bm{e}_2+i\bm{e}_1)\big]\\
   &=\frac{E_0^2}{\mu_0c}\ \bm{e}_3
   \end{aligned}
   $$

   注意到场强与电磁势之间的关系，$\bm{E}=-\bm{\nabla}\phi-\partial_t\bm{A}$，$\bm{B}=\bm{\nabla}\times\bm{A}$. 我们可以试设此平面电磁波的标势$\phi=0$，矢势满足$\bm{E}=i\omega\bm{A}$. 换言之，

   $$
   \phi(t,\bm{r})=0,\qquad \bm{A}(t,\bm{r})=-\frac{i}{\omega}E_0(\bm{e}_1-i\bm{e}_2)\exp[i(kz-\omega t)]
   $$

   显然，这组电磁势是在库仑规范中写出的，$\bm{\nabla}\cdot\bm{A}(t,\bm{r})=0$. 也可以认为选择的是Lorenz规范.
