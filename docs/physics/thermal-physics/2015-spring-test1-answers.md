---
title: "2015 年春季学期热学第一次测验试卷参考解答"
---

# 2015 年春季学期热学第一次测验试卷参考解答

<div class="exam-links">

阅读：[试题](/physics/thermal-physics/2015-spring-test1) / **答案** / [试题+答案](/physics/thermal-physics/2015-spring-test1-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/pdf/2015-spring-test1-answers.pdf) · [⬇️ 下载 PDF（96 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/thermal-physics/pdf/2015-spring-test1-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/latex/2015-spring-test1/2015-spring-test1.tex) · [🗂️ 原合集（第 23-26 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/raw/thermal-physics-past-exams-collection-2004-2015.pdf) · [🗂️ 原合集（第 27-30 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/thermal-physics/raw/thermal-physics-past-exams-collection-2004-2015.pdf)

</div>

## 题 1选择题（每小题 2.5 分）

<div class="exam-body" v-pre>
<p>本题共有如下 10 道小题，均为选择题，每小题 2.5 分。请在每一小题各选项前的（）中填上你认为正确的选项。</p>
<dl class="exam-list">
<dt><span>1.1</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>1.2</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>1.3</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>1.4</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>1.5</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>1.6</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>1.7</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>1.8</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>1.9</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>1.10</span></dt>
<dd>
<p>C</p>
</dd>
</dl>
</div>

## 题 2（25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（一）</span></dt>
<dd>
<p><span class="tex-math">\nu</span> mol 实际气体的状态方程 <span class="tex-math tex-display">\begin{align*}
pV&amp;=\nu A+\nu Bp+\nu Cp^2+\nu Dp^3+\cdots \qquad\text{(1)}\\
pV&amp;=\nu A+\nu^2B'\frac{1}{V}+C'\frac{\nu^3}{V^2}+D'\frac{\nu^4}{V^3}+\cdots \qquad\text{(2)}
\end{align*}</span></p>
</dd>
<dt><span>（二）</span></dt>
<dd>
<p><span class="tex-math">a</span> 项本来是计入分子之间的相互吸引力引入的，体现了吸引。<span class="tex-math">b</span> 项计入分子自身所占的体积，使得两个分子之间在热运动范畴不能无限靠近，体现了排斥。</p>
</dd>
<dt><span>（三）</span></dt>
<dd>
<p>吸引作用的修正占主导，则气体分子相互之间距离足够远，此时可以忽略 <span class="tex-math">b</span> 项。则相对于理想气体模型，此时对于吸热、对外做功、内能变化、焓的变化的修正分别为“正”、“正”、“正”和“不变”。内能修正为“正” <span class="tex-math tex-display">\delta U&gt;0 \tag{3}</span> 这是由于需要克服分子间相互吸引力，体积增加导致附加的内能增加。其余需要具体演算<a href="#fn1" class="footnote-ref" id="fnref1" role="doc-noteref"><sup>1</sup></a>[见下面]。</p>
<p>理想气体准静态等温过程 <span class="tex-math">\Delta U=\Delta H=0</span>，吸热全部用来对外做功。设气体温度为 <span class="tex-math">T</span>，则 <span class="tex-math">p_1V_1=\nu RT</span>。而 <span class="tex-math tex-display">Q=W'=\int_{V_1}^{V_2}p\,\mathrm{d}V=\nu RT\ln\frac{V_2}{V_1}=p_1V_1\ln\frac{V_2}{V_1} \tag{4}</span></p>
<p>若采用 van der Waals 气体模型，设气体温度为 <span class="tex-math">T^*</span>，则按题设吸引作用的修正占主导，van der Waals 气体方程中忽略 <span class="tex-math">b</span> 项 <span class="tex-math tex-display">\left(p+\frac{\nu^2a}{V^2}\right)V=\nu RT^* \tag{5}</span> 给出 <span class="tex-math tex-display">p=\frac{\nu RT^*}{V}-\frac{\nu^2a}{V^2} \tag{6}</span> 特别还有对初态 <span class="tex-math tex-display">p_1V_1=\nu RT^*-\frac{\nu^2a}{V_1} \tag{7}</span> 气体膨胀对外做功 <span class="tex-math tex-display">\begin{align*}
W^{*\prime}&amp;=\int_{V_1}^{V_2}p\,\mathrm{d}V=\nu RT^*\ln\frac{V_2}{V_1}+\left(\frac{\nu^2a}{V_2}-\frac{\nu^2a}{V_1}\right)\\
&amp;=\left(p_1+\frac{\nu^2a}{V_1^2}\right)V_1\ln\frac{V_2}{V_1}+\left(\frac{\nu^2a}{V_2}-\frac{\nu^2a}{V_1}\right) \tag{8}
\end{align*}</span> 与理想气体相应结果比较，可知气体膨胀对外做功修正量为 <span class="tex-math tex-display">\delta W'=\frac{\nu^2a}{V_1}\ln\frac{V_2}{V_1}+\left(\frac{\nu^2a}{V_2}-\frac{\nu^2a}{V_1}\right) \tag{9}</span> 把上式视为关于 <span class="tex-math">V_2/V_1</span> 的函数，该函数在 <span class="tex-math">V_2/V_1=1</span> 为零，再考察其导数，可知导数在 <span class="tex-math">V_2/V_{\mathrm{i}}</span>（原文如此）<span class="tex-math">&gt;1</span> 范围恒正，故知气体膨胀对外做功修正量 <span class="tex-math tex-display">\delta W'&gt;0 \tag{10}</span> 热力学第一定律给出吸热 <span class="tex-math tex-display">Q^*=W^{*\prime}+\Delta U^* \tag{11}</span> 准静态等温过程内能变化来自于克服吸引 <span class="tex-math tex-display">\Delta U^*=\frac{\nu^2a}{V_1}-\frac{\nu^2a}{V_2} \tag{12}</span> 相对理想气体修正量为 <span class="tex-math tex-display">\delta Q^*=\frac{\nu^2a}{V_1}\ln\frac{V_2}{V_1}&gt;0 \tag{13}</span> 气体膨胀焓的变化 <span class="tex-math tex-display">\Delta H^*=\Delta U^*+p_2V_2-p_1V_1=\frac{\nu^2a}{V_1}-\frac{\nu^2a}{V_2}+p_2V_2-p_1V_1 \tag{14}</span> 代入 van der Waals 气体方程（忽略 <span class="tex-math">b</span> 项），可知 <span class="tex-math tex-display">\Delta H^*=0 \tag{15}</span> 可见结果与理想气体结果相同，这样修正量 <span class="tex-math">\delta H=0</span>。</p>
</dd>
</dl>
</div>

## 题 3（25 分）

<div class="exam-body" v-pre>
<p>焦耳-汤姆孙（以下简称焦-汤）节流实验表明对实际气体焦耳定律不成立，气体内能同时与温度和压强（或体积）有关。</p>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<p>准静态过程中间每一时刻都处于平衡态，而体系是否处于平衡，只需看是否有定向的粒子流或者热流，节流过程存在定向粒子流，故无论它进行得多么缓慢，中间状态一定是非平衡态[或者节流过程两边存在压强差，不满足力平衡条件]。因此节流过程一定不是准静态过程。</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<p>实际气体分子间吸引作用为主时，节流膨胀降温；而作用为主时（原文如此），节流膨胀升温。</p>
</dd>
<dt><span>(3)</span></dt>
<dd>
<p>对范德瓦耳斯气体，当节流前气体压强较低在反转曲线内侧时，分子间平均距离大于分子平衡距离，分子间的作用主要是引力作用，范德瓦耳斯气体方程中只有 <span class="tex-math">a</span> 修正项起作用，此时气体节流膨胀是降温；当节流前气体压强较高在反转曲线外侧时，分子间平均距离小于分子平衡距离，分子间的作用主要是斥力作用，范德瓦耳斯气体方程中只有 <span class="tex-math">b</span> 修正项起作用，此时气体节流膨胀是升温。</p>
</dd>
</dl>
</div>

## 题 4（25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>题给循环由三个多方过程组成。理想气体多方过程热容量恒定，mol 热容量 <span class="tex-math tex-display">C_{n,\mathrm{m}}=C_{V,\mathrm{m}}-\frac{R}{n-1} \tag{1}</span> 其中 <span class="tex-math">n</span> 为多方指数。另外多方过程温度随着 <span class="tex-math">V</span> 的变化是单调的，这样在整个多方过程中吸热放热的属性不改变。不妨设工作物质的 mol 数为 1。</p>
<p>设 <span class="tex-math">A</span> 点温度为 <span class="tex-math">T_A=T_0</span>，则按题设 <span class="tex-math">B</span>、<span class="tex-math">C</span> 两点温度为 <span class="tex-math tex-display">T_B=8T_0,\quad T_B=\frac{T_0}{2}\ \text{（原文如此）} \tag{2}</span> AB 段多方指数 <span class="tex-math">n=-2</span>，则 mol 热容量 <span class="tex-math tex-display">C_{AB}=C_{V,\mathrm{m}}-\frac{R}{n-1}=\frac{3R}{2}+\frac{R}{3}=\frac{11R}{6} \tag{3}</span> 由于 <span class="tex-math">T_B&gt;T_A</span>，且按多方过程特点，AB 段是升温过程，该过程吸热为 <span class="tex-math tex-display">Q_{AB}=C_{AB}\,(T_B-T_A)=\frac{11R}{6}\times 7T_0=\frac{77}{6}RT_0 \tag{4}</span> BC 段等容过程，由于 <span class="tex-math">T_B&gt;T_C</span>，且按多方过程特点，BC 段是降温过程，该过程放热为 <span class="tex-math tex-display">Q_{BC}=C_{V,\mathrm{m}}\,(T_B-T_C)=\frac{3R}{2}\times\frac{15T_0}{2}=\frac{45}{4}RT_0 \tag{5}</span> CA 段多方指数 <span class="tex-math">n=2</span>，则 mol 热容量 <span class="tex-math tex-display">C_{CA}=C_{V,\mathrm{m}}-\frac{R}{n-1}=\frac{3R}{2}-R=\frac{R}{2} \tag{6}</span> 由于 <span class="tex-math">T_C&lt;T_A</span>，且按多方过程特点，CA 段是升温过程，该过程吸热为 <span class="tex-math tex-display">Q_{CA}=C_{CA}\,(T_A-T_C)=\frac{R}{2}\times\frac{T_0}{2}=\frac{1}{4}RT_0 \tag{7}</span> 这样循环 ABCA 总吸热为 <span class="tex-math tex-display">Q_1=Q_{AB}+Q_{CA}=\frac{77}{6}RT_0+\frac{1}{4}RT_0=\frac{157}{12}RT_0 \tag{8}</span> 总放热为 <span class="tex-math">Q_2=Q_{BC}</span>。这样循环的效率为 <span class="tex-math tex-display">\eta=1-\frac{Q_2}{Q_1}=1-\frac{\frac{45}{4}RT_0}{\frac{157}{12}RT_0}=\frac{22}{157} \tag{9}</span></p>
<p>[说明] 学生若用其他方法求解且解答正确一样给分。</p>
</dd>
</dl>
<section id="footnotes" class="footnotes footnotes-end-of-document" role="doc-endnotes">
<hr />
<ol>
<li id="fn1"><p>本题第（三）小题在出题时，本人犯了错误，导致我原先以为只需作定性分析即可得出结论。发现该错误则是在考试以后。这些演算较为耗时，当时原定 1 小时考试时间不够，让大家在本题上多花了不少时间也是原因之一，恳请同学们谅解！本题在改卷时采用了宽松的改法。<a href="#fnref1" class="footnote-back" role="doc-backlink">↩︎</a></p></li>
</ol>
</section>
</div>
