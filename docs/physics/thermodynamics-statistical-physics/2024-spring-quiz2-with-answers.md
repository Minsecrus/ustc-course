---
title: "2024 年春季学期热力学与统计物理（A）第二次小测验试卷及参考解答"
---

# 2024 年春季学期热力学与统计物理（A）第二次小测验试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2024-spring-quiz2) / [答案](/physics/thermodynamics-statistical-physics/2024-spring-quiz2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-quiz2-with-answers.pdf) · [⬇️ 下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-quiz2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2024-spring-quiz2/2024-spring-quiz2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2024-spring-quiz2.pdf)

</div>

1. red{[原题缺失，仅存参考答案]}

   **【解答】** 

   $$
   T\simeq655\,\mathrm{eV}=7.6\times10^{6}\ \mathrm{K}
   $$

2. red{[原题缺失，仅存参考答案]}

   **【解答】** 

   $$
   \begin{aligned}
   \mu_{\mathrm{p} }&=m_{\mathrm{p} }c^2+k_{\mathrm{B} }T\ln\bigl(n_{\mathrm{p} }\lambda_{\mathrm{p} }^3\bigr)-k_{\mathrm{B} }T\ln2\\
   \mu_{\mathrm{e} }&=m_{\mathrm{e} }c^2+k_{\mathrm{B} }T\ln\bigl(n_{\mathrm{e} }\lambda_{\mathrm{e} }^3\bigr)-k_{\mathrm{B} }T\ln2\\
   \mu_{\mathrm{H} }&=m_{\mathrm{H} }c^2+k_{\mathrm{B} }T\ln\bigl(n_{\mathrm{H} }\lambda_{\mathrm{H} }^3\bigr)-k_{\mathrm{B} }T\ln4
   \end{aligned}
   $$

   化学平衡条件：

   $$
   \mu_{\mathrm{p} }+\mu_{\mathrm{e} }=\mu_{\mathrm{H} }
   $$

   以及近似：

   $$
   \lambda_{\mathrm{H} }\approx\lambda_{\mathrm{p} }
   $$

   得到：

   $$
   n_{\mathrm{H} }=n_{\mathrm{p} }n_{\mathrm{e} }\lambda_{\mathrm{e} }^3e^{\chi_{\mathrm{H} }/k_{\mathrm{B} }T}
   $$

   方法二：

   $$
   \begin{aligned}
   \frac{n_{\mathrm{p} } }{n_{\mathrm{H} } }&=\frac{g_{\mathrm{p} }g_{\mathrm{e} } }{g_{\mathrm{H} } }\exp\bigl[-\bigl(\chi_{\mathrm{H} }+p^2/2m_{\mathrm{e} }\bigr)/k_mT\bigr]\frac{\mathrm{d}^3p}{h^3}\frac{1}{n_{\mathrm{e} } }\\
   &=\exp\left(-\chi_{\mathrm{H} }/k_{\mathrm{B} }T\right)\frac{1}{n_{\mathrm{e} }h^3}\iiint\exp\left(-\frac{p^2}{2m_{\mathrm{e} }k_{\mathrm{B} }T}\right)\mathrm{d}p_x\mathrm{d}p_y\mathrm{d}p_z\\
   &=\exp\left(-\chi_{\mathrm{H} }/k_{\mathrm{B} }T\right)\left(\frac{2\pi m_{\mathrm{e} }k_{\mathrm{B} }T}{h^2}\right)^{3/2}\frac{1}{n_{\mathrm{e} } }\\
   &=\exp\left(-\chi_{\mathrm{H} }/k_{\mathrm{B} }T\right)\frac{1}{n_{\mathrm{e} }\lambda_{\mathrm{e} }^3}
   \end{aligned}
   $$

   因此有：

   $$
   n_{\mathrm{H} }=n_{\mathrm{p} }n_{\mathrm{e} }\lambda_{\mathrm{e} }^3e^{\chi_{\mathrm{H} }/k_{\mathrm{B} }T}
   $$

3. red{[原题缺失，仅存参考答案]}

   **【解答】** 化学平衡条件：

   $$
   \mu_{\mathrm{u} }=\mu_{\mathrm{d} }=\mu_{\mathrm{s} }\equiv\mu
   $$

   重子数守恒 ($n\propto p_{\mathrm{F} }^3=\mu^3$)：

   $$
   2\mu_{\mathrm{i} }^3=3\mu_{\mathrm{f} }^3
   $$

   已取原子单位制：$\hbar=c=1$。其中 $\mu_{\mathrm{i} },\mu_{\mathrm{f} }$ 分别为初始（ud 夸克态）和末态 (uds 夸克态) 的化学势。

   则末态和初态单位体积的能量 ($\varepsilon\propto\mu^4$) 比为：

   $$
   \frac{\varepsilon_{\mathrm{f} } }{\varepsilon_{\mathrm{i} } }=\frac{3\mu_{\mathrm{f} }^4}{2\mu_{\mathrm{i} }^4}=\frac{3}{2}\left(\frac{2}{3}\right)^{4/3}=\left(\frac{2}{3}\right)^{1/3}<1
   $$

   注：因为 $n_{\mathrm{u} }=n_{\mathrm{d} }=n_{\mathrm{s} }$，电中性条件自动满足。

   如果 s 夸克的质量不能忽略，则：

   $$
   n_{\mathrm{s} }=\frac{p_{\mathrm{F} }^3}{\pi^2}=\frac{\left(\mu^2-m_{\mathrm{s} }^2\right)^{3/2} }{\pi^2}<\frac{\mu_{\mathrm{F} }^3}{\pi^2}=n_{\mathrm{u} }=n_{\mathrm{d} }
   $$

   则单位体积的夸克贡献的电荷密度为：

   $$
   \frac{\rho_{\mathrm{Quark} } }{e}=\frac{2}{3}n_{\mathrm{u} }-\frac{1}{3}n_{\mathrm{d} }-\frac{1}{3}n_{\mathrm{s} }=\frac{1}{3}\left(n_{\mathrm{u} }-n_{\mathrm{s} }\right)>0
   $$

   因此，需要一些电子维持整体电中性。

4. red{[原题缺失，仅存参考答案]}

   **【解答】** 量级估算。$\rho\simeq\rho_c$，因此电子的费米动量 $p_{\mathrm{F} }\simeq m_{\mathrm{e} }$(介于相对论与非相对论过渡区域)，

   $$
   \begin{aligned}
   n_{\mathrm{e} }&=\frac{p_{\mathrm{F} }^3}{3\pi^2}\\
   p_{\mathrm{deg} }&=\frac{p_{\mathrm{F} }^4}{12\pi^2}=n_{\mathrm{e} }\frac{p_{\mathrm{F} } }{4}\text{(相对论性粒子)}\\
   p_{\mathrm{deg} }&=\frac{p_{\mathrm{F} }^5}{15\pi^2m_{\mathrm{e} } }=n_{\mathrm{e} }\frac{p_{\mathrm{F} }^2}{5m_{\mathrm{e} } }\text{(非相对论性粒子)}
   \end{aligned}
   $$

   如果 $p_{\mathrm{F} }\simeq m_{\mathrm{e} }$，上式两个压强公式给出几乎相同的结果。气体（理想气体）压强：

   $$
   p_{\mathrm{gas} }\simeq n_{\mathrm{e} }k_{\mathrm{B} }T
   $$

   利用条件：$p_{\mathrm{gas} }\ge p_{\mathrm{deg} }$，得到：

   $$
   T\ge\frac{1}{4}m_{\mathrm{e} }=\frac{1}{4}0.511\,\mathrm{MeV}\simeq1.5\times10^{9}\,\mathrm{K}
   $$

5. red{[原题缺失，仅存参考答案]}

   **【解答】** 

   $$
   D(\varepsilon)\mathrm{d}\varepsilon=\frac{g\mathrm{d}^2p}{h^2}=\frac{4\pi\varepsilon\mathrm{d}\varepsilon}{(hc)^2}=D(\omega)d\omega
   $$

   因此有：

   $$
   D(\omega)=\frac{\omega}{\pi c^2}
   $$

   单位体积的能量密度：

   $$
   u(\omega,T)d\omega=\frac{\hbar\omega D(\omega)\mathrm{d}\omega}{e^{\hbar\omega/k_{\mathrm{B} }T}-1}=\frac{\hbar\omega^2}{\pi c^2}\frac{1}{e^{\hbar\omega/k_BT-1} }\mathrm{d}\omega
   $$

   即：

   $$
   u(\omega,T)=\frac{\hbar\omega^2}{\pi c^2}\frac{1}{e^{\hbar\omega/k_BT-1} }
   $$

   积分可得：

   $$
   u=\int\frac{\hbar\omega^2}{\pi c^2}\frac{\mathrm{d}\omega}{e^{\hbar\omega/k_{\mathrm{B} }T-1} }=\left(\frac{k_{\mathrm{B} }T}{\hbar}\right)^3\frac{\hbar}{\pi c^2}\int\frac{x^2dx}{e^x-1}=\frac{\zeta(3)}{\pi}\frac{(k_{\mathrm{B} }T)^3}{(\hbar c)^2}
   $$

   黑体单位长度上的流量：

   $$
   F=uc\frac{2\int_0^{\frac{\pi}{2} }\cos\theta d\theta}{2\pi}=\frac{1}{\pi}uc=\frac{\zeta(3)}{\pi^2}\frac{k_{\mathrm{B} }^3T^3}{\hbar^2c}\propto T^3
   $$
