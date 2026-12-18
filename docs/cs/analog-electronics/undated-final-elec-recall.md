---
title: "电子电路期末试卷（回忆版，年份不详）"
---

# 电子电路期末试卷（回忆版，年份不详）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/undated-final-elec-recall.pdf) · [⬇️ 下载 PDF（85 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/undated-final-elec-recall.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/undated-final-elec-recall/undated-final-elec-recall.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/undated-final-elec-recall.pdf)

</div>

## 一、简答题

### （一）概念解释（10 分）

<div class="exam-body" v-pre>
<p>（1）集总参数电路（2）场效应管的夹断电压（3）一阶电路中的三要素法（4）零状态响应</p>
</div>

### （二）简答（20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>请说明 BJT 管的三种接法是什么，并解释这三种接法的特点</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>什么是反馈？负反馈放大电路有哪些组态？如果要增大输入阻抗，减小输出阻抗应该引入何种反馈？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>运用外事（原文如此）电源法和开路电压、短路电流法求戴维南等效电路的电阻时，对原网络内部电源的处理是否相同？为什么？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>利用反馈电路产生自激振荡的条件是什么？</p>
</dd>
</dl>
<p>（还有一些其他简答题没有放上去，比如微电流源之类的，这里的简答题远远不够，可参考群里的上古密卷）</p>
</div>

## 二、解答题（70 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>如图 1 所示为正弦稳态电路，已知 <span class="tex-math">i_s(t) = 10\cos(120\pi t)</span>。（10 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-recall-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1：第一题电路</p>
</div>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>试求从 ab 端向左看的等效戴维南相量模型</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>如果负载 A 是一个 <span class="tex-math">1\,\mu F</span> 的电容，试求它两端的电压</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>电路如图 2 所示（12 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-recall-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p>图 2：第二题电路</p>
</div>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求 R 获得最大功率时的数值。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>在第一问的条件下，R 所消耗的功率。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>求解有关运算放大器的两道习题（15 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求图三中输出电压 <span class="tex-math">v_0</span> 的表达式。当 <span class="tex-math">R_1 = R_2 = R_3 = R_4</span> 时，<span class="tex-math">v_0</span> 应为多少？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>微分电路及其输入波形如图四所示，试画出输出电压 <span class="tex-math">v_o</span> 的波形。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-recall-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p>图 3：3-(1) 电路</p>
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-recall-fig-04.svg" alt="图 4" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-recall-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
<p>图 4：3-(2) 电路及输入信号波形</p>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>BJT 放大电路如图 5 所示（15 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求解静态工作点处 <span class="tex-math">V_{CEQ}</span> 的值。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>画出该电路的小信号模型。求解该电路的电压增益 <span class="tex-math">A_v</span>，输入电阻 <span class="tex-math">R_i</span>，输出电阻 <span class="tex-math">R_o</span>。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>若输出电压 <span class="tex-math">v_o</span> 出现如图 5（b）的失真现象，问这种失真是截止失真还是饱和失真？为消除此失真现象，应调整电路中的哪个元件，如何调整？</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-recall-fig-06.svg" alt="图 6" loading="lazy" /></span> <span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-recall-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
<p>图 5：BJT 放大电路</p>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>差分放大电路如图 6 所示，其中 <span class="tex-math">R_{e1} = R_{e2} = 100\,\Omega</span>，BJT 的 <span class="tex-math">\beta = 100</span>，<span class="tex-math">V_{BE} = 0.6\,V</span>，电流源的动态电阻 <span class="tex-math">r_0 = 100\,k\Omega</span>（图中未画出）（18 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>当 <span class="tex-math">c_1</span> <span class="tex-math">c_2</span> 之间接入负载电阻 <span class="tex-math">R_L = 5.6\,k\Omega</span>，且 <span class="tex-math">v_{i1} = 0.01\,V</span>，<span class="tex-math">v_{i2} = -0.01\,V</span> 时，求输出电阻（原文如此）<span class="tex-math">v_o</span> 的值。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>当 <span class="tex-math">v_{o2}</span> 单端输出且 <span class="tex-math">R_L = \infty</span> 时，求共模增益 <span class="tex-math">A_{vc2}</span>、差模增益 <span class="tex-math">A_{vd2}</span> 与共模抑制比 <span class="tex-math">K_{CMR2}</span>。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>求电路的差模输入电阻 <span class="tex-math">R_{id}</span>，共模输入电阻 <span class="tex-math">R_{ic}</span> 和 <span class="tex-math">v_{o2}</span> 单端输出时的输出电阻 <span class="tex-math">R_{o2}</span>。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/undated-final-elec-recall-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
<p>图 6：差分放大电路</p>
</div>
</dd>
</dl>
</div>
