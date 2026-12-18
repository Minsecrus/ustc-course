---
title: "2018 年秋季学期数学分析 B3 期中试卷及参考解答"
---

# 2018 年秋季学期数学分析 B3 期中试卷及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2018-fall-midterm) / [答案](/math/mathematical-analysis-b3/2018-fall-midterm-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-midterm-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-midterm-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2018-fall-midterm/2018-fall-midterm.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2018-fall-midterm.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>除第一题之外，所有题目的解答要求具备详细的论理过程。</strong></p>
<dl class="exam-list">
<dt><span>问题一</span></dt>
<dd>
<p>（20分）用<span class="tex-math">\epsilon-N</span>或者<span class="tex-math">\epsilon-\delta</span>语言重新叙述如下命题。</p>
<p><strong>1a.</strong> 实数列<span class="tex-math">\{x_n\}</span>收敛于实数<span class="tex-math">x</span>。</p>
<p><strong>【解答】</strong> <strong>1a.</strong>（补充解答，原参考解答未给出） <span class="tex-math tex-display">\forall\varepsilon&gt;0,\ \exists N\in\mathbb N,\ \forall n\ge N:\qquad|x_n-x|&lt;\varepsilon.</span></p>
<p><strong>1b.</strong> 定义于<span class="tex-math">D\subset\mathbb R</span>上的实值函数列<span class="tex-math">\{f_n\}</span>不一致收敛。</p>
<p><strong>【解答】</strong> <strong>1B.</strong> 存在<span class="tex-math">\epsilon_0&gt;0</span>，存在两列严格单调增的正整数<span class="tex-math">\{n_k\}</span>与<span class="tex-math">\{m_k\}</span>，存在属于<span class="tex-math">D</span>的点列<span class="tex-math">\{x_k\}</span>，s.t. <span class="tex-math tex-display">|f_{n_k}(x_k)-f_{m_k}(x_k)|\ge\epsilon_0.</span></p>
</dd>
<dt><span>问题二</span></dt>
<dd>
<p>（10分）设<span class="tex-math">\{x_n\}</span>为有界实数列，并且它的任意子列都不是常数数列。设<span class="tex-math">A</span>为它的附属集合。证明：集合<span class="tex-math">A</span>的聚点集合等于数列<span class="tex-math">\{x_n\}</span>的极限点集合。</p>
<p><strong>【解答】</strong> 由定义，<span class="tex-math">A</span>的聚点一定是<span class="tex-math">\{x_n\}</span>的极限点。任给<span class="tex-math">\{x_n\}</span>的极限点<span class="tex-math">x</span>，存在子列<span class="tex-math">\{x_{n_k}\}</span>收敛于<span class="tex-math">x</span>。由条件，该子列中等于<span class="tex-math">x</span>的项为有限项，从而存在<span class="tex-math">A</span>中一列每项都不等于<span class="tex-math">x</span>，且收敛于<span class="tex-math">x</span>的点列，i.e. <span class="tex-math">x</span>是<span class="tex-math">A</span>的聚点。</p>
</dd>
<dt><span>问题三</span></dt>
<dd>
<p>（10分）称一个实数<span class="tex-math">x</span>为<em>代数数</em>，是指<span class="tex-math">x</span>是某个以整数为系数的不恒为零的多项式的根。证明：<span class="tex-math">\mathbb R</span>中的代数数全体构成可数集合。</p>
<p><strong>【解答】</strong> （补充解答，原参考解答未给出）次数不超过<span class="tex-math">d</span>的整系数多项式由系数向量<span class="tex-math">(a_0,\ldots,a_d)\in\mathbb Z^{d+1}</span>唯一确定，故其全体可数。对<span class="tex-math">d=0,1,\ldots</span>取并并去掉零多项式，得到可数集合<span class="tex-math">\mathcal P</span>。每个<span class="tex-math">P\in\mathcal P</span>仅有有限个实根（非零常数没有根），而代数数集恰为 <span class="tex-math tex-display">\mathcal A=\bigcup_{P\in\mathcal P}\{x\in\mathbb R:P(x)=0\}.</span> 它为可数个有限集的并，因而至多可数；又每个整数<span class="tex-math">m</span>是<span class="tex-math">X-m</span>的根，所以<span class="tex-math">\mathbb Z\subset\mathcal A</span>，从而<span class="tex-math">\mathcal A</span>可数无限。</p>
</dd>
<dt><span>问题四</span></dt>
<dd>
<p>（10分）证明无限紧致集合一定有聚点。问同样的结论对无限开集，无限闭集成立吗？说明理由。</p>
<p><strong>【解答】</strong> 任取无限紧致集合<span class="tex-math">A</span>中的一列两两不同的点列<span class="tex-math">\{x_n\}</span>，由紧致性可以不妨设<span class="tex-math">x_n\to x\in A</span>。由定义知<span class="tex-math">x</span>是<span class="tex-math">A</span>的聚点。设<span class="tex-math">B</span>是无限开集，那么由开集结构定理知<span class="tex-math">B</span>至少包含一个非空开区间<span class="tex-math">(a,b)</span>，里面的点都是<span class="tex-math">B</span>的聚点。无限闭集可能没有聚点，比如整数集合。</p>
</dd>
<dt><span>问题五</span></dt>
<dd>
<p>（10分）设<span class="tex-math">f</span>为紧致区间<span class="tex-math">[a,b]</span>上的实值连续函数，并且满足 <span class="tex-math tex-display">\int_a^bf(x)x^k\,\mathrm{d}x=0,\qquad k=0,1,2,\cdots.</span> 证明<span class="tex-math">f</span>恒为零。</p>
<p><strong>【解答】</strong> （补充解答，原参考解答未给出）按通常积分区间约定<span class="tex-math">a&lt;b</span>。由线性性，对每个实多项式<span class="tex-math">p</span>均有<span class="tex-math">\int_a^bfp=0</span>。Weierstrass逼近定理给出多项式列<span class="tex-math">p_m</span>一致收敛于<span class="tex-math">f</span>，故 <span class="tex-math tex-display">0\le\int_a^bf^2=\int_a^bf(f-p_m)\le\|f-p_m\|_\infty\int_a^b|f|\longrightarrow0.</span> 因此<span class="tex-math">\int_a^bf^2=0</span>。若<span class="tex-math">f(x_0)\ne0</span>，连续性给出含<span class="tex-math">x_0</span>的正长度区间，在其上<span class="tex-math">f^2\ge f(x_0)^2/2&gt;0</span>，这与积分为零矛盾。故<span class="tex-math">f\equiv0</span>。</p>
</dd>
<dt><span>问题六</span></dt>
<dd>
<p>（14分）设<span class="tex-math">\{f_n\}</span>为紧致区间<span class="tex-math">[a,b]</span>上的逐点有界的连续函数列，i.e. 对于任意<span class="tex-math">x\in[a,b]</span>，存在正整数<span class="tex-math">N(x)</span>使得对于所有的<span class="tex-math">n</span>都成立<span class="tex-math">|f_n(x)|\le N(x)</span>，再设<span class="tex-math">\{f_n\}</span>在<span class="tex-math">[a,b]</span>上等度一致连续。证明<span class="tex-math">\{f_n\}</span>有一致收敛子列。</p>
<p><strong>【解答】</strong> 逐字逐句地照搬讲义中的证明即可。事实上，逐点有界加上等度一致连续蕴含一致有界。</p>
<p>（补充证明）等度一致连续性给出<span class="tex-math">\delta_0&gt;0</span>，使<span class="tex-math">|x-y|&lt;\delta_0</span>时对每个<span class="tex-math">n</span>均有<span class="tex-math">|f_n(x)-f_n(y)|&lt;1</span>。由紧致性取有限个中心<span class="tex-math">x_1,\ldots,x_r</span>的<span class="tex-math">\delta_0</span>邻域覆盖区间，逐点有界性便给出 <span class="tex-math tex-display">|f_n(x)|\le1+\max_{1\le j\le r}N(x_j)\qquad(n\ge1,\ x\in[a,b]).</span> 取区间内一个可数稠密集<span class="tex-math">S=\{s_j\}</span>。在每个<span class="tex-math">s_j</span>处逐次取收敛子列，再取对角子列<span class="tex-math">g_k=f_{n_k}</span>，使<span class="tex-math">g_k(s_j)</span>对每个固定的<span class="tex-math">j</span>都收敛。给定<span class="tex-math">\varepsilon&gt;0</span>，由等度一致连续性取<span class="tex-math">\delta&gt;0</span>，使距离小于<span class="tex-math">\delta</span>时函数值差小于<span class="tex-math">\varepsilon/3</span>。用<span class="tex-math">S</span>中有限个点<span class="tex-math">s_{j_1},\ldots,s_{j_m}</span>的<span class="tex-math">\delta</span>邻域覆盖区间。它们处的数列均为Cauchy列，故<span class="tex-math">p,q</span>充分大时，这些点上<span class="tex-math">|g_p-g_q|&lt;\varepsilon/3</span>。对任意<span class="tex-math">x</span>选邻近中心<span class="tex-math">s</span>，有 <span class="tex-math tex-display">|g_p(x)-g_q(x)|\le|g_p(x)-g_p(s)|+|g_p(s)-g_q(s)|+|g_q(s)-g_q(x)|&lt;\varepsilon.</span> 所以<span class="tex-math">(g_k)</span>一致Cauchy，从而一致收敛。这就给出了所求子列。</p>
</dd>
<dt><span>问题七</span></dt>
<dd>
<p>（14分）实直线<span class="tex-math">\mathbb R</span>上的黎曼函数<span class="tex-math">S(x)</span>的定义为：</p>
<p>当<span class="tex-math">x</span>为无理数时，<span class="tex-math">S(x):=0</span>；当<span class="tex-math">x=0</span>时，<span class="tex-math">S(x):=1</span>；</p>
<p>当<span class="tex-math">x</span>为非零有理数且写成<span class="tex-math">x=\frac pq</span>（其中<span class="tex-math">p</span>为整数，<span class="tex-math">q</span>为与<span class="tex-math">p</span>互素的正整数），<span class="tex-math">S(x):=\frac1q</span>。</p>
<p>证明：对于任意<span class="tex-math">x\in\mathbb R</span>，黎曼函数<span class="tex-math">S</span>在<span class="tex-math">x</span>处的极限等于0。</p>
<p><strong>【解答】</strong> 任取实数<span class="tex-math">x</span>，任取正整数<span class="tex-math">n</span>。观察到<span class="tex-math">x</span>到<span class="tex-math">\mathbb R</span>的不包含<span class="tex-math">x</span>的闭子集 <span class="tex-math tex-display">A:=\{k/m:k\in\mathbb Z,\quad1\le m\le n\}-\{x\}</span> 的距离<span class="tex-math">\inf_{y\in A}|x-y|</span>大于零，记作<span class="tex-math">d=d_{x,n}</span>。任取小于<span class="tex-math">d</span>的正数<span class="tex-math">\delta</span>，任取开区间<span class="tex-math">(x-\delta,x+\delta)</span>中不等于<span class="tex-math">x</span>的数<span class="tex-math">y</span>，要么<span class="tex-math">y</span>为无理数则<span class="tex-math">f(y)=0</span>，要么<span class="tex-math">y</span>为有理数，则由<span class="tex-math">\delta</span>的取法与<span class="tex-math">f</span>的定义知<span class="tex-math">|f(y)|\le\frac1{n+1}&lt;\frac1n</span>。于是总成立<span class="tex-math">|f(y)|&lt;\frac1n</span>。得证。（解答中的<span class="tex-math">f</span>即题中的黎曼函数<span class="tex-math">S</span>，原文如此。）</p>
</dd>
<dt><span>问题八</span></dt>
<dd>
<p>（12分）设<span class="tex-math">f</span>为<span class="tex-math">(0,\infty)</span>上的连续函数，并且对于任意<span class="tex-math">x&gt;0</span>都有<span class="tex-math">\lim_{n\to\infty}f(nx)=0</span>，此处<span class="tex-math">n</span>为正整数。证明 <span class="tex-math tex-display">\lim_{x\to\infty}f(x)=0.</span></p>
<p><strong>【解答】</strong> 设<span class="tex-math">[a,b]</span>为有限闭区间，设<span class="tex-math">\alpha&gt;0</span>，那么将<span class="tex-math">[\alpha a,\alpha b]</span>记作<span class="tex-math">\alpha[a,b]</span>。假设存在<span class="tex-math">\epsilon_0&gt;0</span>与发散到<span class="tex-math">\infty</span>的正数列<span class="tex-math">\{x_n\}</span>使得对所有的<span class="tex-math">n</span>成立<span class="tex-math">f(x_n)&gt;2\epsilon_0</span>。那么由<span class="tex-math">f</span>连续，存在<span class="tex-math">0&lt;\delta_1&lt;x_1</span>使得<span class="tex-math">f</span>在闭区间<span class="tex-math">I_1:=[x_1-\delta_1,x_1+\delta_1]</span>上的取值都大于<span class="tex-math">\epsilon_0</span>。存在<span class="tex-math">N_1</span>，对于任意<span class="tex-math">n\ge N_1</span>都有 <span class="tex-math tex-display">(1+n)(x_1-\delta_1)&lt;n(x_1+\delta_1).</span> 于是成立 <span class="tex-math tex-display">\bigcup_{k=N_1+1}^{\infty}\operatorname{Int}(kI_1)=\bigl((N_1+1)(x_1-\delta_1),\infty\bigr).</span> 由于<span class="tex-math">x_n\to\infty</span>，当<span class="tex-math">n</span>充分大时，<span class="tex-math">x_n</span>属于<span class="tex-math">\bigl((N_1+1)(x_1-\delta_1),+\infty\bigr)</span>。不妨设为<span class="tex-math">x_2</span>属于<span class="tex-math">\bigl((N_1+1)(x_1-\delta_1),+\infty\bigr)</span>，从而存在<span class="tex-math">N_2&gt;N_1</span>使得<span class="tex-math">x_2\in\operatorname{Int}(N_2I_1)</span>。由<span class="tex-math">f</span>连续，存在<span class="tex-math">0&lt;\delta_2&lt;x_2</span>使得<span class="tex-math">f</span>在<span class="tex-math">[x_2-\delta_2,x_2+\delta_2]</span>上的取值都大于<span class="tex-math">\epsilon_0</span>，并且 <span class="tex-math tex-display">I_2:=\frac1{N_2}[x_2-\delta_2,x_2+\delta_2]\subset I_1.</span> 存在<span class="tex-math">k_2&gt;N_2</span>使得<span class="tex-math">x_3,x_4,\ldots</span>中充分往后的项都属于 <span class="tex-math tex-display">\bigcup_{k=k_2}^{\infty}\operatorname{Int}(kI_2)=\bigl(k_2(x_2-\delta_2),\infty\bigr).</span> （原文如此；按<span class="tex-math">I_2</span>的定义，右端应为<span class="tex-math">\bigl(\frac{k_2(x_2-\delta_2)}{N_2},\infty\bigr)</span>。）不妨设为<span class="tex-math">x_3\in\operatorname{Int}(N_3I_2)</span>，其中<span class="tex-math">N_3</span>为某个大于等于<span class="tex-math">k_2</span>的整数。于是存在<span class="tex-math">0&lt;\delta_3&lt;x_3</span>使得<span class="tex-math">f</span>在<span class="tex-math">[x_3-\delta_3,x_3+\delta_3]</span>上的取值大于<span class="tex-math">\epsilon_0</span>，并且 <span class="tex-math tex-display">I_3:=\frac1{N_3}[x_3-\delta_3,x_3+\delta_3]\subset I_2.</span> 一直延续下去。我们得到闭（紧致）区间套<span class="tex-math">I_1\supset I_2\supset I_3\cdots</span>，并且对于任意<span class="tex-math">k\ge2</span>与任意<span class="tex-math">x\in I_k</span>，都有<span class="tex-math">|f(N_kx)|&gt;\epsilon_0</span>。由闭区间套定理，存在<span class="tex-math">0&lt;z\in\bigcap_{k=2}^{\infty}I_k</span>，故对所有<span class="tex-math">k\ge2</span>都有<span class="tex-math">|f(N_kz)|&gt;\epsilon_0</span>，这与<span class="tex-math">\lim_{n\to\infty}f(nz)=0</span>矛盾。</p>
</dd>
</dl>
</div>
