---
title: "2012 年秋季学期电子技术基础（1）期末试卷"
---

# 2012 年秋季学期电子技术基础（1）期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2012-fall-final.pdf) · [⬇️ 下载 PDF（58 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2012-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2012-fall-final/2012-fall-final.tex) · [🗂️ 原合集（第 3-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/electronics-fundamentals-1-collection-2007-2013.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span><strong>一、</strong></span></dt>
<dd>
<p><strong>概念解释（<span class="tex-math">4'\times 5</span>）：</strong></p>
<table>
<tbody>
<tr>
<td style="text-align: left;">1. 电容</td>
<td style="text-align: left;">2. 电阻电路的最大功率传递定理</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">3. 单口网络</td>
<td style="text-align: left;">4. 阶跃响应</td>
<td style="text-align: left;">5. 阻抗</td>
</tr>
</tbody>
</table>
</dd>
<dt><span><strong>二、</strong></span></dt>
<dd>
<p><strong>简答题（<span class="tex-math">5'\times 2</span>）：</strong></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>写出下列正弦波信号的表达式：</p>
<dl class="exam-list">
<dt><span>A）</span></dt>
<dd>
<p>峰值幅度为 <span class="tex-math">\pm 10\,\mathrm{V}</span>，频率 <span class="tex-math">100\,\mathrm{Hz}</span>，初始相角为 <span class="tex-math">30^\circ</span>；</p>
</dd>
<dt><span>B）</span></dt>
<dd>
<p>有效值 <span class="tex-math">100\,\mathrm{V}</span>，角频率 <span class="tex-math">1000\,\mathrm{rad/s}</span>，初始相角为 <span class="tex-math">0^\circ</span>。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>运用外施电源法和开路电压、短路电流法求戴维南等效电路的电阻时，对原网络内部电源的处理是否相同？为什么？</p>
</dd>
</dl>
</dd>
<dt><span><strong>三、</strong></span></dt>
<dd>
<p>（1）题图 1 所示线性网络 <span class="tex-math">N</span> 只含电阻。若 <span class="tex-math">i_{s1} = 8\,\mathrm{A}</span>、<span class="tex-math">i_{s2} = 12\,\mathrm{A}</span> 时，<span class="tex-math">u_x</span> 为 <span class="tex-math">80\,\mathrm{V}</span>；若 <span class="tex-math">i_{s1} = -8\,\mathrm{A}</span>、<span class="tex-math">i_{s2} = 4\,\mathrm{A}</span> 时，<span class="tex-math">u_x</span> 为 <span class="tex-math">0</span>。求：当 <span class="tex-math">i_{s1} = i_{s2} = 20\,\mathrm{A}</span> 时，<span class="tex-math">u_x</span> 是多少？（<span class="tex-math">5'</span>）</p>
<p>（2）若所示网络 <span class="tex-math">N</span> 含有一个电源，当 <span class="tex-math">i_{s1} = i_{s2} = 0</span> 时，<span class="tex-math">u_x = -40\,\mathrm{V}</span>；所有（1）中的数据仍有效。求：当 <span class="tex-math">i_{s1} = i_{s2} = 20\,\mathrm{A}</span> 时，<span class="tex-math">u_x</span> 是多少？（<span class="tex-math">5'</span>）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2012-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>题图 1</p>
</div>
</dd>
<dt><span><strong>四、</strong></span></dt>
<dd>
<p>含 CCVS 电路如题图 2 所示，试求受控源功率。（<span class="tex-math">15'</span>）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2012-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p>题图 2</p>
</div>
</dd>
<dt><span><strong>五、</strong></span></dt>
<dd>
<p>电路如题图 3 所示，试用节点分析法求 <span class="tex-math">i_1</span>、<span class="tex-math">i_2</span>。（<span class="tex-math">15'</span>）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2012-fall-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p>题图 3</p>
</div>
</dd>
<dt><span><strong>六、</strong></span></dt>
<dd>
<p>求零状态 <span class="tex-math">RL</span> 电路在脉冲电压作用下的电流 <span class="tex-math">i(t)</span>，如题图 4 所示。已知 <span class="tex-math">L=1\,\mathrm{H}</span>，<span class="tex-math">R=1\,\Omega</span>。（<span class="tex-math">15'</span>）</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2012-fall-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2012-fall-final-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
<p>题图 4</p>
</div>
</dd>
<dt><span><strong>七、</strong></span></dt>
<dd>
<p>题图 5 所示电路在所示开关位置已工作于稳态。当 <span class="tex-math">u(t)</span> 达到正的最大值时，开关投向 <span class="tex-math">\mathrm{b}</span>，并以此为计算起点（<span class="tex-math">t=0</span>），求 <span class="tex-math">u_o(t)</span>，<span class="tex-math">t \geqslant 0</span>。（<span class="tex-math">15'</span>）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2012-fall-final-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
<p>题图 5</p>
</div>
</dd>
</dl>
</div>
