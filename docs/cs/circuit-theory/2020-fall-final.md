---
title: "2020 年秋季学期电路基本理论期末试卷"
---

# 2020 年秋季学期电路基本理论期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/pdf/2020-fall-final.pdf) · [⬇️ 下载 PDF（66 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/circuit-theory/pdf/2020-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/latex/2020-fall-final/2020-fall-final.tex) · [🗂️ 原合集（第 9-14 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/raw/circuit-theory-collection-2018-2025.pdf)

</div>

## 一、填空题（每空 3 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1</span></dt>
<dd>
<p>电路如图 1-1 所示，图中电压 <span class="tex-math">U=</span><span class="blank"></span>，电流 <span class="tex-math">I=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2</span></dt>
<dd>
<p>电路如图 1-2 所示，已知耦合电感的耦合系数 <span class="tex-math">k=0.75</span>，则耦合电感的储能为<span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3</span></dt>
<dd>
<p>电路如图 1-3 所示，已知电路的谐振角频率 <span class="tex-math">\omega_0=10^4\,\mathrm{rad/s}</span>，品质因数 <span class="tex-math">Q=10</span>，<br />
则电阻 <span class="tex-math">R=</span><span class="blank"></span>，电感 <span class="tex-math">L=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4</span></dt>
<dd>
<p>电路如图 1-4 所示，当电压源 <span class="tex-math">u_S=\delta(t)\,\mathrm{V}</span> 时，冲激响应 <span class="tex-math">u=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5</span></dt>
<dd>
<p>电路如图 1-5 所示，在工频条件下测得端口电压、电流和功率分别为 <span class="tex-math">100\,\mathrm{V}</span>、<span class="tex-math">5\,\mathrm{A}</span> 和 <span class="tex-math">400\,\mathrm{W}</span>，则电阻 <span class="tex-math">R=</span><span class="blank"></span>，电容 <span class="tex-math">C=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-05.svg" alt="图 5" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>

## 二、计算题（共 76 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1</span></dt>
<dd>
<p>（12 分）电路如图 2-1 所示，求各独立电源发出的功率。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-06.svg" alt="图 6" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2</span></dt>
<dd>
<p>（12 分）电路如图 2-2 所示，电路原处于稳态，<span class="tex-math">t=0</span> 时开关 <span class="tex-math">S</span> 闭合，求换路后电容电压 <span class="tex-math">u_C</span> 的变化规律。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-07.svg" alt="图 7" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>3</span></dt>
<dd>
<p>（12 分）正弦稳态电路如图 2-3 所示，已知电压源 <span class="tex-math">u_S(t)=25\sqrt{2}\cos 5t\,\mathrm{V}</span>。（1）画出电路的相量模型；（2）求电流 <span class="tex-math">i_L(t)</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-08.svg" alt="图 8" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>4</span></dt>
<dd>
<p>（15 分）电路如图 2-4 所示，已知二端口网络 <span class="tex-math">N</span> 的阻抗参数矩阵 <span class="tex-math">Z=\begin{bmatrix}6 &amp; 4\\ 5 &amp; 8\end{bmatrix}\Omega</span>，<span class="tex-math">U_S=18\,\mathrm{V}</span>，<span class="tex-math">R_S=4\Omega</span>。（1）求负载电阻 <span class="tex-math">R_L</span> 为何值时可获得最大功率，求出此最大功率；（2）若 <span class="tex-math">R_L=12\Omega</span>，求此时电压源 <span class="tex-math">U_S</span> 发出的功率。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-09.svg" alt="图 9" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>5</span></dt>
<dd>
<p>（15 分）电路如图 2-5 所示，定义网络函数 <span class="tex-math">H(s)=U(s)/U_S(s)</span>。（1）画出电路的复频域模型，求网络函数 <span class="tex-math">H(s)</span>；（2）若电压源 <span class="tex-math">u_S(t)=50\sqrt{2}\cos 2t\,\mathrm{V}</span>，求正弦稳态响应 <span class="tex-math">u(t)</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-10.svg" alt="图 10" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>6</span></dt>
<dd>
<p>（10 分）电路如图 2-6 所示，网络 <span class="tex-math">N</span> 内仅含线性电阻元件，已知 <span class="tex-math">I_{S1}=2\,\mathrm{A}</span>，<span class="tex-math">I_{S2}=3\,\mathrm{A}</span>。当 <span class="tex-math">I_{S1}</span> 单独作用时，网络 <span class="tex-math">N</span> 吸收的功率为 <span class="tex-math">28\,\mathrm{W}</span>，且此时 <span class="tex-math">U_2=8\,\mathrm{V}</span>；当 <span class="tex-math">I_{S2}</span> 单独作用时，网络 <span class="tex-math">N</span> 吸收的功率为 <span class="tex-math">54\,\mathrm{W}</span>。求：</p>
<p>（1）两个电源同时作用时，每个电源各自发出的功率是多少？</p>
<p>（2）如果把 <span class="tex-math">I_{S1}</span> 换成 <span class="tex-math">8\Omega</span> 电阻，保留 <span class="tex-math">I_{S2}</span>，则 <span class="tex-math">8\Omega</span> 电阻中电流是多少？</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2020-fall-final-fig-11.svg" alt="图 11" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</div>
