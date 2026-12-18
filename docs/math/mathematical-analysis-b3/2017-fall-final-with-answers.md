---
title: "2017 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答"
---

# 2017 年秋季学期数学分析 B3 期末试卷（A 卷）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2017-fall-final) / [答案](/math/mathematical-analysis-b3/2017-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2017-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（120 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2017-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2017-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<p>注意：</p>
<dl class="exam-list">
<dt><span><span class="tex-math">\star</span></span></dt>
<dd>
<p><span class="tex-math">\mathbb Z_{&gt;0}</span>，<span class="tex-math">\mathbb Z</span>，<span class="tex-math">\mathbb R</span>与<span class="tex-math">\mathbb R^d</span>分别指全体正整数的集合，全体整数的集合，全体实数的集合与<span class="tex-math">d</span>维欧氏空间。</p>
</dd>
<dt><span><span class="tex-math">\star</span></span></dt>
<dd>
<p>除第一题之外，所有问题之解答须有完整过程。</p>
</dd>
</dl>
<dl class="exam-list">
<dt><span>问题一</span></dt>
<dd>
<p>（20分）在试卷或者答题纸上直接写出如下各问的答案，不要计算过程。</p>
<p><strong>1a.</strong> <span class="tex-math">\mathbb R^2</span>的子集 <span class="tex-math tex-display">\begin{gathered}
\left\{(x_1,x_2)\in\mathbb R^2:\frac{x_1^2}{4}+\frac{x_2^2}{9}\le1\right\}
\bigcup\left\{\left(2+\frac1n,0\right):n\in\mathbb Z_{&gt;0}\right\}\\
\bigcup\left\{(x_1,x_2)\in\mathbb R^2:(x_1-3)^2+x_2^2=1\right\}
\end{gathered}</span> 的面积（二维Jordan测度）等于<span class="blank"></span>。</p>
<p><strong>1b.</strong> 具体写出一个从<span class="tex-math">\mathbb R^2</span>的度量子空间<span class="tex-math">M_1=\{(x_1,x_2)\in\mathbb R^2:x_2-x_1^2=0\}</span>到另一个度量子空间<span class="tex-math">M_2=\{(x_1,x_2)\in\mathbb R^2:x_2=0\}</span>的同胚映射：<span class="blank"></span>。</p>
<p><strong>1c.</strong> 将4阶实方阵全体构成的线性空间<span class="tex-math">\mathrm{Mat}_4</span>等同于欧氏空间<span class="tex-math">\mathbb R^{4\times4}</span>。那么四阶正交矩阵全体<span class="tex-math">\mathrm O(4)</span>是<span class="tex-math">\mathrm{Mat}_4</span>中的<span class="blank"></span>维<span class="tex-math">C^\infty</span>曲面。</p>
<p><strong>1d.</strong> <span class="tex-math">(0,+\infty)</span>上的函数<span class="tex-math">\dfrac1x</span>关于点<span class="tex-math">x_0&gt;0</span>的幂级数展开式为<span class="blank"></span>。</p>
<p><strong>1e.</strong> 极限<span class="tex-math">\displaystyle\lim_{k\to\infty}\left(\lim_{j\to\infty}\bigl(\sin(k!\pi^2)\bigr)^{2j}\right)</span>等于<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 每问4分，给分为0，4分，共两档。</p>
<p>1a. <span class="tex-math">6\pi</span>；1b. <span class="tex-math">M_1\ni(x_1,x_2)\mapsto(x_1,0)\in M_2</span>；1c. <span class="tex-math">6</span>； 1d. <span class="tex-math">\displaystyle\frac1{x_0}\sum_{n=0}^{\infty}(-1)^n\left(\frac{x-x_0}{x_0}\right)^n</span>；1e. <span class="tex-math">0</span>。</p>
</dd>
<dt><span>问题二</span></dt>
<dd>
<p>（12分）设<span class="tex-math">f:M\to N</span>为度量空间之间的映射。证明关于<span class="tex-math">f</span>的如下两个条件等价：</p>
<p>(1) 任意<span class="tex-math">N</span>的闭子集<span class="tex-math">A</span>在<span class="tex-math">f</span>下的原像<span class="tex-math">f^{-1}(A)</span>为<span class="tex-math">M</span>中的闭子集。</p>
<p>(2) 任给<span class="tex-math">M</span>中的收敛点列<span class="tex-math">\{p_n\}</span>，<span class="tex-math">\{f(p_n)\}</span>在<span class="tex-math">N</span>中收敛。</p>
<p><strong>【解答】</strong> 每问6分，给分为0–6分，共7档。</p>
<p>(1)<span class="tex-math">\Longrightarrow</span>(2) 由(1)以及闭集的余集为开集，我们知道任意<span class="tex-math">N</span>的开子集<span class="tex-math">U</span>在<span class="tex-math">f</span>下的原像<span class="tex-math">f^{-1}(U)</span>为<span class="tex-math">M</span>中的开子集。（2分）设<span class="tex-math">p_n\to p</span> in <span class="tex-math">M</span>，利用反证法证明<span class="tex-math">f(p_n)\to f(p)</span>。若不然，通过取子列的方法，我们可以不妨设存在<span class="tex-math">\epsilon_0&gt;0</span>：<span class="tex-math">d\bigl(f(p_n),f(p)\bigr)\ge\epsilon_0</span> for all <span class="tex-math">n</span>。（2分）记<span class="tex-math">B</span>为<span class="tex-math">N</span>中以<span class="tex-math">f(p)</span>为中心，以<span class="tex-math">\epsilon_0</span>为半径的开球。由于<span class="tex-math">f^{-1}(B)</span>为<span class="tex-math">M</span>的包含<span class="tex-math">p</span>的开集以及<span class="tex-math">p_n\to p</span>，当<span class="tex-math">n</span>充分大时，<span class="tex-math">p_n\in f^{-1}(B)</span>，从而<span class="tex-math">f(p_n)\in B</span>。矛盾！（2分）</p>
<p>(2)<span class="tex-math">\Longrightarrow</span>(1) 任取<span class="tex-math">N</span>的闭子集<span class="tex-math">A</span>，任取<span class="tex-math">f^{-1}(A)</span>中的收敛点列<span class="tex-math">p_n</span>，设<span class="tex-math">p_n\to p\in M</span>。由条件(2)，<span class="tex-math">f(p_n)</span>在<span class="tex-math">N</span>中收敛。（2分）对收敛于<span class="tex-math">p</span>的新混合点列<span class="tex-math">p_1,p,p_2,p,\cdots</span>运用条件(2)，（2分）得<span class="tex-math">f(p_n)\to f(p)</span>。由于<span class="tex-math">f(p_n)</span>属于闭集<span class="tex-math">A</span>，所以<span class="tex-math">f(p)\in A</span>，从而<span class="tex-math">p\in f^{-1}(A)</span>。得证<span class="tex-math">f^{-1}(A)</span>为闭集。（2分）</p>
</dd>
<dt><span>问题三</span></dt>
<dd>
<p>（8分）设<span class="tex-math">E</span>是<span class="tex-math">\mathbb R</span>的非空子集，且实数<span class="tex-math">y</span>是两个数列<span class="tex-math">\{x_n\}</span>与<span class="tex-math">\{y_n\}</span>的公共极限，其中<span class="tex-math">x_n</span>属于<span class="tex-math">E</span>，<span class="tex-math">y_n</span>是<span class="tex-math">E</span>的下界。证明<span class="tex-math">y</span>是<span class="tex-math">E</span>的下确界。</p>
<p><strong>【解答】</strong> 给分为0–8分，共9档。</p>
<p>由于<span class="tex-math">y</span>是<span class="tex-math">E</span>的下界的极限，<span class="tex-math">y</span>亦为<span class="tex-math">E</span>的下界。（4分）任给<span class="tex-math">E</span>的下界<span class="tex-math">z</span>，由于<span class="tex-math">x_n\ge z</span>，取极限得<span class="tex-math">y\ge z</span>。从而得到<span class="tex-math">y</span>是<span class="tex-math">E</span>的最大下界。（4分）</p>
</dd>
<dt><span>问题四</span></dt>
<dd>
<p>（10分）称紧致区间<span class="tex-math">I</span>上的函数列<span class="tex-math">f_1,f_2,\cdots</span>逐点有界，是指对于任意<span class="tex-math">x\in I</span>，存在<span class="tex-math">M(x)&gt;0</span>使得对于所有<span class="tex-math">k</span>成立<span class="tex-math">|f_k(x)|\le M(x)</span>。称<span class="tex-math">f_1,f_2,\cdots</span>逐点等度连续，是指对于任意<span class="tex-math">x\in I</span>与任意<span class="tex-math">1/m</span>，存在与<span class="tex-math">x</span>及<span class="tex-math">1/m</span>都有关系的<span class="tex-math">1/n</span>，使得对于所有<span class="tex-math">k</span>与所有和<span class="tex-math">x</span>的距离小于<span class="tex-math">1/n</span>的<span class="tex-math">y\in I</span>，成立<span class="tex-math">|f_k(x)-f_k(y)|\le1/m</span>。证明：紧致区间<span class="tex-math">I</span>上逐点有界且逐点等度连续的函数列<span class="tex-math">f_1,f_2,\cdots</span>必定存在一个逐点收敛的子列。</p>
<p><strong>【解答】</strong> 给分为0–10分共11档。这个题中的“紧致”条件是多余的，命题对于一般的区间都成立。</p>
<p>任取<span class="tex-math">\epsilon&gt;0</span>，对于任意<span class="tex-math">x\in I</span>，存在<span class="tex-math">I</span>中的包含<span class="tex-math">x</span>的开集<span class="tex-math">U_x</span>，任给<span class="tex-math">y\in U_x</span>，任给<span class="tex-math">k</span>，都有<span class="tex-math">|f_k(x)-f_k(y)|&lt;\frac\epsilon3</span>。由于<span class="tex-math">\{f_n\}</span>逐点有界，利用对角线证法，可以不妨设<span class="tex-math">\{f_n\}</span>在<span class="tex-math">I</span>的一个可数稠密子集<span class="tex-math">\{a_1,a_2,\cdots\}</span>上逐点收敛。</p>
<p>任取<span class="tex-math">x\in I</span>，由稠密性不妨设<span class="tex-math">a_1</span>属于<span class="tex-math">U_x</span>。由于<span class="tex-math">\{f_n(a_1)\}</span>收敛，那么存在<span class="tex-math">N</span>，当<span class="tex-math">k,\ell\ge N</span>时，<span class="tex-math">|f_k(a_1)-f_\ell(a_1)|&lt;\frac\epsilon3</span>。此时，再由第一段中的不等式和三角不等式，成立 <span class="tex-math tex-display">|f_k(x)-f_\ell(x)|\le|f_k(x)-f_k(a_1)|+|f_k(a_1)-f_\ell(a_1)|+|f_\ell(a_1)-f_\ell(x)|&lt;3\cdot\frac\epsilon3.</span> 即证<span class="tex-math">\{f_n\}</span>逐点收敛。</p>
</dd>
<dt><span>问题五</span></dt>
<dd>
<p>（12分）设<span class="tex-math">f</span>是<span class="tex-math">\mathbb R</span>上的<span class="tex-math">2\pi</span>周期函数且在任何紧致区间上黎曼可积。</p>
<p><strong>5A</strong>证明必定存在<span class="tex-math">x_0\in\mathbb R</span>使得<span class="tex-math">\lim_{N\to\infty}\sigma_Nf(x_0)=f(x_0)</span>，其中 <span class="tex-math tex-display">\sigma_Nf(x)=\frac1{2\pi}\int_{-\pi}^{\pi}f(x-y)K_N(y)\,\mathrm{d}y,\qquad K_N(x)=\frac1{N+1}\left(\frac{\sin\frac{(N+1)y}{2}}{\sin\frac y2}\right)^2.</span> （<span class="tex-math">K_N</span> 定义式中左右两边的自变量原文如此。）</p>
<p><strong>5B</strong>证明在区间<span class="tex-math">[-\pi,\pi]</span>上满足上述性质的点<span class="tex-math">x_0</span>的全体构成一个不可数集合。</p>
<p><strong>【解答】</strong> 5A为9分，给分为0–9分共10档。5B为3分，给分为0–3分共4档。</p>
<p><strong>5A</strong> 分两步证明命题。</p>
<p><em>Step 1.</em> 若<span class="tex-math">f</span>在<span class="tex-math">x_0</span>连续，那么必定成立<span class="tex-math">\lim_{N\to\infty}\sigma_Nf(x_0)=f(x_0)</span>。（6分）这是一道作业题，过程略。</p>
<p><em>Step 2.</em> <span class="tex-math">f</span>一定有连续点。（3分）事实上，只需证明<span class="tex-math">f|_{[-\pi,\pi]}</span>在区间内部<span class="tex-math">(-\pi,\pi)</span>一定有连续点。由于<span class="tex-math">f</span>在该区间上黎曼可积，由第六章的定理知：任给<span class="tex-math">\epsilon&gt;0</span>，存在开区间列<span class="tex-math">I_n</span>，使得<span class="tex-math">f</span>在<span class="tex-math">[-\pi,\pi]</span>上的不连续点集合可以包含于并集<span class="tex-math">\bigcup_nI_n</span>，并且<span class="tex-math">\sum_n|I_n|&lt;\epsilon</span>。若<span class="tex-math">f</span>在<span class="tex-math">(\pi,\pi)</span>（原文如此，应为<span class="tex-math">(-\pi,\pi)</span>）上任意点都不连续，那么任给<span class="tex-math">1&gt;\epsilon&gt;0</span>，存在开区间列<span class="tex-math">I_n</span>，<span class="tex-math">[-\pi,\pi]\subset\bigcup_nI_n</span>，并且<span class="tex-math">\sum_n|I_n|&lt;\epsilon</span>。由于<span class="tex-math">[-\pi,\pi]</span>紧致，所以它包含于有限个长度之和小于1的开区间，矛盾！</p>
<p><strong>5B</strong> <span class="tex-math">f</span>在<span class="tex-math">(-\pi,\pi)</span>上的连续点集合不可数。若不然，任给<span class="tex-math">\epsilon&gt;0</span>，可数集合会包含于一列长度和小于<span class="tex-math">\epsilon</span>的开区间之并，再由Step 2的推理即得证。（3分）</p>
<p><strong>补充（Step 1 的过程，原参考答案从略）</strong>：<span class="tex-math">K_N(y)=(N+1)^{-1}\bigl|\sum_{k=0}^Ne^{iky}\bigr|^2\ge0</span>，展开后积分知<span class="tex-math">\int_{-\pi}^{\pi}K_N=2\pi</span>。给定<span class="tex-math">\varepsilon&gt;0</span>，取<span class="tex-math">0&lt;\delta&lt;\pi</span>使<span class="tex-math">|y|&lt;\delta</span>时<span class="tex-math">|f(x_0-y)-f(x_0)|&lt;\varepsilon</span>。函数有界，设<span class="tex-math">M=\sup|f|</span>。将卷积分割为近段与远段，近段差的贡献至多<span class="tex-math">\varepsilon</span>；远段因<span class="tex-math">K_N\le[(N+1)\sin^2(\delta/2)]^{-1}</span>，贡献至多<span class="tex-math">2M/[(N+1)\sin^2(\delta/2)]\to0</span>。</p>
</dd>
<dt><span>问题六</span></dt>
<dd>
<p>（8分）将<span class="tex-math">n</span>阶实方阵全体构成的线性空间<span class="tex-math">\mathrm{Mat}_n</span>等同于欧氏空间<span class="tex-math">\mathbb R^{n^2}</span>。证明：存在<span class="tex-math">\mathrm{Mat}_n</span>的包含<span class="tex-math">n</span>阶单位矩阵<span class="tex-math">I_n</span>的开集<span class="tex-math">U</span>与<span class="tex-math">V</span>，对于<span class="tex-math">V</span>中的任意矩阵<span class="tex-math">A</span>，在<span class="tex-math">U</span>中存在唯一的矩阵<span class="tex-math">X</span>，使得 <span class="tex-math tex-display">X^{2018}-X^{2017}+X=A.</span></p>
<p><strong>【解答】</strong> 分为0–8分共9档。定义映射<span class="tex-math">f:\mathrm{Mat}_n\to\mathrm{Mat}_n</span>为<span class="tex-math">f(X)=X^{2018}-X^{2017}+X</span>。将<span class="tex-math">\mathrm{Mat}_n</span>与<span class="tex-math">\mathbb R^{n\times n}</span>等同起来，那么<span class="tex-math">f(X)</span>的每个分量都为<span class="tex-math">X</span>的分量们的多项式函数，从而<span class="tex-math">f\in C^1</span>。（2分）由于 <span class="tex-math tex-display">f(I_n+B)-f(I_n)=(I_n+B)^{2018}-(I_n+B)^{2017}+(I_n+B)-I_n=2B+r(B),\qquad\lim_{|B|\to0}\frac{|r(B)|}{|B|}=0,</span> 所以<span class="tex-math">df_{I_n}(B)=2B</span>，从而<span class="tex-math">df_{I_n}</span>可逆。（4分）利用逆映射定理得证。（2分）</p>
</dd>
<dt><span>问题七</span></dt>
<dd>
<p>（20分）称函数<span class="tex-math">f:\mathbb R^d\to\mathbb R</span>为<em>径向函数</em>，是指：对于任意的<span class="tex-math">x,y\in\mathbb R^d</span>，只要<span class="tex-math">|x|=|y|</span>，就有<span class="tex-math">f(x)=f(y)</span>，这里<span class="tex-math">|\cdot|</span>是<span class="tex-math">\mathbb R^d</span>上的欧氏范数。称函数<span class="tex-math">f:\mathbb R^d\to\mathbb R</span><em>适当衰减</em>，是指<span class="tex-math">f</span>连续并且存在<span class="tex-math">C&gt;0</span>，对于任意<span class="tex-math">x\in\mathbb R^d</span>成立<span class="tex-math">|f(x)|\le\frac{C}{1+|x|^{n+1}}</span>（指数原文如此）。</p>
<p><strong>7A</strong>设函数<span class="tex-math">f:\mathbb R^d\to\mathbb R</span>适当衰减。证明 <span class="tex-math tex-display">f^\sharp(\xi):=\int_{\mathbb R^d}f(x)\cos(x\cdot\xi)\,\mathrm{d}x,\qquad\xi\in\mathbb R^d,</span> 为在<span class="tex-math">\mathbb R^d</span>上处处有定义的一致连续函数，这里<span class="tex-math">x\cdot\xi</span>为<span class="tex-math">\mathbb R^d</span>上向量<span class="tex-math">x</span>与<span class="tex-math">\xi</span>的欧氏内积。</p>
<p><strong>7B</strong>设<span class="tex-math">f:\mathbb R^d\to\mathbb R</span>为适当衰减的径向函数。证明<span class="tex-math">f^\sharp:\mathbb R^d\to\mathbb R</span>是径向函数。</p>
<p><strong>【解答】</strong> 每问10分，分为0–10分共11档。</p>
<p><strong>7A</strong> <span class="tex-math">f^\sharp</span>的良定性是一道习题。（4分）</p>
<p><strong>补充（良定性，原参考答案从略）</strong>：<span class="tex-math">f</span>乘余弦在有界球上连续；在<span class="tex-math">|x|\ge1</span>时其绝对值不超过<span class="tex-math">C|x|^{-d-1}</span>，极坐标积分的尾部由<span class="tex-math">C|S^{d-1}|\int_1^\infty r^{-2}\,\mathrm{d}r&lt;\infty</span>控制。故对每个<span class="tex-math">\xi</span>积分绝对收敛，<span class="tex-math">f^\sharp</span>定义良好。</p>
<p>下证它一致连续。任给<span class="tex-math">\epsilon&gt;0</span>，取<span class="tex-math">N</span>充分大使得<span class="tex-math">\int_{|x|&gt;N}|f(x)|\,\mathrm{d}x&lt;\frac\epsilon2</span>（原文如此；为使下式第一项不超过<span class="tex-math">\frac\epsilon2</span>，此处应取<span class="tex-math">\frac\epsilon4</span>）。（2分）任意取定<span class="tex-math">\xi,\eta,x\in\mathbb R^d</span>，定义区间<span class="tex-math">[0,1]</span>上的函数<span class="tex-math">\phi(t):=\cos\bigl((t\eta+(1-t)\xi)\cdot x\bigr)</span>。由微分中值定理，链式法则以及Cauchy-Schwarz不等式，存在<span class="tex-math">s\in(0,1)</span>使得 <span class="tex-math tex-display">|\cos\xi\cdot x-\cos\eta\cdot x|=|\phi(0)-\phi(1)|=|\phi'(s)|=\bigl|\sin\bigl((s\eta+(1-s)\xi)\cdot x\bigr)\bigr|\cdot|(\xi-\eta)\cdot x|\le|\xi-\eta|\cdot|x|.</span> （2分）于是，当<span class="tex-math">|\xi-\eta|\ll1</span>时，我们有 <span class="tex-math tex-display">\begin{align*}
|f^\sharp(\xi)-f^\sharp(\eta)|&amp;\le\int_{|x|&gt;N}2|f(x)|\,\mathrm{d}x+\int_{|x|\le N}|\cos(\xi\cdot x)-\cos(\eta\cdot x)|\cdot|f(x)|\,\mathrm{d}x\\
&amp;\le\frac\epsilon2+\int_{|x|\le N}\frac{C|\xi-\eta||x|}{1+|x|^{n+1}}\,\mathrm{d}x\\
&amp;\le\frac\epsilon2+C2^dN^d|\xi-\eta|&lt;\epsilon.\qquad\text{(2 points)}
\end{align*}</span></p>
<p><strong>7B</strong> 设<span class="tex-math">R:\mathbb R^d\to\mathbb R^d</span>为正交变换。对于一个适当衰减函数<span class="tex-math">f:\mathbb R^d\to\mathbb R</span>，记<span class="tex-math">Rf(x):=f(Rx)</span>。那么利用<span class="tex-math">x\cdot\xi=(Rx)\cdot(R\xi)</span>，<span class="tex-math">\det R=\pm1</span>以及积分换元公式，得到<span class="tex-math">(Rf)^\sharp(\xi)=(Rf^\sharp)(\xi)</span>。（6分）当<span class="tex-math">f</span>还是径向函数时，对于任意的正交变换<span class="tex-math">R</span>，成立<span class="tex-math">Rf=f</span>，由前面的关系式得<span class="tex-math">f^\sharp=Rf^\sharp</span>。（2分）任给两个长度相同的向量<span class="tex-math">\xi,\eta\in\mathbb R^d</span>，由线性代数，存在正交变换<span class="tex-math">R</span>将<span class="tex-math">\xi</span>映到<span class="tex-math">\eta</span>，因此<span class="tex-math">f^\sharp</span>亦为径向函数。（2分）</p>
</dd>
<dt><span>问题八</span></dt>
<dd>
<p>（10分）设<span class="tex-math">M</span>是<span class="tex-math">\mathbb R^3</span>中二维<span class="tex-math">C^1</span>紧致曲面。证明：对于<span class="tex-math">\mathbb R^3</span>中的任意平面<span class="tex-math">V</span>，至少存在<span class="tex-math">M</span>上两点的切平面分别与<span class="tex-math">V</span>平行或者重合。</p>
<p><strong>【解答】</strong> 取平面<span class="tex-math">V\subset\mathbb R^3</span>的单位法向量<span class="tex-math">\xi</span>。我们断言：<span class="tex-math">\mathbb R^3</span>上<span class="tex-math">C^1</span>函数<span class="tex-math">f(x)=x\cdot\xi</span>在紧致<span class="tex-math">C^1</span>曲面<span class="tex-math">M</span>上一定不取常值。用反证法。假设<span class="tex-math">M</span>含于某个平面<span class="tex-math">H=\{x\in\mathbb R^3:x\cdot\xi=\mathrm{const}\}</span>，那么<span class="tex-math">M\subset H</span>。因为<span class="tex-math">M</span>是二维曲面，任给<span class="tex-math">p\in M</span>，存在<span class="tex-math">H</span>中包含<span class="tex-math">p</span>的<span class="tex-math">U</span>，使得<span class="tex-math">U\cap M</span>为一个<span class="tex-math">H</span>的开集，通过适当缩小开集<span class="tex-math">U</span>使得<span class="tex-math">p\in U\subset M</span>。于是<span class="tex-math">M</span>为<span class="tex-math">H</span>的开集。另一方面，由于<span class="tex-math">M</span>为<span class="tex-math">\mathbb R^3</span>的闭子集，从而<span class="tex-math">M=M\cap H</span>为<span class="tex-math">H</span>的闭集。由于<span class="tex-math">H</span>连通，<span class="tex-math">M=H</span>。这与<span class="tex-math">M</span>紧致矛盾。（4分）</p>
<p>由于<span class="tex-math">f</span>在紧致曲面<span class="tex-math">M</span>不取常值，从而<span class="tex-math">f</span>在<span class="tex-math">M</span>上不同的两点<span class="tex-math">p,q</span>分别取到最大值与最小值。（2分）</p>
<p>于是通过Lagrange乘数法论证，<span class="tex-math">\xi</span>同时是曲面<span class="tex-math">M</span>上<span class="tex-math">p,q</span>处<span class="tex-math">M</span>的法向量。（4分）</p>
</dd>
</dl>
</div>
