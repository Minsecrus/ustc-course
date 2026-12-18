---
title: "2020 年秋季学期数学分析 B3 期末试卷（回忆版）及参考解答"
---

# 2020 年秋季学期数学分析 B3 期末试卷（回忆版）及参考解答

<div class="exam-links">

阅读：[试题](/math/mathematical-analysis-b3/2020-fall-final) / [答案](/math/mathematical-analysis-b3/2020-fall-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/pdf/2020-fall-final-with-answers.pdf) · [⬇️ 下载 PDF（97 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/math/mathematical-analysis-b3/pdf/2020-fall-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/math/mathematical-analysis-b3/raw/2020-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<p>授课教师：陈卿、张永兵；回忆整理：李轩宇。题目可能有部分地方记忆有出入；判断题与填空题的具体题目未能回忆。</p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>判断题（16分）关于<span class="tex-math">\mathbb R^2</span>的拓扑性质和可积性的一些结论，相关结论大都在书上课后题中。（具体题目缺失）</p>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>填空题（24分）（具体题目缺失）</p>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>（10分）令 <span class="tex-math tex-display">T(\alpha_1,\alpha_2)=\frac{5}{a\cos\alpha_1}+\frac{7}{b\cos\alpha_2},\qquad\alpha_1,\alpha_2\in\left(0,\frac\pi2\right),</span> 约束条件<span class="tex-math">5\tan\alpha_1+7\tan\alpha_2=1</span>。</p>
<p>（1）求约束条件下<span class="tex-math">T</span>极值点满足的另一条件；</p>
<p>（2）利用Hesse矩阵判断上述极值点是极大值点还是极小值点。</p>
<p><strong>【解答】</strong> （补充解答，回忆稿无答案）式子要求<span class="tex-math">a,b\ne0</span>。取<span class="tex-math">u=\tan\alpha_1</span>，<span class="tex-math">v=\tan\alpha_2</span>，则<span class="tex-math">u,v&gt;0</span>，<span class="tex-math">5u+7v=1</span>， <span class="tex-math tex-display">T=\frac5a\sqrt{1+u^2}+\frac7b\sqrt{1+v^2}.</span> （1）沿直线令<span class="tex-math">v=(1-5u)/7</span>，<span class="tex-math">0&lt;u&lt;1/5</span>。驻点须满足 <span class="tex-math tex-display">\frac{u}{a\sqrt{1+u^2}}=\frac{v}{b\sqrt{1+v^2}},\quad\text{即}\quad\frac{\sin\alpha_1}{a}=\frac{\sin\alpha_2}{b}.</span> （2）<span class="tex-math">T</span>关于<span class="tex-math">(u,v)</span>的Hesse矩阵为对角矩阵，对角元为<span class="tex-math">5/[a(1+u^2)^{3/2}]</span>与<span class="tex-math">7/[b(1+v^2)^{3/2}]</span>。若<span class="tex-math">a,b&gt;0</span>，其在约束切向<span class="tex-math">(1,-5/7)</span>上正定，沿约束的一阶导数在两端分别为负、正，故有唯一内点全局极小值。若<span class="tex-math">a,b&lt;0</span>，符号全部相反，得唯一内点全局极大值。若<span class="tex-math">ab&lt;0</span>，驻点等式两侧异号，开线段上没有极值点。</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>（9分）设<span class="tex-math">D=[0,1]\times[0,1]</span>，<span class="tex-math">D</span>上连续函数列<span class="tex-math">\{f_n\}</span>关于<span class="tex-math">n</span>单调递减趋于0，求证 <span class="tex-math tex-display">\lim_{n\to\infty}\int_Df_n\,\mathrm{d}\sigma=0.</span></p>
<p><strong>【解答】</strong> （补充解答）由单调递减趋于零，知<span class="tex-math">f_n(P)\ge0</span>。给定<span class="tex-math">\varepsilon&gt;0</span>，令<span class="tex-math">U_n=\{P\in D:f_n(P)&lt;\varepsilon\}</span>，则<span class="tex-math">U_n</span>在<span class="tex-math">D</span>中相对开，随<span class="tex-math">n</span>递增，且覆盖紧集<span class="tex-math">D</span>。取有限子覆盖并记最大指标为<span class="tex-math">N</span>，即得<span class="tex-math">U_N=D</span>。所以<span class="tex-math">n\ge N</span>时，<span class="tex-math">0\le f_n(P)&lt;\varepsilon</span>对所有<span class="tex-math">P\in D</span>成立。从而 <span class="tex-math tex-display">0\le\int_Df_n\,\mathrm{d}\sigma\le\varepsilon|D|=\varepsilon.</span> 由<span class="tex-math">\varepsilon</span>任意，所求极限为零。</p>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>（15分）令<span class="tex-math">\gamma(t)=x_0+tv</span>，<span class="tex-math">x_0,v\in\mathbb R^3</span>为固定向量，<span class="tex-math">|v|=1</span>。令 <span class="tex-math tex-display">F(x,t)=|x-\gamma(t)|-t,\qquad t\ge0.</span> 证明：</p>
<p>（1）对固定的<span class="tex-math">x\in\mathbb R^3</span>，<span class="tex-math">F(x,t)</span>关于<span class="tex-math">t</span>单调递减；</p>
<p>（2）<span class="tex-math">\lim\limits_{t\to\infty}F(x,t)</span>存在；</p>
<p>（3）令<span class="tex-math">g_\gamma(x)=\lim\limits_{t\to\infty}F(x,t)</span>，证明<span class="tex-math">g_\gamma(t)</span>（原文如此，应为<span class="tex-math">g_\gamma(x)</span>）一致连续。</p>
<p><strong>【解答】</strong> （补充解答）令<span class="tex-math">w=x-x_0</span>。</p>
<p>（1）对<span class="tex-math">t_2\ge t_1</span>，三角不等式给出<span class="tex-math">|w-t_2v|\le|w-t_1v|+(t_2-t_1)</span>，故<span class="tex-math">F</span>单调不增（这里允许相等）。</p>
<p>（2）反三角不等式给出<span class="tex-math">F(x,t)\ge-|w|</span>，故有限极限存在。进一步，对<span class="tex-math">t&gt;0</span>有 <span class="tex-math tex-display">|w-tv|-t=\frac{|w|^2/t-2w\cdot v}{|w/t-v|+1}\longrightarrow-w\cdot v.</span></p>
<p>（3）因此<span class="tex-math">g_\gamma(x)=-(x-x_0)\cdot v</span>，它满足<span class="tex-math">|g_\gamma(x)-g_\gamma(y)|\le|x-y|</span>，故一致连续。</p>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>（15分）设<span class="tex-math">\varphi:\mathbb R^3\to\mathbb R^3</span>满足 <span class="tex-math tex-display">|\varphi(x)-\varphi(y)|\ge\frac12|x-y|,\quad\forall x,y\in\mathbb R^3.</span> 证明：（1）<span class="tex-math">\varphi</span>是单射；（2）<span class="tex-math">d\varphi</span>处处可逆；（3）<span class="tex-math">\varphi</span>是满射。</p>
<p><strong>【解答】</strong> （回忆者提示）六（3）：证明<span class="tex-math">\varphi(\mathbb R^3)</span>是闭集，再利用前面的小问证它是开集。</p>
<p>（补充解答）回忆稿题面未写明<span class="tex-math">\varphi</span>的正则性；第（2）问涉及<span class="tex-math">d\varphi</span>，以下按<span class="tex-math">\varphi</span>为<span class="tex-math">C^1</span>映射理解。</p>
<p>（1）若<span class="tex-math">\varphi(x)=\varphi(y)</span>，则<span class="tex-math">0=|\varphi(x)-\varphi(y)|\ge\frac12|x-y|\ge0</span>，故<span class="tex-math">x=y</span>，所以<span class="tex-math">\varphi</span>单射。</p>
<p>（2）对每个方向<span class="tex-math">h</span>，将距离下界用于<span class="tex-math">x+sh</span>与<span class="tex-math">x</span>，除以<span class="tex-math">|s|</span>再令<span class="tex-math">s\to0</span>，得<span class="tex-math">|d\varphi_x(h)|\ge|h|/2</span>。线性映射<span class="tex-math">d\varphi_x:\mathbb R^3\to\mathbb R^3</span>单射，故可逆。</p>
<p>（3）由逆映射定理，<span class="tex-math">\varphi</span>的像是开集。若<span class="tex-math">\varphi(x_j)\to y</span>，则<span class="tex-math">|x_j-x_k|\le2|\varphi(x_j)-\varphi(x_k)|</span>，所以<span class="tex-math">\{x_j\}</span>为Cauchy列，<span class="tex-math">x_j\to x\in\mathbb R^3</span>。连续性给出<span class="tex-math">y=\varphi(x)</span>，像因而闭。<span class="tex-math">\mathbb R^3</span>连通，非空且既开又闭的像为全空间。</p>
<p>注：若不补正则性，结论（3）可以不成立。例如令<span class="tex-math">h(s)=s</span>（<span class="tex-math">s&lt;0</span>），<span class="tex-math">h(s)=s+1</span>（<span class="tex-math">s\ge0</span>），取<span class="tex-math">\varphi(x)=(h(x_1),x_2,x_3)</span>。该映射满足距离下界，但在<span class="tex-math">x_1=0</span>不连续，且像遗漏<span class="tex-math">[0,1)\times\mathbb R^2</span>。</p>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>（16分）始（原文如此，应为“设”）<span class="tex-math">\mathbb M(3)</span>为9维实线性空间，令<span class="tex-math">M=\{A\in\mathbb M(3)\mid AA^T=I_3\}</span>。</p>
<p>（1）证明存在<span class="tex-math">I_3</span>一个邻域<span class="tex-math">V</span>，<span class="tex-math">M\cap V</span>为<span class="tex-math">\mathbb M(3)</span>中3维曲面；</p>
<p>（2）<span class="tex-math">M\cap V</span>可以表示为<span class="tex-math">A=(a_{ij})</span>中哪三个变量的图？（选择题，选项未回忆）</p>
<p>（3）证明<span class="tex-math">M</span>为<span class="tex-math">\mathbb M(3)</span>中3维曲面；</p>
<p>（4）判断：<span class="tex-math">M</span>是否紧致？是否道路联通？</p>
<p>前三小问需要过程，最后一问不用。</p>
<p><strong>【解答】</strong> （补充解答）</p>
<p>（1）令<span class="tex-math">\operatorname{Sym}(3)</span>为六维实对称矩阵空间，定义光滑映射 <span class="tex-math tex-display">\Phi:\mathbb M(3)\longrightarrow\operatorname{Sym}(3),\qquad\Phi(A)=AA^{\mathsf T}-I_3.</span> 有<span class="tex-math">M=\Phi^{-1}(0)</span>，且<span class="tex-math">D\Phi(I_3)H=H+H^{\mathsf T}</span>。给定任意对称矩阵<span class="tex-math">S</span>，取<span class="tex-math">H=S/2</span>即得<span class="tex-math">D\Phi(I_3)H=S</span>，故该导数秩为6。由隐函数定理的局部水平集形式，存在<span class="tex-math">I_3</span>的邻域<span class="tex-math">V</span>，使<span class="tex-math">M\cap V</span>是<span class="tex-math">\mathbb R^9</span>中维数<span class="tex-math">9-6=3</span>的光滑曲面。</p>
<p>（2）在<span class="tex-math">I_3</span>附近，<span class="tex-math">M</span>的切空间是<span class="tex-math">T_{I_3}M=\{H:H+H^{\mathsf T}=0\}</span>。将<span class="tex-math">A</span>投影到所选择的三个矩阵元，该投影在<span class="tex-math">I_3</span>处的微分就是提取<span class="tex-math">H</span>的相应分量。反对称矩阵的对角元为零，且<span class="tex-math">h_{ij}=-h_{ji}</span>，所以这三个分量线性独立当且仅当从 <span class="tex-math tex-display">\{a_{12},a_{21}\},\qquad\{a_{13},a_{31}\},\qquad\{a_{23},a_{32}\}</span> 中各取一项。对这<span class="tex-math">2^3=8</span>种选择，逆映射定理保证所取三元是局部坐标，其余六元是它们的<span class="tex-math">C^1</span>函数；反过来，若是<span class="tex-math">C^1</span>图，坐标投影的微分必可逆，故没有其他选择。回忆稿未列选项，无法指定原选项编号。</p>
<p>（3）仍令<span class="tex-math">\Phi(A)=AA^{\mathsf T}-I_3</span>。对<span class="tex-math">A\in M</span>，<span class="tex-math">D\Phi(A)H=HA^{\mathsf T}+AH^{\mathsf T}</span>。给定任意<span class="tex-math">S=S^{\mathsf T}</span>，取<span class="tex-math">H=SA/2</span>，利用<span class="tex-math">A^{\mathsf T}A=AA^{\mathsf T}=I_3</span>，得 <span class="tex-math tex-display">HA^{\mathsf T}=S/2,\qquad AH^{\mathsf T}=AA^{\mathsf T}S^{\mathsf T}/2=S/2.</span> 所以<span class="tex-math">D\Phi(A)</span>满射，<span class="tex-math">0</span>是正则值。由正则值定理，<span class="tex-math">M</span>为<span class="tex-math">\mathbb R^9</span>中的三维光滑曲面。</p>
<p>（4）<span class="tex-math">M</span>紧致，但不道路连通。理由：<span class="tex-math">M</span>是连续映射<span class="tex-math">A\mapsto AA^{\mathsf T}-I_3</span>的零点集，因而闭；正交矩阵每个元素绝对值至多为1，故有界，所以紧致。若在<span class="tex-math">M</span>内存在连接<span class="tex-math">I_3</span>与<span class="tex-math">\operatorname{diag}(1,1,-1)</span>的道路，则其行列式是从1到<span class="tex-math">-1</span>的连续函数，但在<span class="tex-math">M</span>上只能取<span class="tex-math">\pm1</span>，与介值定理矛盾。</p>
</dd>
</dl>
</div>
