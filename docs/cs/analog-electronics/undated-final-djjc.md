---
title: "电子技术基础期末试卷（年份不详）"
---

# 电子技术基础期末试卷（年份不详）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/undated-final-djjc.pdf) · [⬇️ 下载 PDF（76 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/undated-final-djjc.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/undated-final-djjc/undated-final-djjc.tex) · [🗂️ 原合集（第 13-14 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/electronics-fundamentals-1-collection-2007-2013.pdf)

</div>

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p><strong>简答：</strong>（每小题 4 分，共 24 分）</p>
<dl class="exam-list">
<dt><span>1)</span></dt>
<dd>
<p>PN 结的最基本特性是什么？</p>
</dd>
<dt><span>2)</span></dt>
<dd>
<p>BJT 的三个工作区分别是什么？</p>
</dd>
<dt><span>3)</span></dt>
<dd>
<p>BJT 在放大电路中的三种组态，带负载能力最强的为什么组态？<span class="tex-math">V_o</span> 与 <span class="tex-math">V_i</span> 的相位关系为反相的是什么组态？</p>
</dd>
<dt><span>4)</span></dt>
<dd>
<p>差分放大电路的共模抑制比 <span class="tex-math">K_{\mathrm{CMR}}</span> 如何定义？</p>
</dd>
<dt><span>5)</span></dt>
<dd>
<p>什么叫负反馈？</p>
</dd>
<dt><span>6)</span></dt>
<dd>
<p>集成运算放大器中“虚短”的概念是什么？</p>
</dd>
</dl>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>电路如图 1 所示，二极管的导通电压 <span class="tex-math">U_D = 0.7\,\mathrm{V}</span>，则图 1 中 <span class="tex-math">\mathrm{D}1</span> 和 <span class="tex-math">\mathrm{D}2</span> 的工作状态是导通还是截止？并求出输出电压值 <span class="tex-math">U_o</span>。（10分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-djjc-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1</p>
</div>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>BJT 放大电路中，测得三个电极 A、B、C 对地电位分别为 <span class="tex-math">12\,\mathrm{V}</span>、<span class="tex-math">12.7\,\mathrm{V}</span>、<span class="tex-math">15\,\mathrm{V}</span>，试分析 A、B、C 中哪个是基极、发射极、集电极，并说明此 BJT 是 NPN 管还是 PNP 管？（10分）</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>电路如图 2（a）所示，该电路的交、直流负载线绘于图 2（b）中，试求：（1）电源电压 <span class="tex-math">V_{CC}</span>，静态电流 <span class="tex-math">I_{BQ}</span>、<span class="tex-math">I_{CQ}</span> 和管压降 <span class="tex-math">V_{CEQ}</span> 的值，（2）电阻 <span class="tex-math">R_c</span> 的值。（10分）</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-djjc-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p>（a）</p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-djjc-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p>（b）</p>
</div>
<p>图 2</p>
</div>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>图 3 中所示的电路是能稳定静态工作点的射极偏置电路，若已知：<span class="tex-math">V_{CC} = 12\,\mathrm{V}</span>，<span class="tex-math">R_{b2} = 3\,\mathrm{k}\Omega</span>，<span class="tex-math">R_c = 2\,\mathrm{k}\Omega</span>，<span class="tex-math">R_e = 1\,\mathrm{k}\Omega</span>，三极管为硅管，<span class="tex-math">\beta = 50</span>，欲使 <span class="tex-math">V_{CE} = 6\,\mathrm{V}</span>，问基极上偏流电阻 <span class="tex-math">R_{b1}</span> 应取多大？此时的 <span class="tex-math">I_B</span> 和 <span class="tex-math">I_C</span> 各为多少？（15分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-djjc-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<p>图 3</p>
</div>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>电路如图 4 所示，所有晶体管均为硅管，<span class="tex-math">\beta</span> 均为 <span class="tex-math">100</span>，<span class="tex-math">r_{bb'} = 200\,\Omega</span>，静态时 <span class="tex-math">|U_{BEQ}| \approx 0.6\,\mathrm{V}</span>。试求：</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>静态 <span class="tex-math">T_1</span> 管、<span class="tex-math">T_2</span> 管和 <span class="tex-math">T_3</span> 管的集电极电流 <span class="tex-math">I_{C1}</span>、<span class="tex-math">I_{C2}</span>、<span class="tex-math">I_{C3}</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若静态时 <span class="tex-math">U_o = 0</span>，求电路的输入电阻 <span class="tex-math">R_i</span>、输出电阻 <span class="tex-math">R_o</span> 和电压增益 <span class="tex-math">\dot{A}_u = \dot{U}_o / \dot{U}_i</span>。（15分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-djjc-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
<p>图 4</p>
<p><span>（注：原试卷图 4 中未标注各元器件标号及参数值。）</span></p>
</div>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>请用运算放大器分别设计一个同相放大器和一个反相放大器，要求（1）同相放大器 <span class="tex-math">U_o = 5 U_i</span>，反馈电阻 <span class="tex-math">R_f</span> 选取 <span class="tex-math">20\,\mathrm{k}\Omega</span>。（2）反相放大器 <span class="tex-math">U_o = -10 U_i</span>，反馈电阻 <span class="tex-math">R_f</span> 选取 <span class="tex-math">20\,\mathrm{k}\Omega</span>。试按要求画出电路图并求出相关电阻的阻值。（16分）</p>
</dd>
</dl>
</div>
