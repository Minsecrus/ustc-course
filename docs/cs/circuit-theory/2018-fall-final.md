---
title: "2018 年秋季学期电路基本理论期末试卷（A 卷）"
---

# 2018 年秋季学期电路基本理论期末试卷（A 卷）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/pdf/2018-fall-final.pdf) · [⬇️ 下载 PDF（62 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/circuit-theory/pdf/2018-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原合集（第 1-4 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/raw/circuit-theory-collection-2018-2025.pdf)

</div>

## 一、填空题（每题 5 分，共 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>电路如图 1-1 所示，图中电压 <span class="tex-math">u_1=</span><span class="blank"></span>，<span class="tex-math">u_2=</span><span class="blank"></span>。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span><br />
图 1-1</p>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>电路如图 1-2 所示，当负载电阻 <span class="tex-math">R_L=</span><span class="blank"></span>时可获得最大功率，最大功率为<span class="blank"></span>。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span><br />
图 1-2</p>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>电路如图 1-3 所示，该电路的谐振角频率 <span class="tex-math">\omega_0=</span><span class="blank"></span>，品质因数 <span class="tex-math">Q=</span><span class="blank"></span>。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-03.svg" alt="图 3" loading="lazy" /></span><br />
图 1-3</p>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>电路如图 1-4 所示，当开关 <span class="tex-math">S</span> 断开时，端口等效阻抗 <span class="tex-math">Z_{eq}=</span><span class="blank"></span>；当开关 <span class="tex-math">S</span> 闭合时，端口等效阻抗 <span class="tex-math">Z_{eq}=</span><span class="blank"></span>。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-04.svg" alt="图 4" loading="lazy" /></span><br />
图 1-4</p>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>电路如图 1-5 所示，已知 <span class="tex-math">u_S(t)=40\cos(2t+12.5^\circ)\,\mathrm{V}</span>。则 <span class="tex-math">RC</span> 串联电路的功率因数 <span class="tex-math">\lambda=</span><span class="blank"></span>，电压源 <span class="tex-math">u_S</span> 发出的复功率 <span class="tex-math">\widetilde{S}=</span><span class="blank"></span>。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-05.svg" alt="图 5" loading="lazy" /></span><br />
图 1-5</p>
</div>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>电路如图 1-6 所示，已知网络 <span class="tex-math">N</span> 的网络函数 <span class="tex-math">H(\mathrm{j}\omega)=\dfrac{\dot U_2}{\dot U_1}=\dfrac{1}{3+\mathrm{j}\omega}</span>。则当 <span class="tex-math">u_1(t)=30\sqrt{2}\cos 3t\,\mathrm{V}</span> 时，正弦稳态响应 <span class="tex-math">u_2(t)=</span><span class="blank"></span>；当 <span class="tex-math">u_1(t)=\delta(t)\,\mathrm{V}</span> 时，单位冲激响应 <span class="tex-math">u_2(t)=</span><span class="blank"></span>。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-06.svg" alt="图 6" loading="lazy" /></span><br />
图 1-6</p>
</div>
</dd>
</dl>
</div>

## 二、计算题（每题 14 分，共 70 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>电路如图 2-1 所示，网络 <span class="tex-math">N</span> 为线性含源电阻网络，已知当 <span class="tex-math">I_{S1}=1\,\mathrm{A}</span>，<span class="tex-math">I_{S2}=4\,\mathrm{A}</span> 时，<span class="tex-math">U_1=4\,\mathrm{V}</span>；当 <span class="tex-math">I_{S1}=1\,\mathrm{A}</span>，<span class="tex-math">I_{S2}=0</span> 时，<span class="tex-math">U_1=2\,\mathrm{V}</span>；当 <span class="tex-math">I_{S1}=0</span>，<span class="tex-math">I_{S2}=4\,\mathrm{A}</span> 时，<span class="tex-math">U_1=1\,\mathrm{V}</span>。求当 <span class="tex-math">I_{S1}=2\,\mathrm{A}</span>，<span class="tex-math">I_{S2}=8\,\mathrm{A}</span> 时电压 <span class="tex-math">U_2</span> 的值。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-07.svg" alt="图 7" loading="lazy" /></span><br />
图 2-1</p>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>正弦稳态电路如图 2-2 所示，已知 <span class="tex-math">u_S(t)=8\sqrt{2}\cos 5t\,\mathrm{V}</span>，<span class="tex-math">i_S(t)=4\sqrt{2}\cos 5t\,\mathrm{A}</span>。（1）画出电路的相量模型；（2）求电流 <span class="tex-math">i_1</span>、<span class="tex-math">i_2</span> 和 <span class="tex-math">i</span>。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-08.svg" alt="图 8" loading="lazy" /></span><br />
图 2-2</p>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>电路如图 2-3 所示，电路原处于稳态，<span class="tex-math">t=0</span> 时开关 <span class="tex-math">S</span> 闭合，求换路后电压 <span class="tex-math">u_C</span>。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-09.svg" alt="图 9" loading="lazy" /></span><br />
图 2-3</p>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>电路如图 2-4 所示，电路原处于稳态，<span class="tex-math">t=0</span> 时开关 <span class="tex-math">S</span> 闭合。（1）画出电路的复频域模型；（2）求换路后电感电流 <span class="tex-math">i_L</span>。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-10.svg" alt="图 10" loading="lazy" /></span><br />
图 2-4</p>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>电路如图 2-5 所示，网络 <span class="tex-math">N</span> 为仅含线性电阻的二端口网络，已知当 <span class="tex-math">R\to\infty</span> 时，<span class="tex-math">U_2=7.5\,\mathrm{V}</span>；当 <span class="tex-math">R=0</span> 时，<span class="tex-math">I_1=3\,\mathrm{A}</span>，<span class="tex-math">I_2=-1\,\mathrm{A}</span>。（1）求二端口网络的传输参数矩阵；（2）若电阻 <span class="tex-math">R=3\,\Omega</span>，求电流 <span class="tex-math">I_1</span>。</p>
<div class="center">
<p><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2018-fall-final-fig-11.svg" alt="图 11" loading="lazy" /></span><br />
图 2-5</p>
</div>
</dd>
</dl>
</div>
