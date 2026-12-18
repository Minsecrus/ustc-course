---
title: "2021 年秋季学期电子技术基础期末试卷参考解答"
---

# 2021 年秋季学期电子技术基础期末试卷参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2021-fall-final) / **答案** / [试题+答案](/cs/analog-electronics/2021-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2021-fall-final-answers.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2021-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2021-fall-final/2021-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/2021-fall-final.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>（原卷为手写解答，标注“仅供参考”。）中间节点电位记为 <span class="tex-math">U_1</span>（以下方节点为参考点）： <span class="tex-math tex-display">\begin{cases}
2I+3U+U_1=0\\
U_1=U+6\\
I+2=\dfrac{U}{2}
\end{cases}
\quad\Longrightarrow\quad
\begin{cases}
U=-0.4\,\mathrm{V}\\
I=-2.2\,\mathrm{A}
\end{cases}</span></p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p><span class="tex-math tex-display">u_{\mathrm C}(0^+)=u_{\mathrm C}(0^-)=4\,\mathrm{V},\qquad
u_{\mathrm C}(+\infty)=-2\,\mathrm{V},</span> <span class="tex-math tex-display">R_{eq}=2\,\Omega/\!/4\,\Omega=\frac43\,\Omega,\qquad
\tau=R_{eq}C=\frac43\,\mathrm{s},</span> <span class="tex-math tex-display">u_{\mathrm C}(t)=\left(-2+6\mathrm{e}^{-\frac34 t}\right)\mathrm{V},\qquad
i(t)=\left(-0.5-3\mathrm{e}^{-\frac34 t}\right)\mathrm{A}.</span></p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p><span class="tex-math">\dot U_{\mathrm{S1}}=8\,\mathrm{V}</span>，<span class="tex-math">\dot U_{\mathrm{S2}}=3\,\mathrm{V}</span>。戴维南等效（原卷手绘示意图）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><span class="tex-math tex-display">R_{eq}=\left(5+\mathrm j\times4\times0.5\right)/\!/\left(5+\frac{1}{\mathrm j\times4\times\frac18}\right)\Omega=2.9\,\Omega</span> 由叠加定理 <span class="tex-math tex-display">\dot U_{oc}=\dot U_{\mathrm{S1}}\times\frac{5-2\mathrm j}{5+2\mathrm j+5-2\mathrm j}+\dot U_{\mathrm{S2}}\times\frac{5+2\mathrm j}{5+2\mathrm j+5-2\mathrm j}=(5.5-\mathrm j)\,\mathrm V</span> <span class="tex-math tex-display">\dot I=\frac{\dot U_{oc}}{R_{eq}+(4+2\mathrm j)\,\Omega}=0.778\angle{-26.5^\circ}\,\mathrm A,
\qquad
i=0.778\sqrt2\sin(4t-26.5^\circ)\,\mathrm A .</span></p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>两输入端电位均记为 <span class="tex-math">U_x</span>： <span class="tex-math tex-display">\begin{cases}
\dfrac{U_1-U_x}{R_2}=\dfrac{U_x-U_2}{R_1}\\[3mm]
\dfrac{U_o-U_x}{R_2}=\dfrac{U_x-0}{R_1}
\end{cases}
\quad\Longrightarrow\quad
U_x=\frac{R_1U_1+R_2U_2}{R_1+R_2},\qquad
U_o=\frac{R_1U_1+R_2U_2}{R_1}.</span></p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>（1） <span class="tex-math tex-display">U_{\mathrm{BQ}}=0.7\,\mathrm V,\qquad
I_{\mathrm{BQ}}=\frac{12\,\mathrm V-0.7\,\mathrm V}{300\,\mathrm{k}\Omega}=0.0377\,\mathrm{mA},</span> <span class="tex-math tex-display">I_{\mathrm{CQ}}=\beta I_{\mathrm{BQ}}=1.88\,\mathrm{mA},\qquad
U_{\mathrm{CQ}}=12\,\mathrm V-3\,\mathrm{k}\Omega\times1.88\,\mathrm{mA}=6.36\,\mathrm V.</span> （2）截止失真；减小 <span class="tex-math">R_{\mathrm{b1}}</span>。</p>
<p><span class="tex-math tex-display">U_{\mathrm{CC}}=R_{\mathrm{b1}}i_{\mathrm B}+U_{\mathrm{BE}}\ \Longrightarrow\ i_{\mathrm B}=\frac{-U_{\mathrm{BE}}+U_{\mathrm{CC}}}{R_{\mathrm{b1}}}</span> （原卷示意图如下。）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>（1）小信号等效电路：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<p>（2）（3） <span class="tex-math tex-display">R_{\mathrm i}=(R_{\mathrm{g1}}/\!/R_{\mathrm{g2}})+R_{\mathrm{g3}}=2075\,\mathrm{k}\Omega,\qquad
R_{\mathrm o}=R_{\mathrm d}=10\,\mathrm{k}\Omega,</span> <span class="tex-math tex-display">A_v=-\frac{g_{\mathrm m}R_{\mathrm d}}{1+g_{\mathrm m}R_1}=-\frac{10}{3},\qquad
A_{vs}=\frac{R_{\mathrm i}}{R_{\mathrm i}+R_{\mathrm S}}\cdot A_v\approx-\frac{10}{3}.</span> （4）稳定静态工作点。</p>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>（1）<span class="tex-math">Z=AB+BC+AC</span></p>
<p>（2）<span class="tex-math">Z=\big((AB)'(BC)'(AC)'\big)'</span>，图略。</p>
<p>（3） <span class="tex-math tex-display">\begin{aligned}
Y&amp;=A_1'A_0'D_0+A_1'A_0D_1+A_1A_0'D_2+A_1A_0D_3,\\
Z&amp;=A'B'\cdot0+A'B\cdot C+AB'\cdot C+AB\cdot1 .
\end{aligned}</span> <span class="tex-math">\therefore</span> 令 <span class="tex-math">Y=Z</span>，<span class="tex-math">D_0=0</span>，<span class="tex-math">D_1=D_2=C</span>，<span class="tex-math">D_3=1</span>。接法如下（原卷标注于图 (b)）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>8、</span></dt>
<dd>
<p><span class="tex-math tex-display">\begin{aligned}
X&amp;=\big((A'C'+B'C)+0\big)'\\
&amp;=AB+AC'+BC\\
&amp;=AC'+BC
\end{aligned}
\qquad\qquad
\begin{aligned}
Y&amp;=\big(A(AB)'\big)'\big(B(AB)'\big)'\\
&amp;=A\odot B
\end{aligned}</span></p>
</dd>
<dt><span>9、</span></dt>
<dd>
<p>原卷解答为手绘电路图，重绘如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>10、</span></dt>
<dd>
<p>（1）状态方程 <span class="tex-math tex-display">\begin{cases}
Q_2^*=Q_2Q_1'+Q_1Q_0\\
Q_1^*=Q_1'Q_0+Q_2'Q_0'\\
Q_0^*=Q_1Q_0'+Q_2Q_0'
\end{cases}</span> 驱动方程 <span class="tex-math tex-display">\begin{cases}
D_2=Q_2Q_1'+Q_1Q_0\\
D_1=Q_1'Q_0+Q_2'Q_0'\\
D_0=Q_1Q_0'+Q_2Q_0'=(Q_2+Q_1)Q_0'
\end{cases}</span> 输出方程 <span class="tex-math">Y=Q_2Q_1</span>。</p>
<p>原卷在状态转换图上补充标注了无效状态的转移：<span class="tex-math">000\to010</span>，<span class="tex-math">111\to100</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2021-fall-final-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
<p>（2）图略，记得画 <span class="tex-math">\mathit{CLK}</span> 和输出 <span class="tex-math">Y</span>。</p>
</dd>
</dl>
</div>
