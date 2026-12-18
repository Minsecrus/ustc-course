---
title: "2018 年秋季学期数学分析 B3 期末试卷（B 卷）参考解答"
---

# 2018 年秋季学期数学分析 B3 期末试卷（B 卷）参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2018-fall-final-b) / **答案** / [试题+答案](/math/mathematical-analysis-b3/2018-fall-final-b-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-b-answers.pdf) · [⬇️ 下载 PDF（99 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2018-fall-final-b-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2018-fall-final-b/2018-fall-final-b.tex) · [🗂️ 原合集（第 5-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/mathematical-analysis-b3-2018-fall-final-ab.pdf)

</div>

<div class="exam-body" v-pre>
<p><strong>除第一题之外，所有题目的解答要求具备详细的论理过程。</strong></p>
<dl class="exam-list">
<dt><span>问题一</span></dt>
<dd>
<p><strong>1a.</strong> 对任意<span class="tex-math">\varepsilon&gt;0</span>，存在<span class="tex-math">\delta&gt;0</span>，使对一切<span class="tex-math">x\in D</span>，有 <span class="tex-math tex-display">|x-x_0|&lt;\delta\quad\Longrightarrow\quad|f(x)-f(x_0)|&lt;\varepsilon.</span></p>
<p><strong>1b.</strong> 存在<span class="tex-math">f:[0,1]\to\mathbb R</span>，使 <span class="tex-math tex-display">\forall\varepsilon&gt;0\ \exists N\in\mathbb N\ \forall n\ge N\ \forall x\in[0,1],\quad|f_n(x)-f(x)|&lt;\varepsilon.</span> 等价的一致Cauchy条件为：对任意<span class="tex-math">\varepsilon&gt;0</span>，存在<span class="tex-math">N</span>，对所有<span class="tex-math">m,n\ge N</span>和<span class="tex-math">x\in[0,1]</span>，均有<span class="tex-math">|f_m(x)-f_n(x)|&lt;\varepsilon</span>。等价性由<span class="tex-math">\mathbb R</span>的完备性及令<span class="tex-math">m\to\infty</span>得到（先对<span class="tex-math">\varepsilon/2</span>使用条件）。</p>
</dd>
<dt><span>问题二</span></dt>
<dd>
<p>若<span class="tex-math">K=\varnothing</span>，结论显然。否则对每个<span class="tex-math">x\in K</span>取开球<span class="tex-math">B_x</span>，使<span class="tex-math">B_x\cap K=\{x\}</span>。由紧致性，开覆盖<span class="tex-math">\{B_x:x\in K\}</span>有有限子覆盖<span class="tex-math">B_{x_1},\ldots,B_{x_m}</span>。于是 <span class="tex-math tex-display">K=\bigcup_{j=1}^m(K\cap B_{x_j})=\{x_1,\ldots,x_m\},</span> 故<span class="tex-math">K</span>有限。</p>
</dd>
<dt><span>问题三</span></dt>
<dd>
<p>与这一Fejér核的归一化一致，题给的核对应的周期卷积写成 <span class="tex-math tex-display">\sigma_Nf(x)=\frac1\pi\int_{-\pi}^{\pi}f(x-t)K_N(t)\,\mathrm{d}t.</span> 事实上，取<span class="tex-math">m=N+1</span>，则 <span class="tex-math tex-display">2mK_N(t)=\left|\sum_{k=0}^{m-1}e^{ikt}\right|^2,</span> 在可去点处按连续值理解。对这个有限和利用三角函数的正交性，可得<span class="tex-math">\int_{-\pi}^{\pi}K_N(t)\,\mathrm{d}t=\pi</span>。此外<span class="tex-math">K_N\ge0</span>，且对每个固定的<span class="tex-math">\delta\in(0,\pi)</span>， <span class="tex-math tex-display">\sup_{\delta\le|t|\le\pi}K_N(t)\le\frac{1}{2(N+1)\sin^2(\delta/2)}\longrightarrow0.</span></p>
<p><span class="tex-math">f</span>连续且具有周期<span class="tex-math">2\pi</span>，因而在全实轴上一致连续且有界。任给<span class="tex-math">\varepsilon&gt;0</span>，取<span class="tex-math">\delta\in(0,\pi)</span>，使得对一切<span class="tex-math">x</span>，只要<span class="tex-math">|t|&lt;\delta</span>，就有<span class="tex-math">|f(x-t)-f(x)|&lt;\varepsilon/2</span>。由单位质量及<span class="tex-math">K_N\ge0</span>，对所有<span class="tex-math">x</span>都有 <span class="tex-math tex-display">\begin{align*}
|\sigma_Nf(x)-f(x)|&amp;\le\frac1\pi\int_{-\pi}^{\pi}|f(x-t)-f(x)|K_N(t)\,\mathrm{d}t\\
&amp;\le\frac\varepsilon2+4\|f\|_\infty\sup_{\delta\le|t|\le\pi}K_N(t).
\end{align*}</span> 第二项与<span class="tex-math">x</span>无关且趋于零，故<span class="tex-math">\sigma_Nf</span>在<span class="tex-math">\mathbb R</span>上一致收敛于<span class="tex-math">f</span>。</p>
</dd>
<dt><span>问题四</span></dt>
<dd>
<p><strong>4A.</strong> 记<span class="tex-math">(X,Y,T)=\psi(x,y,t)</span>。可唯一解得 <span class="tex-math tex-display">x=X+x',\quad y=Y+y',\quad t=T+t'-\langle x',Y\rangle+\langle X,y'\rangle.</span> 该逆映射与<span class="tex-math">\psi</span>均为仿射光滑映射。其导数为 <span class="tex-math tex-display">D\psi=\begin{pmatrix}I_n&amp;0&amp;0\\0&amp;I_n&amp;0\\-(y')^{\mathsf T}&amp;(x')^{\mathsf T}&amp;1\end{pmatrix},\qquad\det D\psi=1.</span> 故<span class="tex-math">\psi</span>是<span class="tex-math">\mathbb R^{2n+1}</span>到自身的<span class="tex-math">C^1</span>参数变换。</p>
<p><strong>4B.</strong> 由上一问，<span class="tex-math">\psi</span>为全局<span class="tex-math">C^1</span>微分同胚，且<span class="tex-math">|\det D\psi|=1</span>。<span class="tex-math">\operatorname{supp}(f\circ\psi)\subset\psi^{-1}(\operatorname{supp}f)</span>，右边是紧集在连续逆映射下的像，故紧。因此两个积分均存在。多元积分换元公式给出 <span class="tex-math tex-display">\int_{\mathbb R^{2n+1}}f(U)\,\mathrm{d}U=\int_{\mathbb R^{2n+1}}f(\psi(V))|\det D\psi(V)|\,\mathrm{d}V=\int_{\mathbb R^{2n+1}}f(\psi(V))\,\mathrm{d}V.</span></p>
</dd>
<dt><span>问题五</span></dt>
<dd>
<p>令<span class="tex-math">a=f'(1)</span>，<span class="tex-math">b=g'(1)</span>。映射<span class="tex-math">F</span>为<span class="tex-math">C^1</span>，且由<span class="tex-math">f(1)=g(1)</span>得<span class="tex-math">F(1,1,1)=0</span>。在该点， <span class="tex-math tex-display">\frac{\partial(F_1,F_2)}{\partial(y,z)}=\begin{pmatrix}a-b&amp;-b\\a-b&amp;a\end{pmatrix},\qquad\det=(a-b)(a+b)=a^2-b^2\ne0.</span> 由隐函数定理，存在<span class="tex-math">1</span>的邻域及其上的唯一局部<span class="tex-math">C^1</span>函数<span class="tex-math">y(x),z(x)</span>，满足<span class="tex-math">y(1)=z(1)=1</span>及<span class="tex-math">F\bigl(x,y(x),z(x)\bigr)=0</span>。</p>
</dd>
<dt><span>问题六</span></dt>
<dd>
<p>（第一问）按题目有限区间的通常约定<span class="tex-math">a&lt;b</span>。连续函数在<span class="tex-math">[a,b]</span>上有界可积，故<span class="tex-math">\|f\|_1</span>有限且非负。齐次性由<span class="tex-math">\|\lambda f\|_1=|\lambda|\|f\|_1</span>得到，三角不等式由逐点不等式<span class="tex-math">|f+g|\le|f|+|g|</span>积分得到。若<span class="tex-math">f\not\equiv0</span>，取<span class="tex-math">x_0\in[a,b]</span>使<span class="tex-math">|f(x_0)|&gt;0</span>。连续性保证存在正长度的区间<span class="tex-math">J\subset[a,b]</span>，其上<span class="tex-math">|f(x)|\ge|f(x_0)|/2</span>（若<span class="tex-math">x_0</span>为端点取单侧区间），于是<span class="tex-math">\|f\|_1\ge|J|\,|f(x_0)|/2&gt;0</span>。所以<span class="tex-math">\|f\|_1=0</span>当且仅当<span class="tex-math">f=0</span>，所给函数确为范数。</p>
<p>（第二问）设<span class="tex-math">a&lt;b</span>，令<span class="tex-math">m=(a+b)/2</span>，<span class="tex-math">\delta_n=(b-a)/(4n)</span>。取连续函数 <span class="tex-math tex-display">f_n(x)=\begin{cases}0,&amp;x\le m-\delta_n,\\[2pt]\dfrac{x-m+\delta_n}{2\delta_n},&amp;m-\delta_n&lt;x&lt;m+\delta_n,\\[2pt]1,&amp;x\ge m+\delta_n.\end{cases}</span> 记<span class="tex-math">s(x)=\mathbf 1_{(m,b]}(x)</span>。由于<span class="tex-math">f_n</span>与<span class="tex-math">s</span>的差只可能出现在长度<span class="tex-math">2\delta_n</span>的区间内，且绝对值不超过<span class="tex-math">1</span>， <span class="tex-math tex-display">\int_a^b|f_n-s|\,\mathrm{d}x\le2\delta_n\longrightarrow0.</span> 据三角不等式，<span class="tex-math">(f_n)</span>在积分范数下是Cauchy列。若它在<span class="tex-math">C[a,b]</span>中收敛于某个<span class="tex-math">g</span>，则 <span class="tex-math tex-display">\int_a^b|g-s|\,\mathrm{d}x\le\|g-f_n\|_1+\int_a^b|f_n-s|\,\mathrm{d}x\longrightarrow0.</span> 因<span class="tex-math">g</span>连续，在<span class="tex-math">m</span>左侧每个闭子区间上<span class="tex-math">|g|</span>都是积分为零的连续非负函数，故<span class="tex-math">g=0</span>于<span class="tex-math">[a,m)</span>。同理<span class="tex-math">g=1</span>于<span class="tex-math">(m,b]</span>，与<span class="tex-math">g</span>在<span class="tex-math">m</span>处连续矛盾。因此该空间不完备。</p>
<p>若<span class="tex-math">a=b</span>，则积分恒为零，<span class="tex-math">\|1\|_1=0</span>，此时该表达式本身不构成范数。</p>
</dd>
<dt><span>问题七</span></dt>
<dd>
<p><strong>7A.</strong> 函数<span class="tex-math">\varphi</span>为光滑函数，且 <span class="tex-math tex-display">\nabla\varphi=(2x/a^2,\,2y/b^2,\,2z/b^2).</span> 若梯度为零，则<span class="tex-math">(x,y,z)=(0,0,0)</span>，与<span class="tex-math">\varphi=1</span>矛盾。因此<span class="tex-math">1</span>为正则值；或逐点对某一非零偏导应用隐函数定理，可知<span class="tex-math">E=\varphi^{-1}(1)</span>是<span class="tex-math">\mathbb R^3</span>中的二维<span class="tex-math">C^1</span>曲面。</p>
<p><strong>7B.</strong> <span class="tex-math">E=\varphi^{-1}(\{1\})</span>为闭集。由约束得<span class="tex-math">|x|\le a</span>，<span class="tex-math">|y|,|z|\le b</span>，所以<span class="tex-math">E</span>有界；又<span class="tex-math">(a,0,0)\in E</span>，故其非空。欧氏空间中闭有界集紧致，连续函数<span class="tex-math">f</span>在<span class="tex-math">E</span>上必取得最大值。</p>
<p>在椭球<span class="tex-math">E</span>上，<span class="tex-math">y^2+z^2=b^2(1-x^2/a^2)</span>，故 <span class="tex-math tex-display">f(x,y,z)=b^2+(1-b^2/a^2)x^2\le b^2+(1-b^2/a^2)a^2=a^2.</span> 因<span class="tex-math">a&gt;b&gt;0</span>，取等当且仅当<span class="tex-math">x^2=a^2</span>，这又迫使<span class="tex-math">y=z=0</span>，故最大值<span class="tex-math">a^2</span>恰在<span class="tex-math">(\pm a,0,0)</span>取得。</p>
</dd>
<dt><span>问题八</span></dt>
<dd>
<p><strong>8A.</strong> 记<span class="tex-math">|D|</span>为<span class="tex-math">D</span>的Jordan面积。对任意<span class="tex-math">\varepsilon&gt;0</span>，一致收敛给出<span class="tex-math">N</span>，当<span class="tex-math">m,n\ge N</span>时，<span class="tex-math">\sup_D|f_n-f_m|&lt;\varepsilon/(|D|+1)</span>。于是 <span class="tex-math tex-display">|a_n-a_m|\le\iint_D|f_n-f_m|\le|D|\sup_D|f_n-f_m|&lt;\varepsilon.</span> 故<span class="tex-math">(a_n)</span>为实数Cauchy列，存在有限极限<span class="tex-math">a</span>。</p>
<p><strong>8B.</strong> 取正面积矩形<span class="tex-math">R\supset D</span>，将<span class="tex-math">f_n,f</span>在<span class="tex-math">R\setminus D</span>上延拓为零，分别记为<span class="tex-math">F_n,F</span>。按Jordan区域上黎曼积分的定义，每个<span class="tex-math">F_n</span>在<span class="tex-math">R</span>上可积，且<span class="tex-math">F_n\to F</span>一致。取一项<span class="tex-math">F_N</span>与<span class="tex-math">F</span>的一致距离小于<span class="tex-math">1</span>，便知<span class="tex-math">F</span>有界。</p>
<p>给定<span class="tex-math">\varepsilon&gt;0</span>，选<span class="tex-math">N</span>使<span class="tex-math">\|F-F_N\|_\infty&lt;\varepsilon/(4|R|)</span>，再选矩形分割<span class="tex-math">P</span>使<span class="tex-math">U(F_N,P)-L(F_N,P)&lt;\varepsilon/2</span>。每个小矩形上<span class="tex-math">F</span>的振幅至多为<span class="tex-math">F_N</span>的振幅加<span class="tex-math">2\|F-F_N\|_\infty</span>，故 <span class="tex-math tex-display">U(F,P)-L(F,P)\le U(F_N,P)-L(F_N,P)+2|R|\,\|F-F_N\|_\infty&lt;\varepsilon.</span> 由Darboux判别准则，<span class="tex-math">F</span>可积，亦即<span class="tex-math">f</span>在<span class="tex-math">D</span>上可积。</p>
<p>又 <span class="tex-math tex-display">\left|\iint_Df-\iint_Df_n\right|\le|D|\sup_D|f-f_n|\longrightarrow0.</span> 结合<span class="tex-math">a_n\to a</span>，得到<span class="tex-math">\iint_Df=a</span>。</p>
</dd>
</dl>
</div>
