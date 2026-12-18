---
title: "2022 年春季学期热力学与统计物理（A）期末试卷参考解答"
---

# 2022 年春季学期热力学与统计物理（A）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2022-spring-final) / **答案** / [试题+答案](/physics/thermodynamics-statistical-physics/2022-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2022-spring-final-answers.pdf) · [⬇️ 下载 PDF（80 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2022-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2022-spring-final.pdf)

</div>

【答题中可能用到的数学关系：  

Stirling 公式：当 $N$ 很大时，$\ln N! \simeq N\ln N - N$】

- **一、**

  1. 

  $$
  \begin{aligned}
  z &= \sum_{s} e^{-\beta\varepsilon_s} = 1 + e^{-\beta\varepsilon} \\
      U &= -N\frac{\partial \ln z}{\partial \beta} = N\varepsilon\frac{e^{-\beta\varepsilon} }{1 + e^{-\beta\varepsilon} } = \frac{N\varepsilon}{e^{\beta\varepsilon} + 1} \\
      F &= -Nk_B T\ln z = -Nk_B T\ln\bigl[1 + e^{-\beta\varepsilon}\bigr] \\
      S &= \frac{U - F}{T} = \frac{N\varepsilon/T}{e^{\beta\varepsilon} + 1} + Nk_B\ln\bigl[1 + e^{-\beta\varepsilon}\bigr]
  \end{aligned}
  $$

     低温下：$S = N\frac{\varepsilon}{T}e^{-\beta\varepsilon} + Nk_B e^{-\beta\varepsilon} \sim 0$  

     高温下：$S \simeq \frac{N\varepsilon}{2T} + Nk_B\ln 2 \simeq Nk_B\ln 2$

  2. 低温下：$U \simeq N\varepsilon e^{-\varepsilon/(k_B T)}$  

     高温下：$U \simeq N\varepsilon/2$  

     $U$ 随温度变化如左下图，其中 $\Theta = \varepsilon/k_B$。

  3. 

  $$
  C = \frac{\partial U}{\partial T} = Nk_B\left(\frac{\varepsilon}{k_B T}\right)^2 \frac{e^{\varepsilon/k_B T} }{(e^{\varepsilon/k_B T} + 1)^2}
  $$

     低温下：$C \simeq Nk_B\left(\frac{\varepsilon}{k_B T}\right)^2 e^{-\varepsilon/k_B T} \Rightarrow 0$  

     高温下：$C \simeq \frac{Nk_B}{2}\left(\frac{\varepsilon}{k_B T}\right)^2 \Rightarrow 0$  

     $C$ 随温度变化如右下图，其中 $\Theta = \varepsilon/k_B$。

  <div class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2022-spring-final-answers-fig-01.svg" alt="图 1" /></div>

  <div class="tikz-fig"><img src="/assets/physics/thermodynamics-statistical-physics/2022-spring-final-answers-fig-02.svg" alt="图 2" /></div>

- **二、**

  1. 从玻色统计

     $$
     \bar{n}_i = \frac{1}{e^{\beta\varepsilon_i} - 1} = \frac{1}{e^{\beta\hbar\omega_i} - 1}
     $$

  2. 

  $$
  U = \bar{E} = \sum_{i} (\bar{n}_i + 1/2)\hbar\omega_i = 3N\left[\frac{1}{e^{\beta\hbar\omega_E} - 1} + \frac{1}{2}\right]\hbar\omega_E
  $$

  3. 

  $$
  C = \frac{\partial U}{T} = 3Nk_B\left(\frac{\hbar\omega_E}{k_B T}\right)^2 \frac{e^{\hbar\omega_E/(k_B T)} }{(e^{\hbar\omega_E/(k_B T)} - 1)^2}
  $$

     低温下：$\hbar\omega_E \gg k_B T$，$C \simeq 3N\left(\frac{\hbar\omega_E}{k_B T}\right)^2 e^{-\hbar\omega_E/k_B T}$  

     高温下：$\hbar\omega_E \ll k_B T$，$C \simeq 3Nk_B$

- **三、**

  1. 

  $$
  \begin{aligned}
  g(\varepsilon) &= 2\int \delta[\varepsilon - \varepsilon(\mathbf{p})]\frac{d^2 p}{h^2} = 2\frac{2\pi}{h^2}\int_{0}^{\infty} \delta(\varepsilon - p^2/2m^*) p\,dp \\
      &= \frac{4\pi}{h^2}\left.\frac{p}{p/m^*}\right|_{p^2/2m^*=\varepsilon} = \frac{4\pi m^*}{h^2}
  \end{aligned}
  $$

  2. 

  $$
  \begin{aligned}
  n &= \int_{0}^{\varepsilon_F} g(\varepsilon)\,d\varepsilon = \frac{4\pi m^*}{h^2}\int_{0}^{\varepsilon_F} d\varepsilon = \frac{4\pi m^*}{h^2}\varepsilon_F \\
      \varepsilon_F &= \frac{nh^2}{4\pi m^*} \\
      T_F &= \varepsilon_F/k_B
  \end{aligned}
  $$

  3. 在强简并情况下，只有 Fermi 面附近 $k_B T$ 范围内的电子才参与热运动，因此对热容有共享的电子数目大约为 $g(\varepsilon_F)k_B T$。从能量均分原理，每个参与热运动的电子对热容贡献约为 $3k_B/2$，因此热容约为

     $$
     C \sim 3k_B^2 g(\varepsilon_F)T/2
     $$

     因此低温下热容和温度成正比。

     另外由于二维情况下态密度是能量无关的常数，因此热容不依赖于电子数。

- **四、**

  1. 

  $$
  \begin{aligned}
  z &= \sum_{n=0}^{\infty} e^{-\beta\varepsilon_n} = \frac{e^{-\beta\hbar\omega/2} }{1 - e^{-\beta\hbar\omega} } = \frac{1}{2\sinh\beta\hbar\omega/2} \\
      f &= -k_B T\ln z = k_B T\ln\left[2\sinh\frac{\hbar\omega}{2k_B T}\right] \simeq k_B T\ln\frac{\hbar\omega}{k_B T} \\
      u &= -\frac{\partial \ln z}{\partial \beta} = \frac{\hbar\omega}{2}\frac{\cosh\beta\hbar\omega/2}{\sinh\beta\omega/2} \simeq k_B T \\
      s &= \frac{u - f}{T} = k_B - T\ln\frac{\hbar\omega}{k_B T}
  \end{aligned}
  $$

  2. 

  $$
  \begin{aligned}
  z' &= \sum_{n=1,3,5,\cdots} \omega_n e^{-\beta(n+1/2)\hbar\omega} = 2e^{-3\beta\hbar\omega/2}\frac{1}{1 - e^{-2\beta\hbar\omega} } = \frac{e^{-\beta\hbar\omega/2} }{\sinh\beta\hbar\omega} \\
      f' &= -k_B T\ln z' = \frac{\hbar\omega}{2} + k_B T\ln[\sinh\beta\hbar\omega] = \frac{\hbar\omega}{2} + k_B T\ln\frac{\hbar\omega}{k_B T} \\
      u' &= -\frac{\partial \ln z'}{\partial \beta} = \frac{\hbar\omega}{2} + \hbar\omega\frac{\cosh\beta\hbar\omega}{\sinh\beta\hbar\omega} \simeq \frac{\hbar\omega}{2} + k_B T \\
      s' &= \frac{u' - f'}{T} = k_B - k_B\ln\frac{\hbar\omega}{k_B T} \\
      \Delta f &= \Delta u = \frac{\hbar\omega}{2} \\
      \Delta s &= s' - s = 0
  \end{aligned}
  $$

  3. 

  $$
  \begin{aligned}
  z'' &= \sum_{n=1,3,5,\cdots} e^{-\beta(n+1/2)\hbar\omega} = e^{-3\beta\hbar\omega/2}\frac{1}{1 - e^{-2\beta\hbar\omega} } = \frac{e^{-\beta\hbar\omega/2} }{2\sinh\beta\hbar\omega} \\
      f'' &= -k_B T\ln z'' = \frac{\hbar\omega}{2} + k_B T\ln[2\sinh\beta\hbar\omega] \simeq \frac{\hbar\omega}{2} + k_B T\ln\frac{2\hbar\omega}{k_B T} \\
      u'' &= -\frac{\partial \ln z''}{\partial \beta} = \frac{\hbar\omega}{2} + \hbar\omega\frac{\cosh\beta\hbar\omega}{\sinh\beta\hbar\omega} \simeq \frac{\hbar\omega}{2} + k_B T \\
      \Delta u &= u'' - u = \frac{\hbar\omega}{2} \\
      \Delta f &= f'' - f = \frac{\hbar\omega}{2} + k_B T\ln 2 \\
      s'' &= \frac{u'' - f''}{T} = k_B - k_B\ln\frac{2\hbar\omega}{k_B T} \\
      \Delta s &= s'' - s = -k_B\ln 2
  \end{aligned}
  $$

- **五、**

  1. 假设有 $N_+$ 原子自旋为 $1$，有 $N_- = N - N_+$ 个原子自旋为 $-1$，则系统自旋为

     $$
     \begin{aligned}
     M/\mu &= \sum_{i} s_i = N_+ - N_- = 2N_+ - N \quad \Rightarrow \\
         N_+ &= \frac{N + M/\mu}{2} \qquad N_- = \frac{N - M/\mu}{2} \\
         \Omega &= C_N^{N_+} = \frac{N!}{N_+! N_-!} \\
         \ln\Omega &= N\ln N - N_+\ln N_+ - N_-\ln N_- \\
         &= N\ln N - \frac{N + M/\mu}{2}\ln\frac{N + M/\mu}{2} - \frac{N - M/\mu}{2}\ln\frac{N - M/\mu}{2}
     \end{aligned}
     $$

  2. 磁矩为 $M$ 时，系统的能量为

     $$
     E = -\frac{J}{N\mu^2}M^2 - HM + NJ
     $$

     $$
     \begin{aligned}
     \beta &= \frac{1}{k_B T} = \left(\frac{\partial \ln\Omega}{\partial E}\right) = \left(\frac{\partial \ln\Omega}{\partial M}\right)\left(\frac{\partial M}{\partial E}\right) \\
         &= \frac{-1}{2JM/(N\mu^2) + H}\left[-\frac{1}{2\mu}\ln\frac{N + M/\mu}{2} + \frac{1}{2\mu}\ln\frac{N - M/\mu}{2}\right] \\
         &= \frac{1}{4JM/(N\mu) + 2H\mu}\ln\frac{N + M/\mu}{N - M/\mu}
     \end{aligned}
     $$

  3. 从上题可以解出

     $$
     \begin{aligned}
     \frac{M}{N\mu} &= \tanh\frac{2H\mu + 4JM/(N\mu)}{k_B T} = \tanh\left[\frac{2H\mu}{k_B T} + \frac{4J}{k_B T}\frac{M}{N\mu}\right] \\
         &\xRightarrow{H\to 0} \tanh\left[\frac{4J}{k_B T}\frac{M}{N\mu}\right]
     \end{aligned}
     $$

     用图解法可以得到 $M$ 具有非零解的条件是 $4J/k_B T > 1$，因此有自发磁矩的温度低于 $T_c = 4J/k_B$。
