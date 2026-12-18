---
title: "2024 年秋季学期量子力学（A）期中试卷（A 卷）（杨焕雄班）及参考解答"
---

# 2024 年秋季学期量子力学（A）期中试卷（A 卷）（杨焕雄班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2024-fall-midterm-a-yhx) / [答案](/physics/quantum-mechanics/2024-fall-midterm-a-yhx-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2024-fall-midterm-a-yhx-with-answers.pdf) · [⬇️ 下载 PDF（90 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2024-fall-midterm-a-yhx-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2024-fall-midterm-a-yhx/2024-fall-midterm-a-yhx.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2024-fall-midterm-a-yhx.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(a) 如下给定的函数中哪些函数可以是位置表象中某量子力学体系的候选波函数(5分)？其中有无彼此等价的波函数(5分)？ <span class="tex-math tex-display">\begin{aligned}
\psi_1(x,t)&amp;=\sin\left(\frac{\pi x}{a}\right)\exp\left(-i\frac{\hbar\pi^2t}{2\mu a^2}\right)\\
\psi_2(x,t)&amp;=\frac{1}{\sqrt{a}}\sin\left(\frac{\pi x}{a}\right)\exp\left(-i\frac{\hbar\pi^2t}{2\mu a^2}\right)\\
\psi_3(x,t)&amp;=\sqrt{\frac{2}{a}}\,\sin\left(\frac{\pi x}{a}-\frac{\hbar\pi^2t}{2\mu a^2}\right)
\end{aligned}</span> (b) 请写出量子力学基本对易关系(5分)并据此计算 <span class="tex-math">\big[\hat{x}^2,\hat{p}\big]</span>(5分).(c) 请写出位置表象中等效动量算符 <span class="tex-math">\hat{P}</span> 的显示表达式(5分).</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p><span class="tex-math">\psi_1(x,t)</span> 和 <span class="tex-math">\psi_2(x,t)</span> 是量子力学体系合格的候选波函数，它们彼此等价。</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>量子力学基本对易关系是 <span class="tex-math">\big[\hat{x},\hat{p}\big]=i\hbar</span>. 由此可推论： <span class="tex-math tex-display">\big[\hat{x}^2,\ \hat{p}\big]=\hat{x}\,\big[\hat{x},\ \hat{p}\big]+\big[\hat{x},\ \hat{p}\big]\hat{x}=2i\hbar\,\hat{x}</span></p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>位置表象中等效动量算符的表达式是 <span class="tex-math">\hat{P}=-i\hbar\,\partial/\partial x</span>.</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>某量子力学体系具有两个力学量 <span class="tex-math">A</span> 与 <span class="tex-math">B</span>，它们分别用厄米算符 <span class="tex-math">\hat{A}</span> 和 <span class="tex-math">\hat{B}</span> 描写. 假设 <span class="tex-math">\hat{A}</span> 与 <span class="tex-math">\hat{B}</span> 的本征值均非简并. <span class="tex-math">\hat{A}</span> 的本征值谱是 <span class="tex-math">\{a_1,a_2\}</span>，相应的归一化本征矢量分别是 <span class="tex-math">|\psi_1\rangle</span> 与 <span class="tex-math">|\psi_2\rangle</span>. <span class="tex-math">\hat{B}</span> 的本征值谱是 <span class="tex-math">\{b_1,b_2\}</span>，相应的归一化本征矢量分别是 <span class="tex-math">|\phi_1\rangle</span> 与 <span class="tex-math">|\phi_2\rangle</span>. 已知两组本征态矢量之间存在关系： <span class="tex-math tex-display">|\psi_1\rangle=\frac{1}{\sqrt{5}}\Big[\,|\phi_1\rangle+2\,|\phi_2\rangle\Big],\qquad\qquad
|\psi_2\rangle=\frac{1}{\sqrt{5}}\Big[2\,|\phi_1\rangle-|\phi_2\rangle\Big]</span> (a) 倘若对体系的力学量 <span class="tex-math">A</span> 做了一次测量且获得了测量值 <span class="tex-math">a_1</span>. 请问此次测量刚完成后体系处在什么态(5分)? (b) 倘若接下来准备测量力学量 <span class="tex-math">B</span>. 请问有哪些可能的测量值(5分)、各个测量值出现的概率分别是多少(5分)? (c) 等待力学量 <span class="tex-math">B</span> 的测量完成后，假设重新测量力学量 <span class="tex-math">A</span>. 请问获得测量值为 <span class="tex-math">a_1</span> 的概率是多少(10分)?</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>此次测量完成后，体系处在由态矢量 <span class="tex-math">|\psi_1\rangle</span> 描写的量子态。</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>接下来测量力学量 <span class="tex-math">B</span>，可能的测量值是 <span class="tex-math">b_1</span> 和 <span class="tex-math">b_2</span>. 测量值 <span class="tex-math">b_1</span> 出现的概率是 <span class="tex-math">P_1=\frac{1}{5}=0.2</span>, <span class="tex-math">b_2</span> 出现的概率是 <span class="tex-math">P_2=\frac{4}{5}=0.8</span>.</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>由于 <span class="tex-math tex-display">|\phi_1\rangle=\frac{1}{\sqrt{5}}\Big[\,|\psi_1\rangle+2\,|\psi_2\rangle\Big],\qquad\qquad
|\phi_2\rangle=\frac{1}{\sqrt{5}}\Big[2\,|\psi_1\rangle-|\psi_2\rangle\Big]</span> 倘若第二步测量力学量 <span class="tex-math">B</span> 时获得的测量值为 <span class="tex-math">b_1</span>，则接下来重新测量力学量 <span class="tex-math">A</span> 获得测量值 <span class="tex-math">a_1</span> 的概率是： <span class="tex-math tex-display">P'_1=\Big|\frac{1}{\sqrt{5}}\Big|^2=\frac{1}{5}=0.2</span> 倘若第二步测量力学量 <span class="tex-math">B</span> 时获得的测量值为 <span class="tex-math">b_2</span>，则接下来重新测量力学量 <span class="tex-math">A</span> 获得测量值 <span class="tex-math">a_1</span> 的概率是： <span class="tex-math tex-display">P'_2=\Big|\frac{2}{\sqrt{5}}\Big|^2=\frac{4}{5}=0.8</span></p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>某量子力学体系具有两个力学量 <span class="tex-math">F</span> 与 <span class="tex-math">G</span>，它们分别用厄米算符 <span class="tex-math">\hat{F}</span> 和 <span class="tex-math">\hat{G}</span> 描写. 假设 <span class="tex-math">\hat{F}</span> 与 <span class="tex-math">\hat{G}</span> 的本征值均非简并. <span class="tex-math">\hat{F}</span> 的本征值谱是 <span class="tex-math">\{1,\ 2\}</span>，相应的归一化本征矢量分别是 <span class="tex-math">|\psi_1\rangle</span> 与 <span class="tex-math">|\psi_2\rangle</span>. <span class="tex-math">G</span> 的本征值谱是 <span class="tex-math">\{1,\ -1\}</span>，相应的归一化本征矢量分别是 <span class="tex-math">|\phi_1\rangle</span> 与 <span class="tex-math">|\phi_2\rangle</span>. 倘若两组本征态矢量之间存在关系： <span class="tex-math tex-display">|\psi_1\rangle=\sqrt{\frac{1}{3}}\,|\phi_1\rangle+\sqrt{\frac{2}{3}}\,|\phi_2\rangle,\qquad\qquad
|\psi_2\rangle=\sqrt{\frac{2}{3}}\,|\phi_1\rangle-\sqrt{\frac{1}{3}}\,|\phi_2\rangle</span> (a) 倘若选择 <span class="tex-math">G</span> 表象，请写出两个力学量矩阵及其本征函数的显示形式(5分). (b) 倘若选择 <span class="tex-math">F</span> 表象，请写出两个力学量矩阵及其本征函数的显示形式(5分). (c) 请构造出 <span class="tex-math">F</span> 表象与 <span class="tex-math">G</span> 表象之间的表象变换矩阵和逆矩阵(5分).</p>
<p>(d) 倘若对体系的这两个力学量进行测量，它们是否可以同时有确定的测量值(5分)？ 为什么(5分)？</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>选择 <span class="tex-math">G</span> 表象，则 Hilbert 空间的正交归一基矢选择为 <span class="tex-math">\{|\phi_i\rangle;\ i=1,2\}</span>. 力学量算符 <span class="tex-math">\hat{G}</span> 由如下实对角矩阵表示： <span class="tex-math tex-display">G^{(G)}=\begin{bmatrix}1&amp;0\\0&amp;-1\end{bmatrix}</span> 注意到 <span class="tex-math">\langle \phi_i|\phi_j\rangle=\delta_{ij}</span>，我们看到 <span class="tex-math">G</span> 属于本征值 <span class="tex-math">g_1=1</span> 和 <span class="tex-math">g_2=-1</span> 的本征函数分别为： <span class="tex-math tex-display">\phi_1^{(G)}=\begin{bmatrix}\langle \phi_1|\phi_1\rangle\\ \langle \phi_2|\phi_1\rangle\end{bmatrix}=\begin{bmatrix}1\\0\end{bmatrix},\qquad
\phi_2^{(G)}=\begin{bmatrix}\langle \phi_1|\phi_2\rangle\\ \langle \phi_2|\phi_2\rangle\end{bmatrix}=\begin{bmatrix}0\\1\end{bmatrix}</span> 按照题设的态叠加关系， <span class="tex-math tex-display">|\phi_1\rangle=\sqrt{\frac{1}{3}}\,|\psi_1\rangle+\sqrt{\frac{2}{3}}\,|\psi_2\rangle,\qquad\qquad
|\phi_2\rangle=\sqrt{\frac{2}{3}}\,|\psi_1\rangle-\sqrt{\frac{1}{3}}\,|\psi_2\rangle</span> 我们有： <span class="tex-math tex-display">\begin{aligned}
\hat{F}\,|\phi_1\rangle&amp;=\sqrt{\frac{1}{3}}\,|\psi_1\rangle+2\sqrt{\frac{2}{3}}\,|\psi_2\rangle\\
&amp;=\frac{5}{3}|\phi_1\rangle-\frac{\sqrt{2}}{3}|\phi_2\rangle\\
\hat{F}\,|\phi_2\rangle&amp;=\sqrt{\frac{2}{3}}\,|\psi_1\rangle-2\sqrt{\frac{1}{3}}\,|\psi_2\rangle\\
&amp;=-\frac{\sqrt{2}}{3}|\phi_1\rangle+\frac{4}{3}|\phi_2\rangle
\end{aligned}</span> 力学量算符 <span class="tex-math">\hat{F}</span> 在 <span class="tex-math">G</span> 表象基矢间的矩阵元 <span class="tex-math">F_{ij}=\langle\phi_i|\hat{F}\,|\phi_j\rangle</span>. 相应的矩阵是： <span class="tex-math tex-display">F^{(G)}=\big(F_{ij}\big)=\begin{bmatrix}\frac{5}{3}&amp;-\frac{\sqrt{2}}{3}\\[2pt] -\frac{\sqrt{2}}{3}&amp;\frac{4}{3}\end{bmatrix}</span> <span class="tex-math">F</span> 属于本征值 <span class="tex-math">f_1=1</span> 和 <span class="tex-math">f_2=2</span> 的本征函数分别为： <span class="tex-math tex-display">\psi_1^{(G)}=\begin{bmatrix}\langle \phi_1|\psi_1\rangle\\ \langle \phi_2|\psi_1\rangle\end{bmatrix}=\frac{1}{\sqrt{3}}\begin{bmatrix}1\\ \sqrt{2}\end{bmatrix},\qquad
\psi_2^{(G)}=\begin{bmatrix}\langle \phi_1|\psi_2\rangle\\ \langle \phi_2|\psi_2\rangle\end{bmatrix}=\frac{1}{\sqrt{3}}\begin{bmatrix}\sqrt{2}\\ -1\end{bmatrix}</span></p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>选择 <span class="tex-math">F</span> 表象，则 Hilbert 空间的正交归一基矢选择为 <span class="tex-math">\{|\psi_i\rangle;\ i=1,2\}</span>. 力学量算符 <span class="tex-math">\hat{F}</span> 由实对角矩阵 <span class="tex-math tex-display">F^{(F)}=\begin{bmatrix}1&amp;0\\0&amp;2\end{bmatrix}</span> 注意到 <span class="tex-math">\langle \psi_i|\psi_j\rangle=\delta_{ij}</span>，我们看到 <span class="tex-math">F</span> 属于本征值 <span class="tex-math">f_1=1</span> 和 <span class="tex-math">f_2=2</span> 的本征函数分别为： <span class="tex-math tex-display">\psi_1^{(F)}=\begin{bmatrix}\langle \psi_1|\psi_1\rangle\\ \langle \psi_2|\psi_1\rangle\end{bmatrix}=\begin{bmatrix}1\\0\end{bmatrix},\qquad
\psi_2^{(F)}=\begin{bmatrix}\langle \psi_1|\psi_2\rangle\\ \langle \psi_2|\psi_2\rangle\end{bmatrix}=\begin{bmatrix}0\\1\end{bmatrix}</span> 力学量算符 <span class="tex-math">\hat{G}</span> 对于 <span class="tex-math">F</span> 表象基矢的作用规则是： <span class="tex-math tex-display">\begin{aligned}
\hat{G}\,|\psi_1\rangle&amp;=\sqrt{\frac{1}{3}}\,|\phi_1\rangle-\sqrt{\frac{2}{3}}\,|\phi_2\rangle\\
&amp;=-\frac{1}{3}|\psi_1\rangle+\frac{2\sqrt{2}}{3}|\psi_2\rangle\\
\hat{G}\,|\psi_2\rangle&amp;=\sqrt{\frac{2}{3}}\,|\phi_1\rangle+\sqrt{\frac{1}{3}}\,|\phi_2\rangle\\
&amp;=\frac{2\sqrt{2}}{3}|\psi_1\rangle+\frac{1}{3}|\psi_2\rangle
\end{aligned}</span> 所以，<span class="tex-math">F</span> 表象中的力学量矩阵 <span class="tex-math">G</span> 的显示形式是： <span class="tex-math tex-display">G^{(F)}=\begin{bmatrix}-\frac{1}{3}&amp;\frac{2\sqrt{2}}{3}\\[2pt] \frac{2\sqrt{2}}{3}&amp;\frac{1}{3}\end{bmatrix}</span> <span class="tex-math">G</span> 属于本征值 <span class="tex-math">g_1=1</span> 和 <span class="tex-math">g_2=-1</span> 的本征函数分别是： <span class="tex-math tex-display">\phi_1^{(F)}=\begin{bmatrix}\langle \psi_1|\phi_1\rangle\\ \langle \psi_2|\phi_1\rangle\end{bmatrix}=\frac{1}{\sqrt{3}}\begin{bmatrix}1\\ \sqrt{2}\end{bmatrix},\qquad
\phi_2^{(F)}=\begin{bmatrix}\langle \psi_1|\phi_2\rangle\\ \langle \psi_2|\phi_2\rangle\end{bmatrix}=\frac{1}{\sqrt{3}}\begin{bmatrix}\sqrt{2}\\ -1\end{bmatrix}</span></p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>表象变换矩阵和其逆矩阵分别为： <span class="tex-math tex-display">\begin{aligned}
S&amp;=\begin{bmatrix}\langle \phi_1|\psi_1\rangle&amp;\langle \phi_1|\psi_2\rangle\\ \langle \phi_2|\psi_1\rangle&amp;\langle \phi_2|\psi_2\rangle\end{bmatrix}
=\begin{bmatrix}\sqrt{\frac{1}{3}}&amp;\sqrt{\frac{2}{3}}\\[2pt] \sqrt{\frac{2}{3}}&amp;-\sqrt{\frac{1}{3}}\end{bmatrix}\\
S^{-1}&amp;=\begin{bmatrix}\langle \psi_1|\phi_1\rangle&amp;\langle \psi_1|\phi_2\rangle\\ \langle \psi_2|\phi_1\rangle&amp;\langle \psi_2|\phi_2\rangle\end{bmatrix}
=\begin{bmatrix}\sqrt{\frac{1}{3}}&amp;\sqrt{\frac{2}{3}}\\[2pt] \sqrt{\frac{2}{3}}&amp;-\sqrt{\frac{1}{3}}\end{bmatrix}
\end{aligned}</span> 显然，<span class="tex-math">S^{-1}=S^\dagger</span>. 注意到 <span class="tex-math tex-display">\langle \psi_i|\Psi\rangle=\sum_j\langle \psi_i|\phi_j\rangle\langle \phi_j|\Psi\rangle\qquad\rightsquigarrow\quad\Psi^{(F)}=S^{-1}\Psi^{(G)}</span> <span class="tex-math">S</span> 是从 <span class="tex-math">F</span> 表象到 <span class="tex-math">G</span> 表象的表象变换矩阵，而 <span class="tex-math">S^{-1}</span> 则是从 <span class="tex-math">G</span> 表象到 <span class="tex-math">F</span> 表象的表象变换矩阵。</p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>选择一个表象，例如 <span class="tex-math">G</span> 表象。力学量算符 <span class="tex-math">\hat{F}</span> 和 <span class="tex-math">\hat{G}</span> 在其中的矩阵表示已经分别由(12)式和(7)式给出。简单的计算给出： <span class="tex-math tex-display">\begin{aligned}
FG&amp;=\begin{bmatrix}\frac{5}{3}&amp;-\frac{\sqrt{2}}{3}\\[2pt] -\frac{\sqrt{2}}{3}&amp;\frac{4}{3}\end{bmatrix}\begin{bmatrix}1&amp;0\\0&amp;-1\end{bmatrix}
=\begin{bmatrix}\frac{5}{3}&amp;\frac{\sqrt{2}}{3}\\[2pt] -\frac{\sqrt{2}}{3}&amp;-\frac{4}{3}\end{bmatrix}\\
GF&amp;=\begin{bmatrix}1&amp;0\\0&amp;-1\end{bmatrix}\begin{bmatrix}\frac{5}{3}&amp;-\frac{\sqrt{2}}{3}\\[2pt] -\frac{\sqrt{2}}{3}&amp;\frac{4}{3}\end{bmatrix}
=\begin{bmatrix}\frac{5}{3}&amp;-\frac{\sqrt{2}}{3}\\[2pt] \frac{\sqrt{2}}{3}&amp;-\frac{4}{3}\end{bmatrix}
\end{aligned}</span> 所以， <span class="tex-math tex-display">[F,\ G]=\begin{bmatrix}0&amp;\frac{2\sqrt{2}}{3}\\[2pt] -\frac{2\sqrt{2}}{3}&amp;0\end{bmatrix}=i\frac{2\sqrt{2}}{3}\sigma_2\neq0</span> 鉴于 <span class="tex-math">F</span> 与 <span class="tex-math">G</span> 不对易，对这两个力学量进行测量一般不会同时有确定的测量值，除非 <span class="tex-math">\langle\sigma_2\rangle_\Psi=0</span>.</p>
</dd>
</dl>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>考虑一个二能级体系，其哈密顿算符在某力学量表象中表达为 <span class="tex-math tex-display">H=\begin{pmatrix}\epsilon_0&amp;\alpha\\ i\epsilon_0&amp;-\epsilon_0\end{pmatrix}</span> 式中约定 <span class="tex-math">\epsilon_0</span> 和 <span class="tex-math">\alpha</span> 是一些复常数且 <span class="tex-math">\epsilon_0&gt;0</span>. (a) 请问参数 <span class="tex-math">\alpha</span> 如何取值(5分)? (b) 请确定体系的能量本征值谱(5分). (c) 假设体系在 <span class="tex-math">t=0</span> 时刻处在量子态 <span class="tex-math tex-display">|\psi(0)\rangle=\frac{1}{\sqrt{5}}\begin{pmatrix}i\\2\end{pmatrix}</span> 并自然演化到 <span class="tex-math">t</span> 时刻(<span class="tex-math">t&gt;0</span>)，请确定量子态 <span class="tex-math">|\psi(t)\rangle</span>(5分)以及体系分别坍塌到 <span class="tex-math">|1\rangle=\begin{pmatrix}1\\0\end{pmatrix}</span> 与 <span class="tex-math">|2\rangle=\begin{pmatrix}0\\1\end{pmatrix}</span> 的概率(10分).</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>哈密顿算符 <span class="tex-math">H</span> 必须由厄米矩阵表示。所以参数 <span class="tex-math">\alpha</span> 取值只能是： <span class="tex-math tex-display">\alpha=-i\epsilon_0</span></p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>设 <span class="tex-math">H</span> 的本征值为 <span class="tex-math">E</span>，其取值决定于代数方程 <span class="tex-math tex-display">0=\begin{vmatrix}\epsilon_0-E&amp;-i\epsilon_0\\ i\epsilon_0&amp;-\epsilon_0-E\end{vmatrix}=-\big(\epsilon_0^2-E^2\big)-\epsilon_0^2=E^2-2\epsilon_0^2</span> 所以，体系的能量本征值谱是： <span class="tex-math tex-display">E_\pm=\pm\sqrt{2}\,\epsilon_0</span> <span class="tex-math">H</span> 属于本征值 <span class="tex-math">E_\pm</span> 的本征矢量分别为： <span class="tex-math tex-display">\begin{aligned}
|\psi_+\rangle&amp;=\frac{1}{2}\sqrt{2+\sqrt{2}}\begin{pmatrix}i\\ 1-\sqrt{2}\end{pmatrix}=\frac{1}{2}\sqrt{2+\sqrt{2}}\,\Big[i\,|1\rangle-(\sqrt{2}-1)\,|2\rangle\Big]\\
|\psi_-\rangle&amp;=\frac{1}{2}\sqrt{2+\sqrt{2}}\begin{pmatrix}\sqrt{2}-1\\ -i\end{pmatrix}=\frac{1}{2}\sqrt{2+\sqrt{2}}\,\Big[(\sqrt{2}-1)\,|1\rangle-i\,|2\rangle\Big]
\end{aligned}</span> 换言之， <span class="tex-math tex-display">\begin{aligned}
|1\rangle&amp;=\frac{1}{2}\sqrt{2+\sqrt{2}}\,\Big[-i\,|\psi_+\rangle+(\sqrt{2}-1)\,|\psi_-\rangle\Big]\\
|2\rangle&amp;=\frac{1}{2}\sqrt{2+\sqrt{2}}\,\Big[-(\sqrt{2}-1)\,|\psi_+\rangle+i\,|\psi_-\rangle\Big]
\end{aligned}</span> 题设的体系初态可以按照能量本征态做如下展开： <span class="tex-math tex-display">\begin{aligned}
|\psi(0)\rangle&amp;=\frac{1}{\sqrt{5}}\Big[i\,|1\rangle+2\,|2\rangle\Big]\\
&amp;=\frac{\sqrt{2+\sqrt{2}}}{2\sqrt{5}}\Big[(3-2\sqrt{2})\,|\psi_+\rangle+i(\sqrt{2}+1)\,|\psi_-\rangle\Big]
\end{aligned}</span></p>
</dd>
<dt><span><span class="tex-math">\circ</span></span></dt>
<dd>
<p>哈密段算符 <span class="tex-math">H</span> 不显含时间，故态矢量的时间演化算符是： <span class="tex-math tex-display">\hat{U}(t)=\exp\left(-iHt/\hbar\right)</span> 体系自然演化到 <span class="tex-math">t</span> 时刻，其态矢量是： <span class="tex-math tex-display">\begin{aligned}
|\psi(t)\rangle&amp;=\hat{U}(t)\,|\psi(0)\rangle\\
&amp;=\frac{\sqrt{2+\sqrt{2}}}{2\sqrt{5}}\Big[(3-2\sqrt{2})\hat{U}(t)\,|\psi_+\rangle+i(\sqrt{2}+1)\hat{U}(t)\,|\psi_-\rangle\Big]\\
&amp;=\frac{\sqrt{2+\sqrt{2}}}{2\sqrt{5}}\Big[(3-2\sqrt{2})e^{-iE_+t/\hbar}\,|\psi_+\rangle+i(\sqrt{2}+1)e^{-iE_-t/\hbar}\,|\psi_-\rangle\Big]\\
&amp;=i\,\frac{2+\sqrt{2}}{4\sqrt{5}}\Big[(3-2\sqrt{2})e^{-iE_+t/\hbar}+e^{-iE_-t/\hbar}\Big]\,|1\rangle\\
&amp;\quad+\frac{2+\sqrt{2}}{4\sqrt{5}}\Big[(7-5\sqrt{2})e^{-iE_+t/\hbar}+(\sqrt{2}+1)e^{-iE_-t/\hbar}\Big]\,|2\rangle
\end{aligned}</span> <span class="tex-math">|\psi(t)\rangle</span> 坍塌到 <span class="tex-math">|1\rangle</span> 的概率为： <span class="tex-math tex-display">\begin{aligned}
P_1(t)&amp;=\Big|\langle 1|\psi(t)\rangle\Big|^2\\
&amp;=\frac{3+2\sqrt{2}}{40}\Big|(3-2\sqrt{2})e^{-iE_+t/\hbar}+e^{-iE_-t/\hbar}\Big|^2\\
&amp;=\frac{1}{20}\Big[3+\cos\Big(2\sqrt{2}\,\epsilon_0t/\hbar\Big)\Big]
\end{aligned}</span> 而 <span class="tex-math">|\psi(t)\rangle</span> 坍塌到 <span class="tex-math">|2\rangle</span> 的概率为： <span class="tex-math tex-display">\begin{aligned}
P_2(t)&amp;=\Big|\langle 2|\psi(t)\rangle\Big|^2\\
&amp;=\frac{3+2\sqrt{2}}{40}\Big|(7-5\sqrt{2})e^{-iE_+t/\hbar}+(\sqrt{2}+1)e^{-iE_-t/\hbar}\Big|^2\\
&amp;=\frac{1}{20}\Big[17-\cos\Big(2\sqrt{2}\,\epsilon_0t/\hbar\Big)\Big]
\end{aligned}</span></p>
</dd>
</dl>
</dd>
</dl>
</div>
