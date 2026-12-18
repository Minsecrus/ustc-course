---
title: "2023 年秋季学期量子力学（A）期末试卷（杨焕雄班）及参考解答"
---

# 2023 年秋季学期量子力学（A）期末试卷（杨焕雄班）及参考解答

<div class="exam-links">

阅读：[试题](/physics/quantum-mechanics/2023-fall-final-yhx) / [答案](/physics/quantum-mechanics/2023-fall-final-yhx-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/pdf/2023-fall-final-yhx-with-answers.pdf) · [⬇️ 下载 PDF（128 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/quantum-mechanics/pdf/2023-fall-final-yhx-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/latex/2023-fall-final-yhx/2023-fall-final-yhx.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2023-fall-final-yhx-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/quantum-mechanics/raw/2023-fall-final-yhx-2.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>考虑一个二能级体系，其哈密顿算符在某力学量表象中表达为 <span class="tex-math tex-display">H=\begin{pmatrix} E_1+\epsilon &amp; \epsilon\\ \epsilon &amp; E_2+\epsilon\end{pmatrix}\tag{1}</span> 式中约定 <span class="tex-math">E_1</span>，<span class="tex-math">E_2</span> 与 <span class="tex-math">\epsilon</span> 皆为实常数，它们的取值满足不等式 <span class="tex-math">E_2&gt;E_1\gg\epsilon&gt;0</span>. (a) 请精确求解体系的能量本征值谱和能量本征矢量系(10分). (b) 请使用微扰论计算能量本征态和本征值的近似表达式，要求能量本征态与能量本征值的精度分别保持在参数 <span class="tex-math">\epsilon</span> 的线性和二次幂(10分).</p>
<p><strong>【解答】</strong> (a) 设能量本征值方程为 <span class="tex-math">H|\lambda\rangle=\lambda|\lambda\rangle</span>，试把 <span class="tex-math">|\lambda\rangle</span> 表为： <span class="tex-math tex-display">|\lambda\rangle=\begin{pmatrix}a_\lambda\\ b_\lambda\end{pmatrix}\tag{2}</span> 则决定能量本征值 <span class="tex-math">\lambda</span> 的方程是： <span class="tex-math tex-display">\begin{vmatrix}E_1+\epsilon-\lambda &amp; \epsilon\\ \epsilon &amp; E_2+\epsilon-\lambda\end{vmatrix}=0\tag{3}</span> 即： <span class="tex-math tex-display">\lambda^2-(E_1+E_2+2\epsilon)\lambda+\big[E_1E_2+(E_1+E_2)\epsilon\big]=0\tag{4}</span> 体系的能量本征值谱是<span style="color: red!75!black">[正确写出(5)式得5分]</span>： <span class="tex-math tex-display">\lambda_\pm=\frac12\left[(E_1+E_2+2\epsilon)\pm\sqrt{(E_2-E_1)^2+4\epsilon^2}\,\right]\tag{5}</span> 将上式做泰勒展开并把精度保持到 <span class="tex-math">\epsilon^2</span>，则体系能量本征值的近似值是<span style="color: red!75!black">[没有写出(5)式，但直接正确写出了(6)式，得2分. 这是因为本小题明确要求写出精确解.]</span>： <span class="tex-math tex-display">\lambda_\pm\approx\frac12\Big[(E_1+E_2)\pm(E_2-E_1)\Big]+\epsilon\pm\frac{\epsilon^2}{E_2-E_1}\tag{6}</span> 换言之， <span class="tex-math tex-display">\lambda_+\approx E_2+\epsilon+\frac{\epsilon^2}{E_2-E_1},\qquad \lambda_-\approx E_1+\epsilon-\frac{\epsilon^2}{E_2-E_1}\tag{7}</span> 归一化能量本征矢量的二分量 <span class="tex-math">(a_\lambda,\ b_\lambda)</span> 决定于方程组： <span class="tex-math tex-display">(E_1+\epsilon-\lambda)a_\lambda+\epsilon b_\lambda=0,\qquad |a_\lambda|^2+|b_\lambda|^2=1\tag{8}</span> 它的解可取为： <span class="tex-math tex-display">a_\lambda=\frac{\epsilon}{\sqrt{(E_1+\epsilon-\lambda)^2+\epsilon^2}},\qquad b_\lambda=-\frac{E_1+\epsilon-\lambda}{\sqrt{(E_1+\epsilon-\lambda)^2+\epsilon^2}}\tag{9}</span> 所以，<span class="tex-math">H</span> 属于本征值 <span class="tex-math">\lambda_\pm</span> 的本征矢量是<span style="color: red!75!black">[正确写出了(10)式或者(8)式，得5分；缺失归一化条件，或者未对本征矢量进行归一化，或者归一化出错，扣3分]</span>： <span class="tex-math tex-display">|\lambda_\pm\rangle=\frac{1}{\sqrt{(E_1+\epsilon-\lambda_\pm)^2+\epsilon^2}}\begin{bmatrix}\epsilon\\ -(E_1+\epsilon-\lambda_\pm)\end{bmatrix}\tag{10}</span> 将上式按小量 <span class="tex-math">\epsilon</span> 做泰勒展开并精确到 <span class="tex-math">\epsilon</span> 的一次幂，我们有： <span class="tex-math tex-display">|\lambda_+\rangle\approx\begin{bmatrix}\epsilon/(E_2-E_1)\\ 1\end{bmatrix},\qquad |\lambda_-\rangle\approx\begin{bmatrix}1\\ -\epsilon/(E_2-E_1)\end{bmatrix}\tag{11}</span> (b) 现在把哈密顿算符重新表为 <span class="tex-math">H=H_0+H'</span>, <span class="tex-math tex-display">H_0=\begin{pmatrix}E_1&amp;0\\ 0&amp;E_2\end{pmatrix},\qquad H'=\begin{pmatrix}\epsilon&amp;\epsilon\\ \epsilon&amp;\epsilon\end{pmatrix}\tag{12}</span> 视 <span class="tex-math">H_0</span> 为 <span class="tex-math">H</span> 的主体，<span class="tex-math">H'</span> 为微扰. <span class="tex-math">H_0</span> 与 <span class="tex-math">H'</span> 均为厄米矩阵，<span class="tex-math">E_1</span> 和 <span class="tex-math">E_2</span> 是 <span class="tex-math">H_0</span> 的两个本征值. <span class="tex-math">H_0</span> 属于这两个本征值的本征矢量分别为 <span class="tex-math">|1\rangle=\begin{pmatrix}1\\0\end{pmatrix}</span> 和 <span class="tex-math">|2\rangle=\begin{pmatrix}0\\1\end{pmatrix}</span>，<span class="tex-math">H'</span> 在其中的矩阵元求得为： <span class="tex-math tex-display">\langle i|H'|j\rangle=\epsilon\,;\qquad i,\ j=1,\ 2\tag{13}</span> 所以按非简并态微扰论，<span class="tex-math">H</span> 的基态能量与能量本征矢量分别为： <span class="tex-math tex-display">\begin{aligned}
\lambda_-&amp;=E_1+\langle1|H'|1\rangle+\frac{|\langle2|H'|1\rangle|^2}{E_1-E_2}\\
&amp;=E_1+\epsilon-\frac{\epsilon^2}{E_2-E_1}
\end{aligned}\tag{14}</span> <span class="tex-math tex-display">\begin{aligned}
|\lambda_-\rangle&amp;=|1\rangle+\frac{\langle2|H'|1\rangle}{E_1-E_2}|2\rangle\\
&amp;=|1\rangle+\frac{\epsilon}{E_1-E_2}|2\rangle\\
&amp;=\begin{bmatrix}1\\ -\epsilon/(E_2-E_1)\end{bmatrix}
\end{aligned}\tag{15}</span> <span class="tex-math">H</span> 的第一激发态能量与能量本征矢量分别为： <span class="tex-math tex-display">\begin{aligned}
\lambda_+&amp;=E_2+\langle2|H'|2\rangle+\frac{|\langle1|H'|2\rangle|^2}{E_2-E_1}\\
&amp;=E_2+\epsilon+\frac{\epsilon^2}{E_2-E_1}
\end{aligned}\tag{16}</span> <span class="tex-math tex-display">\begin{aligned}
|\lambda_+\rangle&amp;=|2\rangle+\frac{\langle1|H'|2\rangle}{E_2-E_1}|1\rangle\\
&amp;=|2\rangle+\frac{\epsilon}{E_2-E_1}|1\rangle\\
&amp;=\begin{bmatrix}\epsilon/(E_2-E_1)\\ 1\end{bmatrix}
\end{aligned}\tag{17}</span> 显然，两种计算给出的结果是一致的<span style="color: red!75!black">[正确写出了(14)-(17)式，得10分. 漏算了能级的一级修正，扣3分. 因为 <span class="tex-math">|\lambda_\pm\rangle</span> 在微扰论意义下已经归一化，倘若对本征态矢量再多做一次物理上无法理解的归一化，扣2分]</span>.</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>考虑一个在中心力场 <span class="tex-math">V(r)</span> 中运动的零自旋粒子，设其处在由如下波函数描写的量子态： <span class="tex-math tex-display">\psi(r,\theta,\phi)=\frac{1}{\sqrt3}R(r)\Theta(\theta)\cos(3\phi)\tag{18}</span> 式中因子波函数 <span class="tex-math">R(r)</span> 与 <span class="tex-math">\Theta(\theta)</span> 的函数形式均未知. (a) 倘若在此态下对体系的轨道角动量 <span class="tex-math">z</span>-分量 <span class="tex-math">L_3</span> 做一次测量，请问可能的测量值有哪些(10分)? (b) 倘若接下来测量体系的轨道角动量平方 <span class="tex-math">\bm{L}^2</span>，请问有哪些可能的测量值(10分)?</p>
<p><strong>【解答】</strong> (a) 注意到 <span class="tex-math">\hat{L}_3=-i\hbar\frac{\partial}{\partial\phi}</span>，且 <span class="tex-math tex-display">\cos(3\phi)=\frac12\left[e^{3i\phi}+e^{-3i\phi}\right]\tag{19}</span> 我们看到： <span class="tex-math tex-display">\hat{L}_3\psi(r,\theta,\phi)\propto\hat{L}_3\cos(3\phi)=\frac12\left[(3\hbar)e^{3i\phi}+(-3\hbar)e^{-3i\phi}\right]\tag{20}</span> 所以，在所给的 <span class="tex-math">\psi(r,\theta,\phi)</span> 态下测量 <span class="tex-math">L_3</span>，可能的测量值只有 <span class="tex-math">\pm3\hbar</span><span style="color: red!75!black">[正确写出 <span class="tex-math">\pm 3\hbar</span> 或者(20)式，得10分. 可能的测量值每缺少一个扣5分. 没有明确写出 <span class="tex-math">L_3</span> 的可能测量值但写出了(19)式，得3分]</span>.</p>
<p>(b) 轨道角动量平方 <span class="tex-math">\bm{L}^2</span> 的测量值是它的本征值，即 <span class="tex-math">l(l+1)\hbar^2</span>. 角量子数 <span class="tex-math">l</span> 是磁量子数 <span class="tex-math">m</span> 的最大取值. 在所指定的量子态 <span class="tex-math">\psi(r,\theta,\phi)</span> 下 <span class="tex-math">m</span> 的可能取值只有 <span class="tex-math">m=\pm3</span>，它意味着 <span class="tex-math">l\geq3</span>. 所以，倘若在题目所给的 <span class="tex-math">\psi(r,\theta,\phi)</span> 态下测量 <span class="tex-math">\bm{L}^2</span>，可能的测量值有<span style="color: red!75!black">[写出 <span class="tex-math">l(l+1)\hbar^2</span>，得5分，答案中未写出 <span class="tex-math">\hbar</span> 与 <span class="tex-math">\hbar^2</span>，扣3分. 正确写出 <span class="tex-math">l</span> 的取值范围，得5分. 仅指出 <span class="tex-math">l\geq 3</span> 但未指明 <span class="tex-math">l</span> 取值正整数，不得分(即扣5分)]</span>： <span class="tex-math tex-display">l(l+1)\hbar^2\,;\qquad l=3,\ 4,\ 5,\ \cdots\tag{21}</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>考虑由全同粒子构成的二粒子体系. 设粒子质量为 <span class="tex-math">\mu</span>，自旋为 <span class="tex-math">s=1/2</span>. 不计二粒子之间可能存在的相互作用，体系的哈密顿算符可表为 <span class="tex-math">\hat{H}=\hat{H}_1+\hat{H}_2</span>，式中 <span class="tex-math tex-display">\hat{H}_j=-\frac{\hbar^2}{2\mu}\frac{\partial^2}{\partial x_j^2}+\frac12\mu\omega^2x_j^2,\qquad\qquad (j=1,\ 2)\tag{22}</span> 计及粒子自旋，请分别确定出体系前2个最低能级的：(a)能量本征值(5分)；(b)归一化能量本征函数(10分)；(c)各个能级的简并度(5分).</p>
<p><strong>Hint:</strong></p>
<p><span class="tex-math">\hat{H}_j</span> 本征值方程 <span class="tex-math">\hat{H}_j\psi_{n_j}(x_j)=\varepsilon_{n_j}\psi_{n_j}(x_j)</span> 的解是： <span class="tex-math tex-display">\varepsilon_{n_j}=\left(n_j+\frac12\right)\hbar\omega,\qquad \psi_{n_j}(x_j)=\sqrt{\frac{\alpha}{\sqrt{\pi}\,2^{n_j}n_j!}}\,H_{n_j}(\alpha x_j)e^{-\alpha^2x_j^2/2},\qquad n_j=0,\ 1,\ 2,\ \cdots\tag{23}</span> 式中 <span class="tex-math">\alpha=\sqrt{\mu\omega/\hbar}</span>，<span class="tex-math">H_{n_j}(\alpha x_j)</span> 是 <span class="tex-math">n_j</span> 阶的厄米多项式. 几个低阶厄米多项式的显示表达式是：<span class="tex-math">H_0(\alpha x_j)=1</span>，<span class="tex-math">H_1(\alpha x_j)=2\alpha x_j</span>，<span class="tex-math">H_2(\alpha x_j)=4\alpha^2x_j^2-2</span>.</p>
<p><strong>【解答】</strong> (a) 体系基态的能量本征值为 <span class="tex-math">E_1=\hbar\omega</span>，第一激发态的能量本征值为 <span class="tex-math">E_2=2\hbar\omega</span><span style="color: red!75!black">[结论正确得5分. 结论错误不得分]</span>.</p>
<p>(b) 全同费米子体系的波函数须关于粒子交换具有反对称性. 因此，体系归一化的基态波函数是： <span class="tex-math tex-display">\Psi_1(1,2)=\psi_0(x_1)\psi_0(x_2)\cdot\frac{1}{\sqrt2}\left[\begin{pmatrix}1\newline 0\end{pmatrix}_1\begin{pmatrix}0\newline 1\end{pmatrix}_2-\begin{pmatrix}0\newline 1\end{pmatrix}_1\begin{pmatrix}1\newline 0\end{pmatrix}_2\right]\tag{24}</span> 而归一化的第一激发态波函数是： <span class="tex-math tex-display">\Psi_2(1,2)=\frac{1}{\sqrt2}\Big[\psi_0(x_1)\psi_1(x_2)-\psi_1(x_1)\psi_0(x_2)\Big]\chi_{1,m_s}\tag{25}</span> 和 <span class="tex-math tex-display">\Psi_2'(1,2)=\frac12\Big[\psi_0(x_1)\psi_1(x_2)+\psi_1(x_1)\psi_0(x_2)\Big]\left[\begin{pmatrix}1\newline 0\end{pmatrix}_1\begin{pmatrix}0\newline 1\end{pmatrix}_2-\begin{pmatrix}0\newline 1\end{pmatrix}_1\begin{pmatrix}1\newline 0\end{pmatrix}_2\right]\tag{26}</span> 其中 <span class="tex-math">\chi_{1,m_s}</span> 是自旋三重态波函数，它有 3 种候选形式： <span class="tex-math tex-display">\begin{aligned}
\chi_{11}&amp;=\begin{pmatrix}1\newline 0\end{pmatrix}_1\begin{pmatrix}1\newline 0\end{pmatrix}_2\\
\chi_{10}&amp;=\frac{1}{\sqrt2}\left[\begin{pmatrix}1\newline 0\end{pmatrix}_1\begin{pmatrix}0\newline 1\end{pmatrix}_2+\begin{pmatrix}0\newline 1\end{pmatrix}_1\begin{pmatrix}1\newline 0\end{pmatrix}_2\right]\\
\chi_{1,-1}&amp;=\begin{pmatrix}0\newline 1\end{pmatrix}_1\begin{pmatrix}0\newline 1\end{pmatrix}_2
\end{aligned}\tag{27}</span> <span style="color: red!75!black">[评分标准：]</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span style="color: red!75!black">三个波函数全写对得10分，写出一个得3分，写出两个得6分.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span style="color: red!75!black">没有写出自旋态波函数 <span class="tex-math">\chi</span> 显示形式的，扣2分.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span style="color: red!75!black">把体系误当玻色子系统处理的，视严重程度扣5-10分.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span style="color: red!75!black">因本题相似于作业原题再考虑到考试采取的是开卷形式，凡波函数不归一化或者仅写出波函数的大致形式，不得分.</span></p>
</dd>
</dl>
<p>(c) 体系的基态不简并，<span class="tex-math">f_1=1</span>. 第一激发态是4重简并的，<span class="tex-math">f_2=4</span><span style="color: red!75!black">[结论正确得5分. 结论错误不得分]</span>.</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>氢原子起初(<span class="tex-math">t\leq0</span>)处在基态 <span class="tex-math">\psi_{100}(\bm{r})</span>. 从 <span class="tex-math">t=0</span> 时刻起将其置于时变的均匀外电场 <span class="tex-math">\bm{E}(t)=\mathscr{E}_0e^{-t/\tau}\bm{e}_3</span> 中，式中 <span class="tex-math">\tau</span> 为一正的实参数，<span class="tex-math">\bm{e}_3</span> 是笛卡尔坐标系第3轴方向的单位基矢. 使用含时微扰论至一级近似，计算：在足够长的时间之后(即 <span class="tex-math">t\to\infty</span>)，氢原子被发现处在第一激发态[即氢原子主量子数 <span class="tex-math">n=2</span> 的能量本征态 <span class="tex-math">\psi_{21m}(\bm{r})</span>]的概率(20分). 计算过程中请忽略电子的自旋.</p>
<p><strong>【解答】</strong> 氢原子中的电子与时变外电场之间存在电偶极相互作用， <span class="tex-math tex-display">\hat{V}(t)=-\bm{p}\cdot\bm{E}(t)=e\mathscr{E}_0x_3e^{-t/\tau}=e\mathscr{E}_0r\cos\theta e^{-t/\tau}\tag{28}</span> <span class="tex-math">\hat{V}(t)</span> 引起的电子跃迁矩阵元是 <span class="tex-math">\langle f|x_3|i\rangle</span>，其中 <span class="tex-math">|i\rangle=|100\rangle</span>，<span class="tex-math">|f\rangle=|21m\rangle</span>，磁量子数 <span class="tex-math">m</span> 的可能取值是0和 <span class="tex-math">\pm1</span>. 注意到 <span class="tex-math">\bm{r}=x_i\bm{e}_i</span> 是矢量算符，<span class="tex-math">\big[\hat{L}_3,x_j\big]=i\hbar\epsilon_{3jk}x_k</span>，且 <span class="tex-math">|i\rangle</span> 和 <span class="tex-math">|f\rangle</span> 均是 <span class="tex-math">\hat{L}_3</span> 的本征态，我们有： <span class="tex-math tex-display">i\hbar\epsilon_{3jk}\langle21m|x_k|100\rangle=\langle21m|\big[\hat{L}_3,x_j\big]|100\rangle=m\hbar\langle21m|x_j|100\rangle\tag{29}</span> 由此知：<span class="tex-math">m\langle21m|x_3|100\rangle=0</span>. 所以， <span class="tex-math tex-display">\langle21,\pm1|x_3|100\rangle=0\tag{30}</span> 唯一可能非零的跃迁矩阵元是 <span class="tex-math">\langle210|x_3|100\rangle</span>. 位置表象中氢原子前两个最低的能量本征函数是： <span class="tex-math tex-display">\begin{aligned}
\psi_{100}(r,\theta,\phi)&amp;=\frac{1}{\sqrt{\pi a^3}}e^{-r/a}\\
\psi_{210}(r,\theta,\phi)&amp;=\frac{r}{4\sqrt{2\pi}\,a^{5/2}}e^{-r/2a}\cos\theta
\end{aligned}\tag{31}</span> 式中 <span class="tex-math">a</span> 是电子的玻尔半径， <span class="tex-math tex-display">a=\frac{\hbar^2}{\mu e^2}\tag{32}</span> 所以， <span class="tex-math tex-display">\begin{aligned}
\langle210|x_3|100\rangle&amp;=\int\mathrm{d}^3x\ \psi^*_{210}(\bm{r})x_3\psi_{100}(\bm{r})\\
&amp;=\frac{1}{2\sqrt2\,a^4}\int_0^\infty r^4e^{-3r/2a}\mathrm{d}r\int_0^\pi\cos^2\theta\sin\theta\mathrm{d}\theta\\
&amp;=\frac{1}{2\sqrt2\,a^4}\cdot\frac{256a^5}{81}\cdot\frac23\\
&amp;=\frac{256}{243\sqrt2}a\\
&amp;=\frac{2^8}{3^5\sqrt2}a
\end{aligned}\tag{33}</span> 电子跃迁初末态之间的能级差可通过 <span class="tex-math tex-display">\omega_{fi}=\frac{E_2-E_1}{\hbar}=-\frac{e^2}{2a\hbar}\left(\frac{1}{2^2}-1\right)=\frac{3e^2}{8a\hbar}\tag{34}</span> 描写. 所以，时变外电场引起的氢原子中电子从基态 <span class="tex-math">|100\rangle</span> 跃迁到第一激发态 <span class="tex-math">|210\rangle</span> 的概率幅是： <span class="tex-math tex-display">\begin{aligned}
a_f^{(1)}(t)&amp;=\frac{1}{i\hbar}\int_0^t\langle f|\hat{V}(t')|i\rangle e^{i\omega_{fi}t'}\mathrm{d}t'\\
&amp;=\frac{e\mathscr{E}_0}{i\hbar}\langle210|x_3|100\rangle\int_0^t\exp[-(\frac{1}{\tau}-i\omega_{fi})t']\mathrm{d}t'\\
&amp;=\frac{e\mathscr{E}_0}{i\hbar}\cdot\frac{2^8a}{3^5\sqrt2}\cdot\frac{\tau}{1-i\omega_{fi}\tau}\left[1-e^{-(1-i\omega_{fi}\tau)t/\tau}\right]
\end{aligned}\tag{35}</span> 当 <span class="tex-math">t\to\infty</span>， <span class="tex-math tex-display">a_f^{(1)}(\infty)\approx\frac{e\mathscr{E}_0}{i\hbar}\cdot\frac{2^8a}{3^5\sqrt2}\cdot\frac{\tau}{1-i\omega_{fi}\tau}\tag{36}</span> 跃迁概率为： <span class="tex-math tex-display">\mathcal{P}_{fi}(\infty)=\left|a_f^{(1)}(\infty)\right|^2=\frac{2^{15}a^2e^2\mathscr{E}_0^2}{3^{10}\hbar^2}\frac{\tau^2}{1+(\omega_{fi}\tau)^2}\tag{37}</span> 电子跃迁到第一激发态 <span class="tex-math">|211\rangle</span> 和 <span class="tex-math">|21,-1\rangle</span> 的概率均为零.</p>
<p><span style="color: red!75!black">[评分标准：]</span></p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p><span style="color: red!75!black">写出 <span class="tex-math">\langle21m|x_i|100\rangle=\begin{cases}0, &amp; m=\pm1\\ \text{nonzero} &amp; m=0\end{cases}</span> 或者计算出矩阵元 <span class="tex-math">\langle210|x_3|100\rangle</span> 正确表达式的，得5分.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span style="color: red!75!black">正确求出 <span class="tex-math">a_f^{(1)}(t)</span> 表达式，得5分. 计算结果错误但出发点正确，得1分.</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span style="color: red!75!black">求出跃迁概率得5分. 跃迁概率表达式基本正确，仅漏写了一两个常数如 <span class="tex-math">e</span> 和 <span class="tex-math">\mathscr{E}_0</span>, 关键性的含时因子正确，得3分. 关键性因子错了，不得分(即扣5分).</span></p>
</dd>
<dt><span>•</span></dt>
<dd>
<p><span style="color: red!75!black">明确写出跃迁到 <span class="tex-math">|211\rangle</span> 和 <span class="tex-math">|21,-1\rangle</span> 概率为零的结论，得5分. 写错或者漏写不得分.</span></p>
</dd>
</dl>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>一个质量为 <span class="tex-math">\mu</span>、能量为 <span class="tex-math">E=\hbar^2k^2/2\mu</span> 的自由粒子进入到中心力场 <span class="tex-math">V(r)=V_0e^{-r^2/a^2}</span> 并发生了弹性散射，约定常参数 <span class="tex-math">V_0</span> 与 <span class="tex-math">a</span> 均大于零，它们分别描写相互作用有效势能的峰值和力程. (a) 使用一级波恩近似计算粒子的微分散射截面(10分)；(b) 求出总散射截面(7分)；(c)倘若 <span class="tex-math">E\approx V_0=\gamma\hbar^2/2\mu a^2</span> 且无量纲参数 <span class="tex-math">\gamma\gg5</span>，请写出总散射截面的近似表达式(3分).</p>
<p><strong>Hint:</strong> <span class="tex-math tex-display">\int_0^\infty e^{-\alpha x^2}\sin(\beta x)x\,\mathrm{d}x=\frac{\sqrt{\pi}\,\beta}{4\alpha^{3/2}}\,e^{-\frac{\beta^2}{4\alpha}}\,;\qquad\forall\ \alpha&gt;0,\ \ \beta&gt;0\tag{38}</span></p>
<p><strong>【解答】</strong> (a) 根据弹性散射的一级波恩近似，散射振幅由下式决定<span style="color: red!75!black">[求出(39)式得6分. <span class="tex-math">f(\theta)</span> 缺少负号，扣2分. 计算 <span class="tex-math">f(\theta)</span> 的中间步骤部分正确但结果错误，视过程完整度给2-5分. 计算过程与结果均错误，但出发点正确，给1分(考虑到考试采取的是开卷形式，写出正确公式并无难度)]</span>： <span class="tex-math tex-display">\begin{aligned}
f(\theta)&amp;=-\frac{2\mu}{\hbar^2q}\int_0^\infty V(r)\sin(qr)r\mathrm{d}r=-\frac{2\mu V_0}{\hbar^2q}\int_0^\infty e^{-r^2/a^2}\sin(qr)r\mathrm{d}r\\
&amp;=-\frac{\sqrt{\pi}\mu V_0a^3}{2\hbar^2}\exp\left(-a^2q^2/4\right)
\end{aligned}\tag{39}</span> 式中 <span class="tex-math">q=2k\sin(\theta/2)</span> 散射前后粒子的动量转移，<span class="tex-math">\theta</span> 为散射角，<span class="tex-math">k=\sqrt{2\mu E}/\hbar</span>. 微分散射截面为<span style="color: red!75!black">[求出(40)式得4分. 仅仅写出 <span class="tex-math">\sigma(\theta)=|f(\theta)|^2</span> 但没有写出(40)式的最终表式，给1分]</span>： <span class="tex-math tex-display">\sigma(\theta)=\left|f(\theta)\right|^2=\frac{\pi\mu^2V_0^2a^6}{4\hbar^4}\exp\left(-a^2q^2/2\right)\tag{40}</span> (b) 总散射截面是<span style="color: red!75!black">[正确求出(41)式或者(42)式得7分. 计算结果中缺少一部分参数，如 <span class="tex-math">\hbar</span>, <span class="tex-math">\mu</span> 或写错了参数的幂次，扣4分. 差一个负号扣2分. 计算中若出现多处纰漏，则不得分]</span>： <span class="tex-math tex-display">\sigma_T=2\pi\int_0^\pi\sigma(\theta)\sin\theta\mathrm{d}\theta=\frac{\pi^2\mu^2V_0^2a^4}{2k^2\hbar^4}\left[1-e^{-2a^2k^2}\right]\tag{41}</span> 或者等价地， <span class="tex-math tex-display">\sigma_T=\frac{\pi^2\mu(V_0a^2)^2}{4\hbar^2E}\left[1-e^{-4\mu a^2E/\hbar^2}\right]\tag{42}</span> (c) 倘若 <span class="tex-math">E\approx V_0=\gamma\hbar^2/2\mu a^2</span> 且 <span class="tex-math">\gamma\gg5</span>，注意到 <span class="tex-math">e^{-10}\approx4.5\times10^{-5}</span>，我们有<span style="color: red!75!black">[正确写出(43)式得3分. 若保留了项 <span class="tex-math">e^{-2\gamma}</span>，扣1分]</span>： <span class="tex-math tex-display">\sigma_T\approx\frac18\gamma\pi^2a^2\tag{43}</span></p>
</dd>
</dl>
</div>
