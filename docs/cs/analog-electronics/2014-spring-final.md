---
title: "2014 年春季学期电子技术基础（2）期末试卷"
---

# 2014 年春季学期电子技术基础（2）期末试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/analog-electronics/2014-spring-final-answers) / [试题+答案](/cs/analog-electronics/2014-spring-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2014-spring-final.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2014-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2014-spring-final/2014-spring-final.tex) · [🗂️ 原合集（第 3-11 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/electronics-fundamentals-2-collection-2009-2014.pdf)

</div>

## 一、简答题（共 7 题，每题 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1、</span></dt>
<dd>
<p>什么是 PN 结的单向导电性？</p>
</dd>
<dt><span>2、</span></dt>
<dd>
<p>BJT 的集电极与发射极能反过来用吗？为何？</p>
</dd>
<dt><span>3、</span></dt>
<dd>
<p>BJT 放大电路有哪三种组态？何种组态的输出电压与输入电压反相？</p>
</dd>
<dt><span>4、</span></dt>
<dd>
<p>什么是场效应管的夹断电压？</p>
</dd>
<dt><span>5、</span></dt>
<dd>
<p>差分放大电路的共模抑制比是如何定义的？</p>
</dd>
<dt><span>6、</span></dt>
<dd>
<p>什么是反馈？负反馈放大电路有哪几种组态？如果要增大放大电路的输入阻抗，减小其输出阻抗，应该引入何种负反馈？</p>
</dd>
<dt><span>7、</span></dt>
<dd>
<p>产生自激振荡的幅值条件和相位条件是什么？</p>
</dd>
</dl>
</div>

## 二、（10 分）

<div class="exam-body" v-pre>
<p>理想二极管组成电路如下图 a 所示，已知输入 <span class="tex-math">u_1</span>、<span class="tex-math">u_2</span> 的波形如图 b，试在图中画出输出 <span class="tex-math">u_o</span> 的波形。（10 分）</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p><span>(a)</span></p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p><span>(b)</span></p>
</div>
</div>
</div>

## 三、（10 分）

<div class="exam-body" v-pre>
<p>微分电路如下图（a）所示，输入电压 <span class="tex-math">v_i</span> 如图（b）所示，设电路 <span class="tex-math">R = 10\,\mathrm{k}\Omega</span>，<span class="tex-math">C = 100\,\mu\mathrm{F}</span>，且运放是理想的，试画出输出电压 <span class="tex-math">v_o</span> 的波形，并标出幅度值。（10 分）</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p><span>(a)</span></p>
</div>
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
<p><span>(b)</span></p>
</div>
</div>
</div>

## 四、（16 分）

<div class="exam-body" v-pre>
<p>电路如图所示，晶体管的 <span class="tex-math">\beta = 100</span>，<span class="tex-math">r_{bb'} = 100\,\Omega</span>。（16 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>求电路的 <span class="tex-math">Q</span> 点、<span class="tex-math">\dot{A}_u</span>、<span class="tex-math">R_i</span> 和 <span class="tex-math">R_o</span>；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若电容 <span class="tex-math">C_e</span> 开路，则将引起电路的哪些动态参数发生变化？如何变化？</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</div>

## 五、（10 分）

<div class="exam-body" v-pre>
<p>电路如图所示，分析其反馈组态，并计算出该电路的电压增益 <span class="tex-math">A_{VF} = u_o / u_i</span>。（10 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</div>

## 六、（10 分）

<div class="exam-body" v-pre>
<p>电路如下图所示，<span class="tex-math">\mathrm{T_1}</span>、<span class="tex-math">\mathrm{T_2}</span>、<span class="tex-math">\mathrm{T_3}</span> 的特性完全相同，试求：（10 分）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p><span class="tex-math">I_1</span>、<span class="tex-math">I_2</span> 的值；</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若 <span class="tex-math">I_3 = 0.2\,\mathrm{mA}</span>，则 <span class="tex-math">R_3</span> 应取何值？</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/analog-electronics/2014-spring-final-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</div>

## 七、（16 分）

<div class="exam-body" v-pre>
<p>试设计一减法器，用一个理想运放完成如下运算：<span class="tex-math">u_o = 5u_{i1} - 4u_{i2}</span>，反馈电阻 <span class="tex-math">R_f</span> 选为 <span class="tex-math">20\,\mathrm{k}\Omega</span>，请画出电路图并求出所用电阻的阻值。（16 分）</p>
</div>
