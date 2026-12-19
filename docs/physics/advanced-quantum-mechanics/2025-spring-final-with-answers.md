---
title: "2025 年春季学期高等量子力学期末试卷及参考解答"
---

# 2025 年春季学期高等量子力学期末试卷及参考解答

<div class="exam-links">

[试题](/physics/advanced-quantum-mechanics/2025-spring-final) / [答案](/physics/advanced-quantum-mechanics/2025-spring-final-answers) / **试题+答案** · [下载 PDF（148 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/advanced-quantum-mechanics/pdf/2025-spring-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/advanced-quantum-mechanics/latex/2025-spring-final/2025-spring-final.tex)

</div>

## 1.（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用 Lippmann-Schwinger（LS）方程，推导散射问题一阶近似的表达式，即 Born 近似下的表达式。（可以直接使用球面波形式的格林函数。）（6分）</p>
<p><strong>【解答】</strong> LS 方程为 <span class="tex-math tex-display">\begin{equation}
\tag{1}
\psi(\bm{x}) = e^{i\bm{k}\cdot\bm{x}} + \frac{2m}{\hbar^2} \int G(\bm{x},\bm{x}') V(\bm{x}') \psi(\bm{x}') \mathrm{d}\bm{x}'
\end{equation}</span> 采用 Born 近似和球面波形式的格林函数 <span class="tex-math tex-display">\begin{align}
\psi(\bm{x}') &amp;\approx e^{i\bm{k}\cdot\bm{x}'} \qquad\text{(2)} \\
G(\bm{x},\bm{x}') &amp;= -\frac{1}{4\pi} \frac{e^{ik|\bm{x}-\bm{x}'|}}{|\bm{x}-\bm{x}'|} \qquad\text{(3)}
\end{align}</span> 代入 LS 方程中，可得 <span>（2 分）</span> <span class="tex-math tex-display">\begin{equation}
\tag{4}
\psi(\bm{x}) \approx e^{i\bm{k}\cdot\bm{x}} - \frac{m}{2\pi\hbar^2} \int \frac{e^{ik|\bm{x}-\bm{x}'|}}{|\bm{x}-\bm{x}'|} V(\bm{x}') e^{i\bm{k}\cdot\bm{x}'} \mathrm{d}\bm{x}'
\end{equation}</span> 因为考虑的散射势只在散射中心的小范围内有效，因此在积分内可以认为 <span class="tex-math">|\bm{x}| \gg |\bm{x}'|</span>，有近似 （2 分） <span class="tex-math tex-display">\begin{equation}
\tag{5}
|\bm{x}-\bm{x}'| = \sqrt{|\bm{x}|^2 + |\bm{x}'|^2 - 2\bm{x}\cdot\bm{x}'} \approx |\bm{x}|\left(1 - \frac{\bm{x}\cdot\bm{x}'}{|\bm{x}|^2}\right)
\end{equation}</span> 代入积分中可得 <span class="tex-math tex-display">\begin{equation}
\tag{6}
\begin{aligned}
\psi(\bm{x}) &amp;\approx e^{i\bm{k}\cdot\bm{x}} - \frac{m}{2\pi\hbar^2} \int \frac{e^{ik|\bm{x}|} e^{-ik\bm{x}\cdot\bm{x}'/|\bm{x}|}}{|\bm{x}|} V(\bm{x}') e^{i\bm{k}\cdot\bm{x}'} \mathrm{d}\bm{x}' \\
&amp;= e^{i\bm{k}\cdot\bm{x}} - \frac{me^{ikr}}{2\pi\hbar^2 r} \int V(\bm{x}') e^{i(\bm{k}-\bm{k}_f)\cdot\bm{x}'} \mathrm{d}\bm{x}'
\end{aligned}
\end{equation}</span> 上式中我们记 <span class="tex-math">\bm{k}_f = k\bm{x}/|\bm{x}|, r = |\bm{x}|</span>。因此散射波的一阶近似表达式为 <span>（2 分）</span> <span class="tex-math tex-display">\begin{equation}
\tag{7}
\psi_{sc}(\bm{x}) \approx -\frac{me^{ikr}}{2\pi\hbar^2 r} \int V(\bm{x}') e^{i(\bm{k}-\bm{k}_f)\cdot\bm{x}'} \mathrm{d}\bm{x}'
\end{equation}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>如果利用布里渊-维格纳扰动论研究同样的问题，即从一个平面波出发给出球面波式的本征态，讨论所遇到的发散问题的严重程度。（提示：散射问题处于能量连续谱区域。）（7分）</p>
<p><strong>【解答】</strong> 布里渊-维格纳扰动论的形式如下 <span class="tex-math tex-display">\begin{align}
E_\alpha^{(n+1)} &amp;= E_k^0 + \lambda \langle k|V|\alpha^{(n)}|k|V|\alpha^{(n)}\rangle \qquad\text{(8)} \\
|\alpha^{n+1}\rangle &amp;= |k\rangle + \frac{1}{E_\alpha^{(n+1)} - H_0} P \lambda V |\alpha^{(n)}\rangle \qquad\text{(9)}
\end{align}</span> <span class="exam-errata">（勘误：原文 (8) 式重复排版，应为 <span class="tex-math">E_\alpha^{(n+1)} = E_k^0 + \lambda \langle k|V|\alpha^{(n)}\rangle</span>；(9) 式左端上标漏写括号，应为 <span class="tex-math">|\alpha^{(n+1)}\rangle</span>。）</span></p>
<p>因为散射问题处于能量连续谱区域，<span class="tex-math">H_0</span> 的本征值是连续的，并且投影算子 <span class="tex-math">P</span> 是除了选择的平面波外其余所有的态构成的空间。因此当 <span class="tex-math">E_\alpha^{(n+1)}</span> 不是我们选取的平面波能量时，很容易在 <span class="tex-math">P</span> 空间中找到一个 <span class="tex-math">H_0</span> 的本征态，它的能量是 <span class="tex-math">E_\alpha^{(n+1)}</span>，所以该扰动论很容易发散。<span>（7 分，言之有理即可）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>如果采用推广的布里渊-维格纳扰动论（即半扰动论）来讨论上述问题，有可能避免发散问题吗？给出你的分析和理由。（7分）</p>
<p><strong>【解答】</strong> 半扰动论的形式如下 <span class="tex-math tex-display">\begin{align}
|\alpha_P\rangle &amp;= \sum_{i=1}^{n-1} (W_S)^{k-1} T |\alpha_Q\rangle + (W_S)^n |\alpha_P\rangle \qquad\text{(10)} \\
T &amp;= \frac{1}{E_\alpha - H_0} \lambda P_S V \quad W_S = P_S T P_S \qquad\text{(11)}
\end{align}</span> <span class="exam-errata">（勘误：原文 (10) 式求和指标 <span class="tex-math">i</span> 与幂次 <span class="tex-math">k-1</span> 不一致，且与末项 <span class="tex-math">(W_S)^n |\alpha_P\rangle</span> 配套的求和上限应为 <span class="tex-math">n</span>，即 <span class="tex-math">\sum_{k=1}^{n}(W_S)^{k-1} T |\alpha_Q\rangle + (W_S)^n |\alpha_P\rangle</span>。）</span></p>
<p>这里投影算子的空间是人为给定的一个连续谱上的空间，所以我们可以通过选择 NPT 区来避免发散问题的产生。<span>（7 分，言之有理即可）</span></p>
</dd>
</dl>
</div>

## 2.（20 分）

<div class="exam-body" v-pre>
<p>对于一个自旋为 <span class="tex-math">1/2</span> 的粒子，考虑其在二分量旋量空间中的自旋角动量。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>直接利用 Pauli 矩阵写出自旋算子的表示式。（5分）</p>
<p><strong>【解答】</strong> 自旋算子 <span>（5 分，<span class="tex-math">\hbar=1</span> 的表达式也可）</span> <span class="tex-math tex-display">\begin{equation}
\tag{12}
\bm{s} = \frac{\hbar}{2}\bm{\sigma} = \frac{\hbar}{2}(\sigma_x, \sigma_y, \sigma_z)
\end{equation}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>在 <span class="tex-math">s_z</span> 的本征表象中，求出升算子与降算子的矩阵表示式。（6分）</p>
<p><strong>【解答】</strong> 升算子为 <span>（3 分，<span class="tex-math">\hbar=1</span> 的表达式也可）</span> <span class="tex-math tex-display">\begin{equation}
\tag{13}
s_+ = \frac{\hbar}{2}(\sigma_x + \mathrm{i}\sigma_y) = \hbar \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}
\end{equation}</span> 降算子为 <span>（3 分，<span class="tex-math">\hbar=1</span> 的表达式也可）</span> <span class="tex-math tex-display">\begin{equation}
\tag{14}
s_- = \frac{\hbar}{2}(\sigma_x - \mathrm{i}\sigma_y) = \hbar \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix}
\end{equation}</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>什么是最高权态和最低权态？在上述表象中求出它们的矩阵表示式。（9分）</p>
<p><strong>【解答】</strong> 如果存在 <span class="tex-math">s_z</span> 的本征态 <span class="tex-math">|a_h\rangle, |a_l\rangle</span> 分别满足 <span class="tex-math tex-display">\begin{equation}
\tag{15}
s_+ |a_h\rangle = 0 \quad s_- |a_l\rangle = 0
\end{equation}</span> 那么 <span class="tex-math">|a_h\rangle</span> 被称为最高权态，而 <span class="tex-math">|a_l\rangle</span> 被称为最低权态。<span>（3 分）</span></p>
<p>最高权态的矩阵表示式为 <span>（3 分）</span> <span class="tex-math tex-display">\begin{equation}
\tag{16}
|a_h\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}
\end{equation}</span> 最低权态的矩阵表示式为 <span>（3 分）</span> <span class="tex-math tex-display">\begin{equation}
\tag{17}
|a_l\rangle = \begin{pmatrix} 0 \\ 1 \end{pmatrix}
\end{equation}</span></p>
</dd>
</dl>
</div>

## 3.（20 分）

<div class="exam-body" v-pre>
<p>考虑下述研究退相干的模型：中心系统由一个量子比特构成，环境由 <span class="tex-math">N</span> 个量子比特构成，总哈密顿量只包含两者之间的相互作用，即 <span class="tex-math">H = H_I = H_{IS} \otimes H_{I\mathcal{E}}</span>，其中 <span class="tex-math tex-display">\begin{align*}
H_{IS} &amp;= |\Uparrow\rangle\langle\Uparrow| - |\Downarrow\rangle\langle\Downarrow|, \\
H_{I\mathcal{E}} &amp;= \sum_{k=1}^{N} g_k \bigl(|\uparrow_k\rangle\langle\uparrow_k| - |\downarrow_k\rangle\langle\downarrow_k|\bigr).
\end{align*}</span> 我们考虑环境只有一个量子比特的情况，即 <span class="tex-math">N = 1</span>。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>推导约化密度矩阵随时间演化的表示式。（9分）</p>
<p><strong>【解答】</strong> 设初态为直积态<span>（直积态是系统和环境发生相互作用前的状态，是研究开放系统时常用的初态。本题中取任意初态均得分。）</span> <span class="tex-math tex-display">\begin{equation}
\tag{18}
|\Psi(0)\rangle = (a|\Uparrow\rangle + b|\Downarrow\rangle) \otimes (\alpha|\uparrow\rangle + \beta|\downarrow\rangle),
\end{equation}</span> 其中系数满足归一化条件 <span class="tex-math">|a|^2 + |b|^2 = 1</span>，<span class="tex-math">|\alpha|^2 + |\beta|^2 = 1</span>。</p>
<p>量子态幺正演化 <span class="tex-math tex-display">\begin{equation}
\tag{19}
\begin{aligned}
|\Psi(t)\rangle &amp;= e^{-iHt/\hbar} |\Psi(0)\rangle \\
&amp;= a e^{-iH_{IS}\otimes H_{I\mathcal{E}} t/\hbar} |\Uparrow\rangle \otimes (\alpha|\uparrow\rangle + \beta|\downarrow\rangle) \\
&amp;\quad + b e^{-iH_{IS}\otimes H_{I\mathcal{E}} t/\hbar} |\Downarrow\rangle \otimes (\alpha|\uparrow\rangle + \beta|\downarrow\rangle) \\
&amp;= a e^{-iH_{I\mathcal{E}} t/\hbar} |\Uparrow\rangle \otimes (\alpha|\uparrow\rangle + \beta|\downarrow\rangle) + b e^{iH_{I\mathcal{E}} t/\hbar} |\Downarrow\rangle \otimes (\alpha|\uparrow\rangle + \beta|\downarrow\rangle) \\
&amp;= a|\Uparrow\rangle \otimes (\alpha e^{-igt/\hbar}|\uparrow\rangle + \beta e^{igt/\hbar}|\downarrow\rangle) + b|\Downarrow\rangle \otimes (\alpha e^{igt/\hbar}|\uparrow\rangle + \beta e^{-igt/\hbar}|\downarrow\rangle) \\
&amp;= a|\Uparrow\rangle \otimes |\mathcal{E}_\Uparrow(t)\rangle + b|\Downarrow\rangle \otimes |\mathcal{E}_\Downarrow(t)\rangle. \qquad \text{\color{#1f4fbf}（4 分）}
\end{aligned}
\end{equation}</span> 其中 <span class="tex-math tex-display">\begin{align}
|\mathcal{E}_\Uparrow(t)\rangle &amp;:= (\alpha e^{-igt/\hbar}|\uparrow\rangle + \beta e^{igt/\hbar}|\downarrow\rangle), \qquad\text{(20a)} \\
|\mathcal{E}_\Downarrow(t)\rangle &amp;:= (\alpha e^{igt/\hbar}|\uparrow\rangle + \beta e^{-igt/\hbar}|\downarrow\rangle). \qquad\text{(20b)}
\end{align}</span> 以下计算 <span class="tex-math">|\Psi(t)\rangle</span> 在系统 <span class="tex-math">S</span> 上的约化密度矩阵： <span class="tex-math tex-display">\begin{equation}
\tag{21}
\begin{aligned}
\rho_S(t) &amp;= \operatorname{Tr}_\mathcal{E} |\Psi(t)\rangle\langle\Psi(t)| \\
&amp;= \operatorname{Tr}_\mathcal{E} \Bigl[ |a|^2 |\Uparrow\rangle |\mathcal{E}_\Uparrow(t)\rangle \langle\mathcal{E}_\Uparrow(t)| \langle\Uparrow| + ab^* |\Uparrow\rangle |\mathcal{E}_\Uparrow(t)\rangle \langle\mathcal{E}_\Downarrow(t)| \langle\Downarrow| \\
&amp;\quad + ba^* |\Downarrow\rangle |\mathcal{E}_\Downarrow(t)\rangle \langle\mathcal{E}_\Uparrow(t)| \langle\Uparrow| + |b|^2 |\Downarrow\rangle |\mathcal{E}_\Downarrow(t)\rangle \langle\mathcal{E}_\Downarrow(t)| \langle\Downarrow| \Bigr]
\end{aligned}
\end{equation}</span> 对约化密度矩阵的各项分别求环境偏迹 <span class="tex-math tex-display">\begin{equation}
\tag{22a}
\begin{aligned}
&amp;\operatorname{Tr}_\mathcal{E} |\Uparrow\rangle |\mathcal{E}_\Uparrow(t)\rangle \langle\mathcal{E}_\Uparrow(t)| \langle\Uparrow| \\
={}&amp; \langle\uparrow|\mathcal{E}_\Uparrow(t)\rangle |\Uparrow\rangle\langle\Uparrow| \langle\mathcal{E}_\Uparrow(t)|\uparrow\rangle + \langle\downarrow|\mathcal{E}_\Uparrow(t)\rangle |\Uparrow\rangle\langle\Uparrow| \langle\mathcal{E}_\Uparrow(t)|\downarrow\rangle \\
={}&amp; |\Uparrow\rangle\langle\Uparrow| \bigl(\langle\uparrow|\mathcal{E}_\Uparrow(t)\rangle \langle\mathcal{E}_\Uparrow(t)|\uparrow\rangle + \langle\downarrow|\mathcal{E}_\Uparrow(t)\rangle \langle\mathcal{E}_\Uparrow(t)|\downarrow\rangle\bigr) \\
={}&amp; \langle\mathcal{E}_\Uparrow(t)|\mathcal{E}_\Uparrow(t)\rangle |\Uparrow\rangle\langle\Uparrow| = |\Uparrow\rangle\langle\Uparrow|.
\end{aligned}
\end{equation}</span> 同理 <span class="tex-math tex-display">\begin{align}
\operatorname{Tr}_\mathcal{E} |\Uparrow\rangle |\mathcal{E}_\Uparrow(t)\rangle \langle\mathcal{E}_\Downarrow(t)| \langle\Downarrow| &amp;= \langle\mathcal{E}_\Downarrow(t)|\mathcal{E}_\Uparrow(t)\rangle |\Uparrow\rangle\langle\Downarrow| = z(t) |\Uparrow\rangle\langle\Downarrow|, \qquad\text{(22b)} \\
\operatorname{Tr}_\mathcal{E} |\Downarrow\rangle |\mathcal{E}_\Downarrow(t)\rangle \langle\mathcal{E}_\Uparrow(t)| \langle\Uparrow| &amp;= \langle\mathcal{E}_\Uparrow(t)|\mathcal{E}_\Downarrow(t)\rangle |\Downarrow\rangle\langle\Uparrow| = z^*(t) |\Downarrow\rangle\langle\Uparrow|, \qquad\text{(22c)} \\
\operatorname{Tr}_\mathcal{E} |\Downarrow\rangle |\mathcal{E}_\Downarrow(t)\rangle \langle\mathcal{E}_\Downarrow(t)| \langle\Downarrow| &amp;= \langle\mathcal{E}_\Downarrow(t)|\mathcal{E}_\Downarrow(t)\rangle |\Downarrow\rangle\langle\Downarrow| = |\Downarrow\rangle\langle\Downarrow|. \qquad\text{(22d)}
\end{align}</span> 其中 <span class="tex-math tex-display">\begin{equation}
\tag{23}
z(t) = \langle\mathcal{E}_\Downarrow(t)|\mathcal{E}_\Uparrow(t)\rangle = |\alpha|^2 e^{-i2gt/\hbar} + |\beta|^2 e^{i2gt/\hbar}. \quad \text{\color{#1f4fbf}（2 分）}
\end{equation}</span> 代回 (21) 式可得 <span class="tex-math tex-display">\begin{equation}
\tag{24}
\rho_S(t) = |a|^2 |\Uparrow\rangle\langle\Uparrow| + ab^* z(t) |\Uparrow\rangle\langle\Downarrow| + ba^* z^*(t) |\Downarrow\rangle\langle\Uparrow| + |b|^2 |\Downarrow\rangle\langle\Downarrow|. \quad \text{\color{#1f4fbf}（3 分）}
\end{equation}</span></p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>将上述相互作用哈密顿量写为泡利矩阵的形式。（5分）</p>
<p><strong>【解答】</strong> 在自旋第三分量本征基矢上，三个泡利矩阵有如下形式： <span class="tex-math tex-display">\begin{align}
\sigma^x &amp;= |\uparrow\rangle\langle\downarrow| + |\downarrow\rangle\langle\uparrow|, \qquad\text{(25a)} \\
\sigma^y &amp;= -i|\uparrow\rangle\langle\downarrow| + i|\downarrow\rangle\langle\uparrow|, \qquad\text{(25b)} \\
\sigma^z &amp;= |\uparrow\rangle\langle\uparrow| - |\downarrow\rangle\langle\downarrow|. \qquad\text{(25c)}
\end{align}</span> 因此相互作用哈密顿量 <span>（只考虑 <span class="tex-math">N = 1</span> 的情况也得满分。）</span> <span class="tex-math tex-display">\begin{equation}
\tag{26}
H_I = \sigma_S^z \otimes \sum_{k=1}^{N} (\sigma_\mathcal{E}^z)_k.
\end{equation}</span> <span class="exam-errata">（勘误：原文 (26) 式漏写耦合系数 <span class="tex-math">g_k</span>，应为 <span class="tex-math">H_I = \sigma_S^z \otimes \sum_{k=1}^{N} g_k (\sigma_\mathcal{E}^z)_k</span>。）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>加入系统和环境的自身哈密顿量：<span class="tex-math">H_S = \omega_S \sigma_S^z</span>，<span class="tex-math">H_\mathcal{E} = \omega_\mathcal{E} \sigma_\mathcal{E}^z</span>，总哈密顿量为 <span class="tex-math">H = H_S + H_\mathcal{E} + H_I</span>。推导约化密度矩阵随时间演化的表示式。（6分）</p>
<p><strong>【解答】</strong> 仍取初态为 (18) 式中的直积态。与第 (1) 问类似 <span class="tex-math tex-display">\begin{equation}
\tag{27}
\begin{aligned}
|\Psi(t)\rangle &amp;= e^{-iHt/\hbar} |\Psi(0)\rangle \\
&amp;= a e^{-i(\omega_S + H_\mathcal{E} + H_{I\mathcal{E}})t/\hbar} |\Uparrow\rangle \otimes (\alpha|\uparrow\rangle + \beta|\downarrow\rangle) \\
&amp;\quad + b e^{-i(-\omega_S + H_\mathcal{E} - H_{I\mathcal{E}})t/\hbar} |\Downarrow\rangle \otimes (\alpha|\uparrow\rangle + \beta|\downarrow\rangle) \\
&amp;= a e^{-i\omega_S t/\hbar} |\Uparrow\rangle \otimes \bigl[\alpha e^{-i(\omega_\mathcal{E}+g)t/\hbar}|\uparrow\rangle + \beta e^{i(\omega_\mathcal{E}+g)t/\hbar}|\downarrow\rangle\bigr] \\
&amp;\quad + b e^{i\omega_S t/\hbar} |\Downarrow\rangle \otimes \bigl[\alpha e^{-i(\omega_\mathcal{E}-g)t/\hbar}|\uparrow\rangle + \beta e^{i(\omega_\mathcal{E}-g)t/\hbar}|\downarrow\rangle\bigr] \\
&amp;= a|\Uparrow\rangle \otimes |\mathcal{E}'_\Uparrow(t)\rangle + b|\Downarrow\rangle \otimes |\mathcal{E}'_\Downarrow(t)\rangle. \qquad \text{\color{#1f4fbf}（3 分）}
\end{aligned}
\end{equation}</span> 其中 <span class="tex-math tex-display">\begin{align}
|\mathcal{E}'_\Uparrow(t)\rangle &amp;:= e^{-i\omega_S t/\hbar} \bigl[\alpha e^{-i(\omega_\mathcal{E}+g)t/\hbar}|\uparrow\rangle + \beta e^{i(\omega_\mathcal{E}+g)t/\hbar}|\downarrow\rangle\bigr], \qquad\text{(28a)} \\
|\mathcal{E}'_\Downarrow(t)\rangle &amp;:= e^{i\omega_S t/\hbar} \bigl[\alpha e^{-i(\omega_\mathcal{E}-g)t/\hbar}|\uparrow\rangle + \beta e^{i(\omega_\mathcal{E}-g)t/\hbar}|\downarrow\rangle\bigr]. \qquad\text{(28b)}
\end{align}</span> 后续求约化密度矩阵的过程与第 (1) 问中相同，最后得到 <span class="tex-math tex-display">\begin{equation}
\tag{29}
\rho'_S(t) = |a|^2 |\Uparrow\rangle\langle\Uparrow| + ab^* z'(t) |\Uparrow\rangle\langle\Downarrow| + ba^* z'^*(t) |\Downarrow\rangle\langle\Uparrow| + |b|^2 |\Downarrow\rangle\langle\Downarrow|,
\end{equation}</span> 其中 <span class="tex-math tex-display">\begin{equation}
\tag{30}
z'(t) = \langle\mathcal{E}'_\Downarrow(t)|\mathcal{E}'_\Uparrow(t)\rangle = e^{-i2\omega_S t/\hbar}\bigl(|\alpha|^2 e^{-i2gt/\hbar} + |\beta|^2 e^{i2gt/\hbar}\bigr). \quad \text{\color{#1f4fbf}（3 分）}
\end{equation}</span></p>
</dd>
</dl>
</div>

## 4.（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>证明下述（被用于描述正电子的）平面波是 Dirac 方程的解，（10分） <span class="tex-math tex-display">\psi(x) = V(p)e^{ipx}, \qquad V^{(r)}(p) = \frac{-\gamma^\mu p_\mu + m}{\sqrt{2m(m+E)}} V^{(r)}(m,\bm{0}).</span></p>
<p><strong>【解答】</strong> 狄拉克方程 <span class="tex-math tex-display">\begin{equation}
\tag{31}
(i\gamma^\mu \partial_\mu - m)\psi = 0. \quad \text{\color{#1f4fbf}（3 分）}
\end{equation}</span> 将平面波函数代入方程 <span class="tex-math tex-display">\begin{equation}
\tag{32}
(i\gamma^\mu \partial_\mu - m)\psi = (-\gamma^\mu p_\mu - m)(-\gamma^\nu p_\nu + m)\frac{V^{(r)}(m,\bm{0})}{\sqrt{2m(m+E)}} e^{ipx}. \quad \text{\color{#1f4fbf}（3 分）}
\end{equation}</span> 式中 <span class="tex-math tex-display">\begin{equation}
\tag{33}
\begin{aligned}
&amp;(-\gamma^\mu p_\mu - m)(-\gamma^\nu p_\nu + m) = \gamma^\mu p_\mu \gamma^\nu p_\nu - m^2 \\
={}&amp; \frac{1}{2}\{\gamma^\mu, \gamma^\nu\} p_\mu p^\nu - m^2 = g^{\mu\nu} p_\mu p_\nu - m^2 = 0. \quad \text{\color{#1f4fbf}（4 分）}
\end{aligned}
\end{equation}</span> <span class="exam-errata">（勘误：原文 (33) 式指标有误，<span class="tex-math">p_\mu p^\nu</span> 应为 <span class="tex-math">p_\mu p_\nu</span>。）</span></p>
<p>因此方程成立。上述平面波是狄拉克方程的解。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>helicity 的定义是 <span class="tex-math">\hat{h} = \frac{1}{|\bm{p}|}\bm{p}\cdot\bm{S}</span>，其中，<span class="tex-math">\bm{p}</span> 是动量，<span class="tex-math">\bm{S}</span> 是四维旋量空间中的电子自旋算子。证明上述平面波是 helicity 的本征态，并求其本征值。（提示：将 <span class="tex-math">\bm{p}</span> 的方向设为 <span class="tex-math">z</span> 轴方向。）（10分）</p>
<p><strong>【解答】</strong> 取 <span class="tex-math">\bm{p}</span> 的方向为 <span class="tex-math">z</span> 轴，则在狄拉克表象中 <span class="tex-math tex-display">\begin{equation}
\tag{34}
-\gamma^\mu p_\mu + m = \gamma^3 p^3 - \gamma^0 p^0 + m = \begin{pmatrix} (m-p^0)I &amp; p^3\sigma^3 \\ -p^3\sigma^3 &amp; (m+p^0)I \end{pmatrix}. \quad \text{\color{#1f4fbf}（2 分）}
\end{equation}</span> 在狄拉克表象中，<span class="tex-math">V^{(r)}(m,\bm{0})</span> 有两个独立的分量 <span class="tex-math tex-display">\begin{equation}
\tag{35}
V^{(1)}(m,\bm{0}) = \begin{pmatrix} 0 \\ 0 \\ 1 \\ 0 \end{pmatrix}, \qquad V^{(2)}(m,\bm{0}) = \begin{pmatrix} 0 \\ 0 \\ 0 \\ 1 \end{pmatrix}.
\end{equation}</span> 因此 <span class="tex-math tex-display">\begin{align}
(-\gamma^\mu p_\mu + m) V^{(1)}(m,\bm{0}) &amp;= \begin{pmatrix} p^3 \\ 0 \\ m+p^0 \\ 0 \end{pmatrix}, \qquad\text{(36a)} \\
(-\gamma^\mu p_\mu + m) V^{(2)}(m,\bm{0}) &amp;= \begin{pmatrix} 0 \\ -p^3 \\ 0 \\ m+p^0 \end{pmatrix} \qquad \text{\color{#1f4fbf}（2 分）} \qquad\text{(36b)}
\end{align}</span> 将 helicity 算符作用在平面波函数上 <span class="tex-math tex-display">\begin{equation}
\tag{37}
\hat{h}\psi(x) = \frac{1}{|\bm{p}|}\bm{p}\cdot\bm{S}\, V(p)e^{ipx} = \frac{1}{|\bm{p}|} p^3 S^3 V(p)e^{ipx} = S^3 V(p)e^{ipx}. \quad \text{\color{#1f4fbf}（2 分）}
\end{equation}</span> 在狄拉克表象中 <span class="tex-math tex-display">\begin{equation}
\tag{38}
\bm{S} = \frac{\hbar}{2} \begin{pmatrix} \bm{\sigma} &amp; \bm{0} \\ \bm{0} &amp; \bm{\sigma} \end{pmatrix}.
\end{equation}</span> 则 <span class="tex-math tex-display">\begin{align}
S^3 V^{(1)}(p) &amp;= \frac{\hbar}{2\sqrt{2m(m+E)}} \begin{pmatrix} p^3 \\ 0 \\ m+p^0 \\ 0 \end{pmatrix} = \frac{\hbar}{2} V^{(1)}(p), \quad \text{\color{#1f4fbf}（2 分）} \qquad\text{(39a)} \\
S^3 V^{(2)}(p) &amp;= \frac{\hbar}{2\sqrt{2m(m+E)}} \begin{pmatrix} 0 \\ -p^3 \\ 0 \\ m+p^0 \end{pmatrix} = -\frac{\hbar}{2} V^{(2)}(p), \quad \text{\color{#1f4fbf}（2 分）} \qquad\text{(39b)}
\end{align}</span> 代回 (37) 式得 <span class="tex-math tex-display">\begin{align}
\hat{h}\psi^{(1)}(x) &amp;= \frac{\hbar}{2} V^{(1)}(p)e^{ipx} = \frac{\hbar}{2}\psi^{(1)}(x), \qquad\text{(40a)} \\
\hat{h}\psi^{(2)}(x) &amp;= -\frac{\hbar}{2} V^{(2)}(p)e^{ipx} = -\frac{\hbar}{2}\psi^{(2)}(x). \qquad\text{(40b)}
\end{align}</span> 因此，平面波解 <span class="tex-math">\psi^{(1)}(x)</span> 和 <span class="tex-math">\psi^{(2)}(x)</span> 是 helicity 算子的本征态，本征值分别为 <span class="tex-math">\hbar/2</span> 和 <span class="tex-math">-\hbar/2</span>。</p>
</dd>
</dl>
</div>

## 5.（20 分）

<div class="exam-body" v-pre>
<p>考虑外场中 Dirac 方程的定态解。外场是一个谐振子场，体系的哈密顿量为 <span class="tex-math tex-display">H = c\bm{\alpha}\cdot\bm{p} + \beta mc^2 + \frac{1}{2}\omega\bm{r}^2</span> 考虑低激发态，<span class="tex-math">H\psi = E\psi</span>，其中 <span class="tex-math">\psi</span> 是四分量旋量波函数。将 <span class="tex-math">\psi</span> 写为两个二分量旋量的叠加， <span class="tex-math tex-display">\psi = \begin{pmatrix} \varphi \\ \chi \end{pmatrix}.</span></p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>利用 <span class="tex-math">\bm{\alpha}</span> 与 <span class="tex-math">\beta</span> 在狄拉克表象中的表示式，推导出二分量旋量 <span class="tex-math">\varphi</span> 与 <span class="tex-math">\chi</span> 所需要满足的关系式，并且论证其中一个是小分量，另一个是大分量。（8分）</p>
<p><strong>【解答】</strong> 在这样的哈密顿量下，定态狄拉克方程有如下形式： <span class="tex-math tex-display">\begin{equation}
\tag{41}
\left(c\bm{\alpha}\cdot\bm{p} + \beta mc^2 + \frac{1}{2}\omega\bm{r}^2\right)\psi = E\psi.
\end{equation}</span> 代入 <span class="tex-math">\bm{\alpha}</span> 和 <span class="tex-math">\beta</span> 在狄拉克表象中的表示式： <span class="tex-math tex-display">\begin{equation}
\tag{42}
\beta = \begin{pmatrix} I &amp; 0 \\ 0 &amp; -I \end{pmatrix}, \qquad \bm{\alpha} = \begin{pmatrix} 0 &amp; \bm{\sigma} \\ \bm{\sigma} &amp; 0 \end{pmatrix},
\end{equation}</span> 可以得到 <span class="tex-math tex-display">\begin{align}
\left(mc^2 + \frac{1}{2}\omega\bm{r}^2\right)\varphi + c\bm{\sigma}\cdot\bm{p}\chi &amp;= E\varphi, \qquad \text{\color{#1f4fbf}（2 分）} \qquad\text{(43a)} \\
\left(-mc^2 + \frac{1}{2}\omega\bm{r}^2\right)\chi + c\bm{\sigma}\cdot\bm{p}\varphi &amp;= E\chi. \qquad \text{\color{#1f4fbf}（2 分）} \qquad\text{(43b)}
\end{align}</span> 由方程 (43b) 可知 <span class="tex-math tex-display">\begin{equation}
\tag{44}
\chi = \frac{c\bm{\sigma}\cdot\bm{p}}{E + mc^2 - \frac{1}{2}\omega\bm{r}^2}\varphi \qquad \text{\color{#1f4fbf}（1 分）}
\end{equation}</span> 在低激发态下，动能 <span class="tex-math">\frac{\bm{p}^2}{2m}</span> 及势能 <span class="tex-math">\frac{1}{2}\omega\bm{r}^2</span> 均远小于粒子的静止能量 <span class="tex-math">mc^2</span>，于是系统的总能量 <span class="tex-math">E \approx mc^2</span>。<span>（1 分）</span> 因此 <span class="tex-math tex-display">\begin{equation}
\tag{45}
\chi \approx \frac{c\bm{\sigma}\cdot\bm{p}}{2mc^2}\varphi \ll \varphi. \qquad \text{\color{#1f4fbf}（2 分）}
\end{equation}</span> 因此 <span class="tex-math">\varphi</span> 是大分量，<span class="tex-math">\chi</span> 是小分量。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>利用上述大分量消去小分量，证明 <span class="tex-math">\varphi</span> 满足一个具有“<span class="tex-math">\widetilde{H}\varphi = \widetilde{E}\varphi</span>”形式的定态方程，并且证明该 <span class="tex-math">\widetilde{H}</span> 包含 <span class="tex-math">\frac{1}{2m}\bm{p}^2 + \frac{1}{2}\omega\bm{r}^2</span> 项。（6分）</p>
<p><strong>【解答】</strong> 定义 <span class="tex-math">\widetilde{E} := E - mc^2</span>。代入方程 (44) 并做一阶展开可得 <span class="tex-math tex-display">\begin{equation}
\tag{46}
\chi = \left[\frac{1}{2mc^2}\left(1 - \frac{\widetilde{E} - \frac{1}{2}\omega\bm{r}^2}{2mc^2}\right)c\bm{\sigma}\cdot\bm{p}\right]\varphi.
\end{equation}</span> 将方程 (46) 代入方程 (43a)，可以得到 <span class="tex-math tex-display">\begin{equation}
\tag{47}
\left[\frac{(\bm{\sigma}\cdot\bm{p})^2}{2m} + \frac{1}{2}\omega\bm{r}^2 + \bm{\sigma}\cdot\bm{p}\frac{\omega\bm{r}^2}{8m^2c^2}\bm{\sigma}\cdot\bm{p}\right]\varphi = \left[1 + \frac{(\bm{\sigma}\cdot\bm{p})^2}{4m^2c^2}\right]\widetilde{E}\varphi. \quad \text{\color{#1f4fbf}（2 分）}
\end{equation}</span> 左右两边同时除以系数 <span class="tex-math">\left[1 + \frac{(\bm{\sigma}\cdot\bm{p})^2}{4m^2c^2}\right]</span>，并利用 <span class="tex-math">(\bm{\sigma}\cdot\bm{p})^2 = \bm{p}^2</span> <span>（1 分）</span>，可以得到 <span class="tex-math tex-display">\begin{equation}
\tag{48}
\left[1 + \frac{\bm{p}^2}{4m^2c^2}\right]^{-1}\left[\frac{\bm{p}^2}{2m} + \frac{1}{2}\omega\bm{r}^2 + \bm{\sigma}\cdot\bm{p}\frac{\omega\bm{r}^2}{8m^2c^2}\bm{\sigma}\cdot\bm{p}\right]\varphi = \widetilde{E}\varphi.
\end{equation}</span> 对左侧的系数做一阶展开可得 <span class="tex-math tex-display">\begin{equation}
\tag{49}
\left[1 + \frac{\bm{p}^2}{4m^2c^2}\right]^{-1} \approx \left[1 - \frac{\bm{p}^2}{4m^2c^2}\right].
\end{equation}</span> 代回方程 (48)，只保留一阶相对论修正，即保留量级大于 <span class="tex-math">\frac{\bm{p}^2/2m}{mc^2}</span> 的项<span class="exam-errata">（勘误：此处意指相对于零阶项保留至一阶相对论修正量级 <span class="tex-math">\frac{\bm{p}^2/2m}{mc^2}</span> 的项。）</span>，方程变为 <span class="tex-math tex-display">\begin{equation}
\tag{50}
\left[\frac{\bm{p}^2}{2m} + \frac{1}{2}\omega\bm{r}^2 - \frac{\bm{p}^4}{8m^3c^2} + \bm{\sigma}\cdot\bm{p}\frac{\omega\bm{r}^2}{8m^2c^2}\bm{\sigma}\cdot\bm{p} - \bm{p}^2\frac{\omega\bm{r}^2}{8m^2c^2}\right]\varphi = \widetilde{E}\varphi. \quad \text{\color{#1f4fbf}（3 分）}
\end{equation}</span> 继续化简最后两项 <span class="tex-math tex-display">\begin{equation}
\tag{51}
\begin{aligned}
(\bm{\sigma}\cdot\bm{p})\bm{r}^2(\bm{\sigma}\cdot\bm{p}) - \bm{p}^2\bm{r}^2 &amp;= \sum_{i,j}\sigma_i\sigma_j p_i \bm{r}^2 p_j - \sum_{i,j}\sigma_i\sigma_j p_i p_j \bm{r}^2 \\
&amp;= \sum_{i,j}\sigma_i\sigma_j p_i [\bm{r}^2, p_j] = 2i\hbar \sum_{i,j}\sigma_i\sigma_j p_i r_j \\
&amp;= 2i\hbar \sum_{i,j}\bigl(\sigma_j\sigma_i + [\sigma_i,\sigma_j]\bigr)\bigl(r_j p_i + [p_i, r_j]\bigr) \\
&amp;= 2i\hbar \sum_{i,j}\bigl(\sigma_j\sigma_i + 2i\epsilon_{ijk}\sigma_k\bigr)\bigl(r_j p_i - i\hbar\delta_{ij}\bigr) \\
&amp;= 4\hbar\bm{\sigma}\cdot(\bm{r}\times\bm{p}) + 2i\hbar\bm{\sigma}\cdot\bm{r}\bm{\sigma}\cdot\bm{p} + 6\hbar^2.
\end{aligned}
\end{equation}</span> 代回方程 (50)，并代入轨道角动量的定义 <span class="tex-math">\bm{l} = \bm{r}\times\bm{p}</span> 和自旋角动量的定义 <span class="tex-math">\bm{s} = \frac{\hbar}{2}\bm{\sigma}</span> 可得 <span class="tex-math tex-display">\begin{equation}
\tag{52}
\left[\frac{\bm{p}^2}{2m} + \frac{1}{2}\omega\bm{r}^2 - \frac{\bm{p}^4}{8m^3c^2} + \frac{\omega}{m^2c^2}\bm{s}\cdot\bm{l} + \frac{3\omega\hbar^2}{4m^2c^2} + \frac{i\omega}{m^2c^2\hbar}(\bm{s}\cdot\bm{r})(\bm{s}\cdot\bm{p})\right]\varphi = \widetilde{E}\varphi.
\end{equation}</span> 这正是所求证的定态方程的形式，等效哈密顿量 <span class="tex-math tex-display">\begin{equation}
\tag{53}
\widetilde{H} = \frac{\bm{p}^2}{2m} + \frac{1}{2}\omega\bm{r}^2 - \frac{\bm{p}^4}{8m^3c^2} + \frac{\omega}{m^2c^2}\bm{s}\cdot\bm{l} + \frac{3\omega\hbar^2}{4m^2c^2} + \frac{i\omega}{m^2c^2\hbar}(\bm{s}\cdot\bm{r})(\bm{s}\cdot\bm{p}).
\end{equation}</span> 其中含有 <span class="tex-math">\frac{1}{2m}\bm{p}^2 + \frac{1}{2}\omega\bm{r}^2</span> 项。最后一项非厄米项表示粒子的产生湮灭，低能情况下粒子产生湮灭效应很弱，可忽略不计。</p>
<p><span>（本题不要求给出高阶项的表达式。因此推到 (50) 式就算完成了题目要求的证明，即可得满分。或者直接忽略一阶相对论修正，将 (45) 式代入 (43a) 只给出零阶项，也算完成题目要求的证明，也得满分。）</span></p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>考虑一个简化情况，即 <span class="tex-math">\widetilde{H} = \frac{1}{2m}\bm{p}^2 + \frac{1}{2}\omega\bm{r}^2 + V_1</span>，其中 <span class="tex-math">V_1</span> 是自旋—轨道耦合项。假设非相对论谐振子本征态已知，记 <span class="tex-math">|\Psi_{nlm}\rangle</span>，其中 <span class="tex-math">l</span> 是轨道角动量量子数，<span class="tex-math">m</span> 是磁量子数。求 <span class="tex-math">V_1</span> 在 <span class="tex-math">|\Psi_{nlm}\rangle|s_z\rangle</span> 基矢上矩阵元的表示式，其中 <span class="tex-math">|s_z\rangle</span> 是自旋角动量第三分量的本征态。（提示：<span class="tex-math">\langle j,m+1|J_+|j,m\rangle = \hbar\sqrt{(j-m)(j+m+1)}</span>，<span class="tex-math">\langle j,m-1|J_-|j,m\rangle = \hbar\sqrt{(j+m)(j-m+1)}</span>。）（6分）</p>
<p><strong>【解答】</strong> 自旋轨道耦合项为 <span class="tex-math">\frac{\omega}{m^2c^2}\bm{s}\cdot\bm{l}</span>，求 <span class="tex-math">\bm{s}\cdot\bm{l}</span> 的矩阵元即可。 <span class="tex-math tex-display">\begin{equation}
\tag{54}
\bm{s}\cdot\bm{l} = \frac{\hbar}{2}(\sigma_x l_x + \sigma_y l_y + \sigma_z l_z).
\end{equation}</span> <span class="tex-math">l_x</span> 和 <span class="tex-math">l_y</span> 可用升降算子表示为 <span class="tex-math tex-display">\begin{align}
l_x &amp;= (J_+ + J_-)/2, \qquad\text{(55a)} \\
l_y &amp;= -i(J_+ - J_-)/2. \qquad\text{(55b)}
\end{align}</span> 代回方程 (54) 可得 <span class="tex-math tex-display">\begin{equation}
\tag{56}
\bm{s}\cdot\bm{l} = \frac{\hbar}{2}\left[\frac{J_+}{2}(\sigma_x - i\sigma_y) + \frac{J_-}{2}(\sigma_x + i\sigma_y) + \sigma_z l_z\right]. \quad \text{\color{#1f4fbf}（2 分）}
\end{equation}</span> 泡利矩阵在 <span class="tex-math">|s_z\rangle</span> 基矢上的矩阵元为 <span class="tex-math tex-display">\begin{equation}
\tag{57}
\frac{1}{2}(\sigma_x - i\sigma_y) = \begin{pmatrix} 0 &amp; 0 \\ 1 &amp; 0 \end{pmatrix}, \quad \frac{1}{2}(\sigma_x + i\sigma_y) = \begin{pmatrix} 0 &amp; 1 \\ 0 &amp; 0 \end{pmatrix}, \quad \sigma_z = \begin{pmatrix} 1 &amp; 0 \\ 0 &amp; -1 \end{pmatrix}.
\end{equation}</span> 结合题目已给出的 <span class="tex-math">J_+</span>、<span class="tex-math">J_-</span> 的矩阵元，可得 <span class="tex-math">\bm{s}\cdot\bm{l}</span> 在 <span class="tex-math">|\Psi_{nlm}\rangle|s_z\rangle</span> 基矢上的矩阵元为 <span class="tex-math tex-display">\begin{align}
\langle\uparrow|\langle\Psi_{n'l'm'}|\bm{s}\cdot\bm{l}|\Psi_{nlm}\rangle|\uparrow\rangle &amp;= \frac{\hbar}{2}\langle\uparrow|\sigma_z|\uparrow\rangle\langle\Psi_{n'l'm'}|l_z|\Psi_{nlm}\rangle \qquad\text{(58a)} \\*
&amp;= \frac{\hbar^2}{2} m \delta_{n'n}\delta_{l'l}\delta_{m'm},  \\
\langle\uparrow|\langle\Psi_{n'l'm'}|\bm{s}\cdot\bm{l}|\Psi_{nlm}\rangle|\downarrow\rangle &amp;= \frac{\hbar}{2}\langle\uparrow|\frac{1}{2}(\sigma_x + i\sigma_y)|\downarrow\rangle\langle\Psi_{n'l'm'}|J_-|\Psi_{nlm}\rangle \qquad\text{(58b)} \\*
&amp;= \frac{\hbar^2}{2}\sqrt{(l+m)(l-m+1)}\delta_{n'n}\delta_{l'l}\delta_{m'(m-1)},  \\
\langle\downarrow|\langle\Psi_{n'l'm'}|\bm{s}\cdot\bm{l}|\Psi_{nlm}\rangle|\uparrow\rangle &amp;= \frac{\hbar}{2}\langle\downarrow|\frac{1}{2}(\sigma_x - i\sigma_y)|\uparrow\rangle\langle\Psi_{n'l'm'}|J_+|\Psi_{nlm}\rangle \qquad\text{(58c)} \\*
&amp;= \frac{\hbar^2}{2}\sqrt{(l-m)(l+m+1)}\delta_{n'n}\delta_{l'l}\delta_{m'(m+1)},  \\
\langle\downarrow|\langle\Psi_{n'l'm'}|\bm{s}\cdot\bm{l}|\Psi_{nlm}\rangle|\downarrow\rangle &amp;= \frac{\hbar}{2}\langle\downarrow|\sigma_z|\downarrow\rangle\langle\Psi_{n'l'm'}|l_z|\Psi_{nlm}\rangle \qquad\text{(58d)} \\*
&amp;= -\frac{\hbar^2}{2} m \delta_{n'n}\delta_{l'l}\delta_{m'm}. \quad \text{\color{#1f4fbf}（4 分）} 
\end{align}</span></p>
</dd>
</dl>
</div>
