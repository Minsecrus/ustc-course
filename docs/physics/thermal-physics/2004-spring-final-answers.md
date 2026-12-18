---
title: "2004 年春季学期热学期末试卷（物理系 1、2 班及材料系）参考解答"
---

# 2004 年春季学期热学期末试卷（物理系 1、2 班及材料系）参考解答

<div class="exam-links">

阅读：[试题](/physics/thermal-physics/2004-spring-final) / **答案** / [试题+答案](/physics/thermal-physics/2004-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/pdf/2004-spring-final-answers.pdf) · [⬇️ 下载 PDF（73 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/2004-spring-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/2004-spring-final/2004-spring-final.tex) · [🗂️ 原合集（第 19-22 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/raw/thermal-physics-past-exams-collection-2004-2015.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（一）</span></dt>
<dd>
<p>答：对于体积可以变化的单元系，它的独立变量是两个．仅仅附加上一个条件“绝热膨胀”并不能确定它的末态，必须再加上另一个条件．例如准静态的绝热膨胀、的（自由）膨胀（原文如此）、（节流）膨胀（即焦耳-汤姆孙效应）． 4 分</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">准静态的绝热膨胀</td>
<td style="text-align: left;">等熵</td>
<td style="text-align: left;">2 分</td>
</tr>
<tr>
<td style="text-align: left;">（节流）膨胀</td>
<td style="text-align: left;">等焓</td>
<td style="text-align: left;">2 分</td>
</tr>
<tr>
<td style="text-align: left;">自由）膨胀（原文如此）</td>
<td style="text-align: left;">等内能</td>
<td style="text-align: left;">2 分</td>
</tr>
</tbody>
</table>
<p>答：节流过程是等焓过程， 2 分</p>
<p>即 <span class="tex-math">U_1+p_1V_1=U_2+p_2V_2</span>， 2 分</p>
<p>其中下标‘1’表示初态，下标‘2’表示末态．</p>
<p>已知液体经节流以后温度降低，内能减小． 2 分</p>
<p>而节流膨胀后压强显著减小， 2 分</p>
<p>要维持焓的不变只能显著地增加体积．部份液体的气化能显著增加系统的总体积，以维持焓的不变，所以必然有部分液体蒸发． 2 分</p>
</dd>
<dt><span>（二）</span></dt>
<dd>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/physics/thermal-physics/2004-spring-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>答：每小题 4 分，都需要标出 A，B，C，D，循环方向标错一扣分．</p>
</dd>
<dt><span>（三）</span></dt>
<dd>
<p>答：（1）对于 <span class="tex-math">a\to b</span> 的等体过程，有 <span class="tex-math tex-display">\begin{align*}
T_b&amp;=(p_b/p_a)\cdot T_a=(9p_0/p_0)\cdot T_0=9T_0 \qquad\text{2 分}\\
Q_1&amp;=C_{V,m}(T_b-T_a)=(3R/2)\cdot(9T_0-T_0)=12RT_0 \qquad\text{2 分}
\end{align*}</span> 对于 <span class="tex-math">b\to c</span> 的等压过程， <span class="tex-math tex-display">\begin{align*}
&amp;V_c=3V_0,\qquad T_c=(V_c/V_b)\cdot T_b=27T_0 \qquad\text{2 分}\\
&amp;Q_2=C_{p,m}(T_c-T_b)=(5R/2)\cdot(27T_0-9T_0)=45RT_0 \qquad\text{2 分}
\end{align*}</span> 对于 <span class="tex-math">c\to a</span> 的 <span class="tex-math">p=(V^2/V_0^2)\cdot p_0</span> 的多方过程，其多方指数 <span class="tex-math">n=-2</span>．而多方过程热容 <span class="tex-math tex-display">\begin{align*}
C_{n,m}&amp;=C_{V,m}\cdot\frac{\gamma-n}{1-n}=\frac{11}{6}R \qquad\text{4 分}\\
Q_3&amp;=C_{n,m}(T_a-T_c)=-47.7RT_0\quad\text{\textcolor{#c00}{[据上下文补]}} \qquad\text{2 分}
\end{align*}</span> （2）这一循环的循环效率 <span class="tex-math tex-display">\eta=\frac{|Q_1+Q_2|-|Q_3|}{|Q_1+Q_2|}=\frac{12+45-47.7}{12+45}=16.4\% \tag*{4 分}</span></p>
</dd>
<dt><span>（四）</span></dt>
<dd>
<p>答： <span class="tex-math tex-display">C_V=\left[\frac{\partial U}{\partial T}\right]_V,\qquad
C_V=\left[\frac{\partial(CT-BpT+Ap^2/2)}{\partial T}\right] \tag*{2 分}</span> 因为 <span class="tex-math tex-display">p=-\frac{V-V_0-BT}{A}</span> 可以得到 <span class="tex-math tex-display">C_V=C-\frac{B^2}{A}T \tag*{6 分}</span> <span class="tex-math tex-display">C_p=\left[\frac{\partial H}{\partial T}\right]_p,\qquad H=U+pV \tag*{2 分}</span> 将 <span class="tex-math">U</span> 的表达式和（2）式代入（4）、（5）式，可以得到 <span class="tex-math tex-display">C_p=C \tag*{5 分}</span></p>
</dd>
<dt><span>（五）</span></dt>
<dd>
<p>【解】设聚合前肥皂泡内气体压强分别为 <span class="tex-math">p_{\mathrm{A}}</span>、<span class="tex-math">p_{\mathrm{B}}</span>，大气压强为 <span class="tex-math">p_0</span>，肥皂泡 <span class="tex-math">a</span>、<span class="tex-math">b</span> 内物质的量分别为 <span class="tex-math">\nu_1</span>、<span class="tex-math">\nu_2</span>．聚合后肥皂泡内的气体压强为 <span class="tex-math">p_{\mathrm{C}}</span>．由于弯曲液面有附加压强，所以 <span class="tex-math tex-display">\begin{gather*}
p_{\mathrm{A}}-p_0=4\sigma/a,\qquad p_{\mathrm{B}}-p_0=4\sigma/b,\qquad p_{\mathrm{C}}-p_0=4\sigma/c \qquad\text{6 分}\\
p_{\mathrm{A}}V_{\mathrm{A}}=\nu_1RT,\qquad p_{\mathrm{B}}V_{\mathrm{B}}=\nu_2RT,\qquad p_{\mathrm{C}}V_{\mathrm{C}}=(\nu_1+\nu_2)RT \qquad\text{4 分}
\end{gather*}</span> 将（1）式中的各式分别代入对应的（2）式中，可以得到 <span class="tex-math tex-display">p_0=4\sigma\frac{c^2-a^2-b^2}{a^3+b^3-c^3}\quad\text{\textcolor{#c00}{[据上下文补]}} \tag*{5 分}</span> （原卷此式与上一行文字重叠，分母 <span class="tex-math">a^3+b^3-c^3</span> 可辨，分子各项及其符号被遮挡．）</p>
</dd>
<dt><span>（六）</span></dt>
<dd>
<p>解：（1） <span class="tex-math tex-display">L(T_0,p)=T_0[S_{\mathrm{g}}(T_C,p)-S_{\mathrm{l}}(T_0,p)]\text{（原文如此）} \tag*{3 分}</span> （2） <span class="tex-math tex-display">\begin{align*}
S_{\mathrm{l}}(T_1,p)-S_{\mathrm{g}}(T_1,p)&amp;=[S_{\mathrm{l}}(T_1,p)-S_{\mathrm{l}}(T_0,p)]\\
&amp;\quad+[S_{\mathrm{l}}(T_0,p)-S_{\mathrm{g}}(T_0,p)]+[S_{\mathrm{g}}(T_0,p)-S_{\mathrm{g}}(T_1,p)] \tag*{3 分}
\end{align*}</span> 由于在等压过程中吸收的热量 <span class="tex-math">C_p\,\mathrm{d}T=(\mathrm{d}Q)_{\text{可逆}}=T\,\mathrm{d}S</span>，所以 <span class="tex-math tex-display">\mathrm{d}S=C_p\,\mathrm{d}T/T</span> <span class="tex-math tex-display">S_{\mathrm{l}}(T_1,p)-S_{\mathrm{l}}(T_0,p)=\int_{T_0}^{T_1}C_{p,\mathrm{l}}\cdot\mathrm{d}T/T=-C_{p,\mathrm{l}}\cdot\ln(T_0/T_1) \tag*{3 分}</span> 而 <span class="tex-math tex-display">T_0[S_{\mathrm{l}}(T_0,p)-S_{\mathrm{g}}(T_0,p)]=-L(T_0,p)</span> 其中 <span class="tex-math">L(T_0,p)</span> 是正常沸点时的相变潜热．由于已假设它大于零，而从液体变为气体是放热的（原文如此），所以加上一个负号．则 <span class="tex-math tex-display">S_{\mathrm{l}}(T_0,p)-S_{\mathrm{g}}(T_0,p)=-L(T_0,p)/T_0 \tag*{3 分}</span> 又 <span class="tex-math tex-display">S_{\mathrm{g}}(T_0,p)-S_{\mathrm{g}}(T_1,p)=\int_{T_1}^{T_0}C_{p,\mathrm{g}}\cdot\mathrm{d}T/T=C_{p,\mathrm{g}}\cdot\ln(T_0/T_1)</span> 即可求得整个过程中熵的改变 <span class="tex-math tex-display">S_{\mathrm{l}}(T_1,p)-S_{\mathrm{g}}(T_1,p)=C_{p,\mathrm{l}}\cdot\ln\frac{T_1}{T_0}-\frac{L(T_0,p)}{T_0}+C_{p,\mathrm{g}}\ln\frac{T_0}{T_1}\ \text{\textcolor{#c00}{[据上下文补]}} \tag*{3 分}</span></p>
</dd>
</dl>
</div>
