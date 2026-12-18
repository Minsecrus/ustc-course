---
title: "2023 年春季学期热力学与统计物理（A）期末试卷参考解答"
---

# 2023 年春季学期热力学与统计物理（A）期末试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2023-spring-final) / **答案** / [试题+答案](/physics/thermodynamics-statistical-physics/2023-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2023-spring-final-answers.pdf) · [⬇️ 下载 PDF（59 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2023-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2023-spring-final/2023-spring-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2023-spring-final.pdf)

</div>

- **一、**

  1. 

  $$
  \begin{aligned}
  z &= 1+e^{-\beta\varepsilon}\\
  U &= -N\Big(\frac{\partial\ln z}{\partial\beta}\Big)=\frac{N\varepsilon}{e^{\beta\varepsilon}+1}\\
  S &= Nk_B\ln z+\frac{U}{T}=Nk_B\ln(1+e^{-\beta\varepsilon})+Nk_B\frac{\beta\varepsilon}{e^{\beta\varepsilon}+1}
  \end{aligned}
  $$

  2. 

  $$
  C=\Big(\frac{\partial U}{\partial T}\Big)=Nk_B\Big(\frac{\varepsilon}{k_BT}\Big)^2\frac{e^{\beta\varepsilon} }{(e^{\beta\varepsilon}+1)^2}
  $$

  3. 

  $$
  \begin{aligned}
  U &= \overline{n_0\times 0+n_1\times\varepsilon}=\overline{n_1}\varepsilon\\
  \overline{n_1} &= U/\varepsilon=N\frac{1}{e^{\beta\varepsilon}+1}\\
  \overline{n_0} &= \overline{N-n_1}=N_1-\overline{n_1}=N\frac{e^{\beta\varepsilon} }{e^{\beta\varepsilon}+1}
  \end{aligned}
  $$

  4. 

  $$
  \begin{aligned}
  \Delta n_1^2 &= \Big(\frac{\partial n_1}{\partial(-\beta\varepsilon)}\Big)=N\frac{e^{\beta\varepsilon} }{(e^{\beta\varepsilon}+1)^2}\\
  \Delta n_0^2 &= \overline{n_0^2}-\overline{n_0}^2=\overline{(N-n_1)^2}-(N-\overline{n_1})^2\\
  &= \overline{N^2-2Nn_1+n_1^2}-(N^2-2N\overline{n_1}+\overline{n_1}^2)\\
  &= (N^2-2N\overline{n_1}+\overline{n_1^2}-(N^2-2N\overline{n_1}+\overline{n_1}^2)\\
  &= \overline{n_1^2}-\overline{n_1}^2=\Delta n_1^2=N\frac{e^{\beta\varepsilon} }{(e^{\beta\varepsilon}+1)^2}
  \end{aligned}
  $$

- **二、**

  1. 

  $$
  z=\sum_{l_z=-\infty}^{\infty}e^{-\hbar^2l_z^2/(2Ik_BT)}=\sum_{l_z=-\infty}^{\infty}e^{-l_z^2\Theta_r/T}\qquad \Theta_r=\hbar^2/(2Ik_B)
  $$

  2. 

  $$
  \frac{a_{|l_z|=1} }{a_{l_z=0} }=\frac{a_{l_z=1}+a_{l_z=-1} }{a_{l_z=0} }=\frac{2e^{-1^2\Theta_r/T} }{e^{-0^2\Theta_r/T} }=2e^{-\Theta_r/T}
  $$

  3. 

  $$
  \begin{aligned}
  z &= \int_{-\infty}^{\infty}dl_z\,e^{-l_z^2\Theta_r/T}=\sqrt{\frac{T}{\Theta_r} }\int_{-\infty}^{\infty}dx\,e^{-x^2}=\sqrt{\frac{\pi T}{\Theta_r} }\\
  U &= Nk_BT^2\Big(\frac{\partial\ln z}{\partial T}\Big)=Nk_BT^2\frac{1}{2T}=\frac12Nk_BT\\
  C &= \Big(\frac{\partial U}{\partial T}\Big)=\frac12Nk_B
  \end{aligned}
  $$

- **三、**

  1. 

  $$
  \begin{aligned}
  g(\varepsilon) &= 2\int\delta[\varepsilon-\varepsilon(\mathbf{p})]\frac{d^2p\,d^2r}{h^2}=\frac{4\pi}{h^2}\int\delta(\varepsilon-c\sqrt{p})\,p\,dp\\
  &= \frac{4\pi}{h^2}\frac{p}{cp^{-1/2}/2}\bigg|_{p=(\varepsilon/c)^2}=\frac{8\pi}{h^2c^4}\varepsilon^3
  \end{aligned}
  $$

  2. 低温下

     $$
     \begin{aligned}
     U &= \int_0^{\infty}\varepsilon g(\varepsilon)\frac{1}{e^{\beta\varepsilon}-1}d\varepsilon=\frac{8\pi}{h^2c^4}\int_0^{\infty}\frac{\varepsilon^4}{e^{\beta\varepsilon}-1}d\varepsilon\\
     &= \frac{8\pi}{h^2c^4}(k_BT)^5\int_0^{\infty}\frac{x^4}{e^x-1}dx\propto T^5
     \end{aligned}
     $$

  3. 

  $$
  C=\Big(\frac{\partial U}{\partial T}\Big)=\frac{40\pi}{h^2c^4}k_B^5T^4\int_0^{\infty}\frac{x^4}{e^x-1}dx\propto T^4
  $$

- **四、**

  1. 

  $$
  \begin{aligned}
  \Xi &= \big[1+2e^{-\beta(\varepsilon-\mu)}+e^{-\beta(2\varepsilon+U-2\mu)}\big]^N\\
  n &= \frac1N\Big(\frac{\partial\ln\Xi}{\partial-\beta\varepsilon}\Big)=\frac{2e^{-\beta(\varepsilon-\mu)}+2e^{-\beta(2\varepsilon+U-2\mu)} }{1+2e^{-\beta(\varepsilon-\mu)}+e^{-\beta(2\varepsilon+U-2\mu)} }
  \end{aligned}
  $$

     $$
     \overset{\beta=\infty}{=}
     \begin{cases}
     0 & \mu<\varepsilon\\
     1 & \varepsilon<\mu<2\varepsilon+U\\
     2 & \mu>2\varepsilon+U
     \end{cases}
     $$

  2. 因为 $n_\uparrow$ 只能是 0 或者 1，这两个值都满足 $n_\uparrow^2=n_\uparrow$，所以 $\overline{n_\uparrow^2}=\overline{n_\uparrow}$。同理，$\overline{n_\downarrow^2}=\overline{n_\downarrow}$。

  3. 

  $$
  \begin{aligned}
  m^2 &= \overline{(n_\uparrow-n_\downarrow)^2}=\overline{n_\uparrow^2+n_\downarrow^2-2n_\uparrow n_\downarrow}\\
  &= \overline{n_\uparrow+n_\downarrow}-2\overline{n_\uparrow n_\downarrow}=\overline{n}-2\Big(\frac{\partial\ln\Xi}{\partial-\beta U}\Big)\\
  &= \frac{2e^{-\beta(\varepsilon-\mu)}+2e^{-\beta(2\varepsilon+U-2\mu)} }{1+2e^{-\beta(\varepsilon-\mu)}+e^{-\beta(2\varepsilon+U-2\mu)} }-2\frac{e^{-\beta(2\varepsilon+U-2\mu)} }{1+2e^{-\beta(\varepsilon-\mu)}+e^{-\beta(2\varepsilon+U-2\mu)} }\\
  &= \frac{2e^{-\beta(\varepsilon-\mu)} }{1+2e^{-\beta(\varepsilon-\mu)}+e^{-\beta(2\varepsilon+U-2\mu)} }
  \end{aligned}
  $$

  4. （原解答第 3、4 问合并给出，接上一问结果）

     $$
     m^2=\frac{2e^{-\beta(\varepsilon-\mu)} }{1+2e^{-\beta(\varepsilon-\mu)}+e^{-\beta(2\varepsilon+U-2\mu)} }
     =\begin{cases}
     0 & \mu<\varepsilon\\
     1 & \varepsilon<\mu<2\varepsilon+U\\
     0 & \mu>2\varepsilon+U
     \end{cases}
     $$

- **五、**

  1. 不考虑重力的影响，

     $$
     \begin{aligned}
     \varepsilon &= \frac{\mathbf{p}^2}{2m}\\
     z &= \int e^{-\beta\varepsilon(\mathbf{p})}\frac{d^3p\,d^3r}{h^3}=AH\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}\\
     U &= Nk_BT^2\Big(\frac{\partial\ln z}{\partial T}\Big)=3Nk_BT/2\\
     C_{AH} &= \Big(\frac{\partial U}{\partial T}\Big)_{AH}=\frac{3Nk_B}{2}
     \end{aligned}
     $$

  2. 

  $$
  \begin{aligned}
  \varepsilon &= \varepsilon(\mathbf{p},\mathbf{r})=\frac{\mathbf{p}^2}{2m}+mgz\\
  z &= \int e^{-\beta\varepsilon(\mathbf{p},\mathbf{r})}\frac{d^3p\,d^3r}{h^3}=\frac{4\pi A}{h^3}\int_0^{\infty}e^{-p^2/(2mk_BT)}p^2dp\int_0^He^{-mgz/(k_BT)}dz\\
  &= \frac{4\pi A}{h^3}(2mk_BT)^{3/2}\int_0^{\infty}x^2e^{-x^2}dx\times(k_BT/mg)\int_0^{mgH/k_BT}e^{-t}dt\\
  &= A\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}\frac{k_BT\big(1-e^{-mgH/k_BT}\big)}{mg}\\
  &= A\Big(\frac{2\pi mk_BT}{h^2}\Big)^{3/2}\frac{k_BT\big(1-e^{-\Theta_H/T}\big)}{mg}\qquad\qquad \Theta_H=mgH/k_B\\
  U &= Nk_BT^2\Big(\frac{\partial\ln z}{\partial T}\Big)=Nk_BT^2\Big(\frac32\frac1T+\frac1T-\frac{\Theta_H}{T^2}\frac{e^{-\Theta_H/T} }{1-e^{-\Theta_H/T} }\Big)\\
  &= \frac{5Nk_BT}{2}-Nk_B\Theta_H\frac{1}{e^{\Theta_H/T}-1}
  \end{aligned}
  $$

  3. 

  $$
  C_{AH}=\Big(\frac{\partial U}{\partial T}\Big)_{AH}=\frac{5Nk_B}{2}-Nk_B\Big(\frac{\Theta_H}{T}\Big)^2\frac{e^{\Theta_H/T} }{(e^{\Theta_H/T}-1)^2}
  $$

  4. 在实验室里，$H\sim1$~m，$\Theta_H=mgH/k_B\sim0.05$~K。因此一般有 $\Theta_H/T\ll1$，

     $$
     \begin{aligned}
     U &\simeq \frac{5Nk_BT}{2}-Nk_B\Theta_H\frac{1}{\Theta_H/T}=\frac{3Nk_BT}{2}\\
     C_{AH} &\simeq \frac{5Nk_B}{2}-Nk_B\Big(\frac{\Theta_H}{T}\Big)^2\frac{1}{(\Theta_H/T)^2}=\frac{3Nk_B}{2}
     \end{aligned}
     $$

     因此在实验室中可以忽略重力的作用。
