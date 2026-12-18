---
title: "2010 年春季学期电子技术基础（2）期末试卷及参考解答"
---

# 2010 年春季学期电子技术基础（2）期末试卷及参考解答

<div class="exam-links">

阅读：[试题](/cs/analog-electronics/2010-spring-final) / [答案](/cs/analog-electronics/2010-spring-final-answers) / **试题+答案** · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2010-spring-final-with-answers.pdf) · [⬇️ 下载 PDF（77 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2010-spring-final-with-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2010-spring-final/2010-spring-final.tex) · [🗂️ 原合集（第 1-2,12-13 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/electronics-fundamentals-2-collection-2009-2014.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span><strong>一、</strong></span></dt>
<dd>
<p><strong>简答题</strong></p>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>请描述硅二极管的折线模型，并画出模型图。</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>画出 BJT 三极管的共射级输入输出特性曲线的示意图。</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>场效应管按照基本结构分为哪两类？</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>画出用三极管构成的镜像恒流源原理图。</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>什么是反馈，负反馈放大电路有哪些组态？</p>
</dd>
</dl>
</dd>
<dt><span><strong>二、</strong></span></dt>
<dd>
<p>电路如图所示，<span class="tex-math">D_1</span>、<span class="tex-math">D_2</span> 为硅二极管，当 <span class="tex-math">v_i = 6\sin\omega t\ (\mathrm{V})</span> 时，使用恒压降模型分析电路，绘出 <span class="tex-math">v_i</span> 和输出电压 <span class="tex-math">v_o</span> 的波形，并标出幅度值。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2010-spring-final-with-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （原卷手写草稿，图中两二极管旁另标注 <span class="tex-math">0.7</span>）</p>
<p>当 <span class="tex-math">v_i &gt; 3.7\,\mathrm{V}</span> 时，<span class="tex-math">v_o = 3.7\,\mathrm{V}</span>；</p>
<p>当 <span class="tex-math">v_i &lt; -3.7\,\mathrm{V}</span> 时，<span class="tex-math">v_o = -3.7\,\mathrm{V}</span>；</p>
<p>当 <span class="tex-math">-3.7\,\mathrm{V} &lt; v_i &lt; 3.7\,\mathrm{V}</span> 时，<span class="tex-math">v_o = 0</span>（原文如此）。</p>
</dd>
<dt><span><strong>三、</strong></span></dt>
<dd>
<p>微分电路如下图（a）所示，输入电压 <span class="tex-math">v_i</span> 如图（b）所示，设电路 <span class="tex-math">R = 10\,\mathrm{k}\Omega</span>，<span class="tex-math">C = 100\,\mu\mathrm{F}</span>，且运放是理想的，试画出输出电压 <span class="tex-math">v_o</span> 的波形，并标出幅度值。</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2010-spring-final-with-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2010-spring-final-with-answers-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</div>
<p><strong>【解答】</strong> （原卷手写草稿，公式前的文字<span style="color: red">[原卷字迹不清]</span>） <span class="tex-math tex-display">v_o = -\frac{1}{RC}\int v_I\,\mathrm{d}t;\qquad
v_o = -RC\,\frac{\mathrm{d}v_I}{\mathrm{d}t}.</span> 手写 <span class="tex-math">v_o</span> 波形草图（按原草稿重绘；纵轴刻度字迹潦草，似为 <span class="tex-math">0.1\,\mathrm{V}</span>；图旁另有一小草图<span style="color: red">[原卷字迹不清]</span>）：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2010-spring-final-with-answers-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span><strong>四、</strong></span></dt>
<dd>
<p>已知图中所示电路中晶体管的 <span class="tex-math">\beta = 100</span>，<span class="tex-math">r_{be} = 1\,\mathrm{k}\Omega</span>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>现已测得静态管压降 <span class="tex-math">V_{CEQ} = 6\,\mathrm{V}</span>，估算 <span class="tex-math">R_b</span> 约为多少千欧；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若测得 <span class="tex-math">\dot{U}_i</span> 和 <span class="tex-math">\dot{U}_o</span> 的有效值分别为 <span class="tex-math">1\,\mathrm{mV}</span> 和 <span class="tex-math">100\,\mathrm{mV}</span>，则负载电阻 <span class="tex-math">R_L</span> 为多少千欧？</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2010-spring-final-with-answers-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p><strong>【解答】</strong> （原卷手写草稿，仅有第（1）问）</p>
<p>（1）<span class="tex-math">I_{CQ} = \dfrac{(12-6)\,\mathrm{V}}{3\,\mathrm{k}\Omega} = 2\,\mathrm{mA}</span>，<span class="tex-math">I_{BQ} = 20\,\mu\mathrm{A}</span>，<span class="tex-math">V_{BEQ} = 0.7\,\mathrm{V}</span>， <span class="tex-math tex-display">\therefore\ R_b = \frac{12\,\mathrm{V} - 0.7\,\mathrm{V}}{20\,\mu\mathrm{A}} = 565\,\mathrm{k}\Omega.</span></p>
<p>（2）草稿仅见 <span class="tex-math">|-\beta R_L'|</span>、<span class="tex-math">|-100\cdot(R_L\parallel R_c)|</span> 等字样，另有小信号等效电路草图<span style="color: red">[原卷字迹不清]</span>，未完成。</p>
</dd>
<dt><span><strong>五、</strong></span></dt>
<dd>
<p>电路如图所示，分析其级间反馈是什么组态。如果由于温度变化使 <span class="tex-math">T_1</span> 集电极电流增加，试给出通过反馈对其自动调整的各信号变化过程。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2010-spring-final-with-answers-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</dd>
<dt><span><strong>六、</strong></span></dt>
<dd>
<p>求解下图电路的运算关系。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2010-spring-final-with-answers-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
