---
title: "2022 年春季学期电路基本理论期末试卷"
---

# 2022 年春季学期电路基本理论期末试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/pdf/2022-spring-final.pdf) · [⬇️ 下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/circuit-theory/pdf/2022-spring-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/latex/2022-spring-final/2022-spring-final.tex) · [🗂️ 原合集（第 15-20 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/circuit-theory/raw/circuit-theory-collection-2018-2025.pdf)

</div>

## 一、填空题（每空 3 分，共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>电路如图 1-1 所示，已知电压 <span class="tex-math">u_1=30\,\mathrm{V}</span>，则电阻 <span class="tex-math">R_1=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span><br />
<span>图 1-1</span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>电路如图 1-2 所示，网络 <span class="tex-math">N</span> 为线性含源电阻网络，已知 <span class="tex-math">u_S=10\,\mathrm{V}</span> 时，<span class="tex-math">u=3\,\mathrm{V}</span>；<span class="tex-math">u_S=20\,\mathrm{V}</span> 时，<span class="tex-math">u=4\,\mathrm{V}</span>。求当 <span class="tex-math">u_S=40\,\mathrm{V}</span> 时，<span class="tex-math">u=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-02.svg" alt="图 2" loading="lazy" /></span><br />
<span>图 1-2</span></div>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>电路如图 1-3 所示，已知自感 <span class="tex-math">L_1=L_2=1.5\,\mathrm{mH}</span>，互感 <span class="tex-math">M=0.5\,\mathrm{mH}</span>。则端口等效电感 <span class="tex-math">L_{ab}=</span><span class="blank"></span>，互感元件的耦合系数 <span class="tex-math">k=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-03.svg" alt="图 3" loading="lazy" /></span><br />
<span>图 1-3</span></div>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>电路如图 1-4 所示，列出理想变压器时域形式的端口电压电流方程：</p>
<p><span class="blank"></span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-04.svg" alt="图 4" loading="lazy" /></span><br />
<span>图 1-4</span></div>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>电路如图 1-5 所示，已知一阶 <span class="tex-math">RC</span> 电路的零输入响应 <span class="tex-math">u=8e^{-t/\tau}\,\mathrm{V},\ t\geq 0</span>；<span class="tex-math">i=20e^{-t/\tau}\,\mu\mathrm{A},\ t&gt;0</span>；电容的初始储能为 <span class="tex-math">16\,\mu\mathrm{J}</span>。则该电路的时间常数 <span class="tex-math">\tau=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-05.svg" alt="图 5" loading="lazy" /></span><br />
<span>图 1-5</span></div>
</div>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>电路如图 1-6 所示，已知电压源 <span class="tex-math">u_S(t)=10\sqrt{2}\cos 1000t\,\mathrm{V}</span>，若改变电阻 <span class="tex-math">R_L</span> 时，电流 <span class="tex-math">i</span> 不变，则电容 <span class="tex-math">C=</span><span class="blank"></span>，电流 <span class="tex-math">i=</span><span class="blank"></span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-06.svg" alt="图 6" loading="lazy" /></span><br />
<span>图 1-6</span></div>
</div>
</dd>
</dl>
</div>

## 二、计算题（共 76 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（12 分）电路如图 2-1 所示，求各独立电源发出的功率。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-07.svg" alt="图 7" loading="lazy" /></span><br />
<span>图 2-1</span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（12 分）电路如图 2-2 所示，已知电压源有效值相量 <span class="tex-math">\dot U_S=4\angle 0^\circ\,\mathrm{V}</span>。求电压源发出的有功功率。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-08.svg" alt="图 8" loading="lazy" /></span><br />
<span>图 2-2</span></div>
</div>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（12 分）电路如图 2-3 所示，（1）画出电路的相量模型；（2）求网络函数 <span class="tex-math">H(\mathrm{j}\omega)=\dot U_2/\dot U_1</span>；（3）若 <span class="tex-math">u_1(t)=10\sqrt{2}\cos 2t\,\mathrm{V}</span>，求正弦稳态响应 <span class="tex-math">u_2(t)</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-09.svg" alt="图 9" loading="lazy" /></span><br />
<span>图 2-3</span></div>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（15 分）电路如图 2-4 所示，（1）求图(a)一端口网络的戴维南等效电路；（2）若将图(a)与图(b)接在一起，已知 <span class="tex-math">C=0.1\,\mathrm{F}</span>，<span class="tex-math">L=1\,\mathrm{H}</span>，求电容、电感在直流稳态时各自储存的能量。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-10.svg" alt="图 10" loading="lazy" /></span><br />
<span>图 2-4</span></div>
</div>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>（15 分）图 2-5 所示电路为零状态，已知 <span class="tex-math">i_S(t)=3\delta(t)\,\mathrm{A}</span>。（1）画出电路的复频域模型；（2）求冲激响应 <span class="tex-math">u_C(t)</span> 和 <span class="tex-math">i_L(t)</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-11.svg" alt="图 11" loading="lazy" /></span><br />
<span>图 2-5</span></div>
</div>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>（10 分）电路如图 2-6 所示，图(a)电路中，二端口网络 <span class="tex-math">N</span> 内仅含线性电阻。已知输入电阻 <span class="tex-math">R_i=\left(8-\dfrac{64}{R_L+10}\right)\Omega</span>，<span class="tex-math">R_L</span> 为任意电阻。（1）求二端口网络的 <span class="tex-math">A</span> 参数；（2）若将此二端口网络接成图(b)电路，已知 <span class="tex-math">i_L(0_-)=0</span>，<span class="tex-math">t=0</span> 时断开开关 <span class="tex-math">S</span>，求换路后电流 <span class="tex-math">i_L(t)</span> 的变化规律。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/circuit-theory/2022-spring-final-fig-12.svg" alt="图 12" loading="lazy" /></span><br />
<span>图 2-6</span></div>
</div>
</dd>
</dl>
</div>
