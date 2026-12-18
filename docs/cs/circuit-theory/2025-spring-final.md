---
title: "2025 年春季学期电路基本理论期末试卷"
---

# 2025 年春季学期电路基本理论期末试卷

<div class="exam-links">

[下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/circuit-theory/pdf/2025-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/latex/2025-spring-final/2025-spring-final.tex)

</div>

## 一、填空题（每空 3 分，共 27 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1</span></dt>
<dd>
<p>电路如图 1-1 所示，此单口网络的诺顿等效电路参数 <span class="tex-math">I_{SC}=</span><span class="blank"></span>，<span class="tex-math">G_i=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2025-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2</span></dt>
<dd>
<p>电路如图 1-2 所示，<span class="tex-math">6\,\mathrm{V}</span> 电压源单独作用时电流 <span class="tex-math">I=</span><span class="blank"></span>；<br />
<span class="tex-math">6\,\mathrm{A}</span> 电流源单独作用时 <span class="tex-math">I=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2025-spring-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3</span></dt>
<dd>
<p>电路如图 1-3 所示，已知电压源有效值相量 <span class="tex-math">\dot{U}_S=10\angle 30^\circ\,\mathrm{V}</span>，当理想变压器的变比 <span class="tex-math">n=</span><span class="blank"></span>，<span class="tex-math">8\Omega</span> 电阻可获得最大功率 <span class="tex-math">P_{\max}=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2025-spring-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4</span></dt>
<dd>
<p>电路如图 1-4 所示，已知 <span class="tex-math">i_S=\mathrm{e}^{-10t}\,\mathrm{A}</span>，则电压 <span class="tex-math">u_1=</span><span class="blank"></span>；<span class="tex-math">u_2=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2025-spring-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5</span></dt>
<dd>
<p>电路如图 1-5 所示，电路原处于稳态，<span class="tex-math">t=0</span> 时断开开关 <span class="tex-math">S</span>，则在 <span class="tex-math">0{+}</span> 时刻，<span class="tex-math">\left.\dfrac{\mathrm{d}i_L}{\mathrm{d}t}\right|_{0+}=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2025-spring-final-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 二、计算题（共 73 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1</span></dt>
<dd>
<p>（12 分）电路如图 2-1 所示，求各受控电源发出的功率。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2025-spring-final-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2</span></dt>
<dd>
<p>（10 分）工频正弦电流电路如图 2-2 所示，已知电路消耗的总功率 <span class="tex-math">P=2000\,\mathrm{W}</span>，求元件参数 <span class="tex-math">R_1</span>、<span class="tex-math">R_2</span> 和 <span class="tex-math">L</span>。（注：电压表、电流表读数均为有效值）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2025-spring-final-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3</span></dt>
<dd>
<p>（10 分）电路如图 2-3 所示，网络 <span class="tex-math">N</span> 为对称二端口网络，已知当 <span class="tex-math">R_L\to\infty</span> 时，<span class="tex-math">I_1=2\,\mathrm{A}</span>，<span class="tex-math">U_2=4\,\mathrm{V}</span>，试求：（1）二端口网络的传输参数矩阵；（2）<span class="tex-math">R_L</span> 取多大时，<span class="tex-math">U_2=2\,\mathrm{V}</span>？</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2025-spring-final-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4</span></dt>
<dd>
<p>（14 分）电路如图 2-4 所示，电路原处于稳态，<span class="tex-math">t=0</span> 时开关 <span class="tex-math">S</span> 闭合，求换路后电压 <span class="tex-math">u_C(t)</span> 和 <span class="tex-math">u_1(t)</span> 的变化规律。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2025-spring-final-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5</span></dt>
<dd>
<p>（14 分）电路如图 2-5 所示，电路原处于稳态，<span class="tex-math">t=0</span> 时开关 <span class="tex-math">S</span> 断开。（1）画出电路的复频域模型；（2）求换路后电流 <span class="tex-math">i(t)</span> 的变化规律。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2025-spring-final-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>6</span></dt>
<dd>
<p>（13 分）若图 2-6 所示电路的网络函数 <span class="tex-math tex-display">H(\mathrm{j}\omega)=\frac{\dot{U}_2}{\dot{U}_1}=H_0\,\frac{\mathrm{j}\dfrac{\omega_0}{Q}\,\omega}{-\omega^2+\mathrm{j}\dfrac{\omega_0}{Q}\,\omega+{\omega_0}^2}\,,</span> 试求：（1）<span class="tex-math">\omega_0</span>（结果用 <span class="tex-math">R_1</span>、<span class="tex-math">R_2</span>、<span class="tex-math">C_1</span>、<span class="tex-math">C_2</span> 表示）；</p>
<p>（2）若 <span class="tex-math">R_1=R_2=R</span>，<span class="tex-math">C_1=C_2=C</span>，求 <span class="tex-math">Q</span> 和 <span class="tex-math">H_0</span> 的值。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2025-spring-final-fig-11.svg" alt="图 11" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
