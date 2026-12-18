---
title: "2024 年春季学期热力学与统计物理（A）第二次小测验试卷及参考解答"
---

# 2024 年春季学期热力学与统计物理（A）第二次小测验试卷及参考解答

<div class="exam-links">

阅读：[试题](/physics/thermodynamics-statistical-physics/2024-spring-quiz2) / [答案](/physics/thermodynamics-statistical-physics/2024-spring-quiz2-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-quiz2-with-answers.pdf) · [⬇️ 下载 PDF（69 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermodynamics-statistical-physics/pdf/2024-spring-quiz2-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/latex/2024-spring-quiz2/2024-spring-quiz2.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermodynamics-statistical-physics/raw/2024-spring-quiz2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span style="color: red">[原题缺失，仅存参考答案]</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{equation}
T\simeq655\,\mathrm{eV}=7.6\times10^{6}\ \mathrm{K}
\end{equation}</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span style="color: red">[原题缺失，仅存参考答案]</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{align}
\mu_{\mathrm{p}}&amp;=m_{\mathrm{p}}c^2+k_{\mathrm{B}}T\ln\bigl(n_{\mathrm{p}}\lambda_{\mathrm{p}}^3\bigr)-k_{\mathrm{B}}T\ln2\\
\mu_{\mathrm{e}}&amp;=m_{\mathrm{e}}c^2+k_{\mathrm{B}}T\ln\bigl(n_{\mathrm{e}}\lambda_{\mathrm{e}}^3\bigr)-k_{\mathrm{B}}T\ln2\\
\mu_{\mathrm{H}}&amp;=m_{\mathrm{H}}c^2+k_{\mathrm{B}}T\ln\bigl(n_{\mathrm{H}}\lambda_{\mathrm{H}}^3\bigr)-k_{\mathrm{B}}T\ln4
\end{align}</span> 化学平衡条件： <span class="tex-math tex-display">\begin{equation}
\mu_{\mathrm{p}}+\mu_{\mathrm{e}}=\mu_{\mathrm{H}}
\end{equation}</span> 以及近似： <span class="tex-math tex-display">\begin{equation}
\lambda_{\mathrm{H}}\approx\lambda_{\mathrm{p}}
\end{equation}</span> 得到： <span class="tex-math tex-display">\begin{equation}
n_{\mathrm{H}}=n_{\mathrm{p}}n_{\mathrm{e}}\lambda_{\mathrm{e}}^3e^{\chi_{\mathrm{H}}/k_{\mathrm{B}}T}
\end{equation}</span> 方法二： <span class="tex-math tex-display">\begin{align}
\frac{n_{\mathrm{p}}}{n_{\mathrm{H}}}&amp;=\frac{g_{\mathrm{p}}g_{\mathrm{e}}}{g_{\mathrm{H}}}\exp\bigl[-\bigl(\chi_{\mathrm{H}}+p^2/2m_{\mathrm{e}}\bigr)/k_mT\bigr]\frac{\mathrm{d}^3p}{h^3}\frac{1}{n_{\mathrm{e}}}\\
&amp;=\exp\left(-\chi_{\mathrm{H}}/k_{\mathrm{B}}T\right)\frac{1}{n_{\mathrm{e}}h^3}\iiint\exp\left(-\frac{p^2}{2m_{\mathrm{e}}k_{\mathrm{B}}T}\right)\mathrm{d}p_x\mathrm{d}p_y\mathrm{d}p_z\\
&amp;=\exp\left(-\chi_{\mathrm{H}}/k_{\mathrm{B}}T\right)\left(\frac{2\pi m_{\mathrm{e}}k_{\mathrm{B}}T}{h^2}\right)^{3/2}\frac{1}{n_{\mathrm{e}}}\\
&amp;=\exp\left(-\chi_{\mathrm{H}}/k_{\mathrm{B}}T\right)\frac{1}{n_{\mathrm{e}}\lambda_{\mathrm{e}}^3}
\end{align}</span> 因此有： <span class="tex-math tex-display">\begin{equation}
n_{\mathrm{H}}=n_{\mathrm{p}}n_{\mathrm{e}}\lambda_{\mathrm{e}}^3e^{\chi_{\mathrm{H}}/k_{\mathrm{B}}T}
\end{equation}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span style="color: red">[原题缺失，仅存参考答案]</span></p>
<p><strong>【解答】</strong> 化学平衡条件： <span class="tex-math tex-display">\begin{equation}
\mu_{\mathrm{u}}=\mu_{\mathrm{d}}=\mu_{\mathrm{s}}\equiv\mu
\end{equation}</span> 重子数守恒 (<span class="tex-math">n\propto p_{\mathrm{F}}^3=\mu^3</span>)： <span class="tex-math tex-display">\begin{equation}
2\mu_{\mathrm{i}}^3=3\mu_{\mathrm{f}}^3
\end{equation}</span> 已取原子单位制：<span class="tex-math">\hbar=c=1</span>。其中 <span class="tex-math">\mu_{\mathrm{i}},\mu_{\mathrm{f}}</span> 分别为初始（ud 夸克态）和末态 (uds 夸克态) 的化学势。</p>
<p>则末态和初态单位体积的能量 (<span class="tex-math">\varepsilon\propto\mu^4</span>) 比为： <span class="tex-math tex-display">\begin{equation}
\frac{\varepsilon_{\mathrm{f}}}{\varepsilon_{\mathrm{i}}}=\frac{3\mu_{\mathrm{f}}^4}{2\mu_{\mathrm{i}}^4}=\frac{3}{2}\left(\frac{2}{3}\right)^{4/3}=\left(\frac{2}{3}\right)^{1/3}&lt;1
\end{equation}</span> 注：因为 <span class="tex-math">n_{\mathrm{u}}=n_{\mathrm{d}}=n_{\mathrm{s}}</span>，电中性条件自动满足。</p>
<p>如果 s 夸克的质量不能忽略，则： <span class="tex-math tex-display">\begin{equation}
n_{\mathrm{s}}=\frac{p_{\mathrm{F}}^3}{\pi^2}=\frac{\left(\mu^2-m_{\mathrm{s}}^2\right)^{3/2}}{\pi^2}&lt;\frac{\mu_{\mathrm{F}}^3}{\pi^2}=n_{\mathrm{u}}=n_{\mathrm{d}}
\end{equation}</span> 则单位体积的夸克贡献的电荷密度为： <span class="tex-math tex-display">\begin{equation}
\frac{\rho_{\mathrm{Quark}}}{e}=\frac{2}{3}n_{\mathrm{u}}-\frac{1}{3}n_{\mathrm{d}}-\frac{1}{3}n_{\mathrm{s}}=\frac{1}{3}\left(n_{\mathrm{u}}-n_{\mathrm{s}}\right)&gt;0
\end{equation}</span> 因此，需要一些电子维持整体电中性。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span style="color: red">[原题缺失，仅存参考答案]</span></p>
<p><strong>【解答】</strong> 量级估算。<span class="tex-math">\rho\simeq\rho_c</span>，因此电子的费米动量 <span class="tex-math">p_{\mathrm{F}}\simeq m_{\mathrm{e}}</span>(介于相对论与非相对论过渡区域)， <span class="tex-math tex-display">\begin{align}
n_{\mathrm{e}}&amp;=\frac{p_{\mathrm{F}}^3}{3\pi^2}\\
p_{\mathrm{deg}}&amp;=\frac{p_{\mathrm{F}}^4}{12\pi^2}=n_{\mathrm{e}}\frac{p_{\mathrm{F}}}{4}\text{(相对论性粒子)}\\
p_{\mathrm{deg}}&amp;=\frac{p_{\mathrm{F}}^5}{15\pi^2m_{\mathrm{e}}}=n_{\mathrm{e}}\frac{p_{\mathrm{F}}^2}{5m_{\mathrm{e}}}\text{(非相对论性粒子)}
\end{align}</span> 如果 <span class="tex-math">p_{\mathrm{F}}\simeq m_{\mathrm{e}}</span>，上式两个压强公式给出几乎相同的结果。气体（理想气体）压强： <span class="tex-math tex-display">\begin{equation}
p_{\mathrm{gas}}\simeq n_{\mathrm{e}}k_{\mathrm{B}}T
\end{equation}</span> 利用条件：<span class="tex-math">p_{\mathrm{gas}}\ge p_{\mathrm{deg}}</span>，得到： <span class="tex-math tex-display">\begin{equation}
T\ge\frac{1}{4}m_{\mathrm{e}}=\frac{1}{4}0.511\,\mathrm{MeV}\simeq1.5\times10^{9}\,\mathrm{K}
\end{equation}</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span style="color: red">[原题缺失，仅存参考答案]</span></p>
<p><strong>【解答】</strong> <span class="tex-math tex-display">\begin{equation}
D(\varepsilon)\mathrm{d}\varepsilon=\frac{g\mathrm{d}^2p}{h^2}=\frac{4\pi\varepsilon\mathrm{d}\varepsilon}{(hc)^2}=D(\omega)d\omega
\end{equation}</span> 因此有： <span class="tex-math tex-display">\begin{equation}
D(\omega)=\frac{\omega}{\pi c^2}
\end{equation}</span> 单位体积的能量密度： <span class="tex-math tex-display">\begin{equation}
u(\omega,T)d\omega=\frac{\hbar\omega D(\omega)\mathrm{d}\omega}{e^{\hbar\omega/k_{\mathrm{B}}T}-1}=\frac{\hbar\omega^2}{\pi c^2}\frac{1}{e^{\hbar\omega/k_BT-1}}\mathrm{d}\omega
\end{equation}</span> 即： <span class="tex-math tex-display">\begin{equation}
u(\omega,T)=\frac{\hbar\omega^2}{\pi c^2}\frac{1}{e^{\hbar\omega/k_BT-1}}
\end{equation}</span> 积分可得： <span class="tex-math tex-display">\begin{equation}
u=\int\frac{\hbar\omega^2}{\pi c^2}\frac{\mathrm{d}\omega}{e^{\hbar\omega/k_{\mathrm{B}}T-1}}=\left(\frac{k_{\mathrm{B}}T}{\hbar}\right)^3\frac{\hbar}{\pi c^2}\int\frac{x^2dx}{e^x-1}=\frac{\zeta(3)}{\pi}\frac{(k_{\mathrm{B}}T)^3}{(\hbar c)^2}
\end{equation}</span> 黑体单位长度上的流量： <span class="tex-math tex-display">\begin{equation}
F=uc\frac{2\int_0^{\frac{\pi}{2}}\cos\theta d\theta}{2\pi}=\frac{1}{\pi}uc=\frac{\zeta(3)}{\pi^2}\frac{k_{\mathrm{B}}^3T^3}{\hbar^2c}\propto T^3
\end{equation}</span></p>
</dd>
</dl>
</div>
