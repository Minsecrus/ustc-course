---
title: "2005 年硕士研究生入学考试信号与系统试卷"
---

# 2005 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/2005-grad-entrance-answers) / [试题+答案](/cs/signals-and-systems/2005-grad-entrance-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2005-grad-entrance.pdf) · [⬇️ 下载 PDF（82 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2005-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2005-grad-entrance/2005-grad-entrance.tex) · [🗂️ 原合集（第 41-53 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-grad-entrance-collection-1997-2006.pdf)

</div>

<div class="exam-body" v-pre>
<p>说明：1. 本试卷共七大题，总共 150 分。2. 请看清每题的要求，特别注意黑体字。若结果是实函数，必须写出实函数表达式；若要求概画出图形的，必须作必要的标注。</p>
<dl class="exam-list">
<dt><span>一、</span></dt>
<dd>
<p>已知当输入信号为 <span class="tex-math">x(t)</span> 时，某连续时间因 LTI 系统的输出信号为 <span class="tex-math">y(t)</span>，<span class="tex-math">x(t)</span> 和 <span class="tex-math">y(t)</span> 的波形如图 1.1 所示。试用<strong>时域方法</strong>求：（共 26 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统的单位<strong>阶跃</strong>响应 <span class="tex-math">s(t)</span>，并概画出 <span class="tex-math">s(t)</span> 的波形；（12 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在系统输入为图 1.2 所示的 <span class="tex-math">x_1(t)</span> 时的输出信号 <span class="tex-math">y_1(t)</span>，并概画出 <span class="tex-math">y_1(t)</span> 的波形。（14 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>二、</span></dt>
<dd>
<p>由差分方程 <span class="tex-math">y[n]-0.5y[n-1]=\sum\limits_{k=0}^{4}\bigl(x[n-k]-2x[n-k-1]\bigr)</span> 和非零起始条件 <span class="tex-math">y[-1]=1</span> 表示的离散时间<strong>因果</strong>系统，当系统输入 <span class="tex-math">x[n]=\delta[n]</span> 时，<strong>试用递推算法求</strong>：（共 16 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统的零状态响应 <span class="tex-math">y_{\mathrm{zs}}[n]</span>（至少计算出前 6 个序列值）；（10 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该系统的零输入响应 <span class="tex-math">y_{\mathrm{zi}}[n]</span>（至少计算出前 4 个序列值）；（6 分）</p>
</dd>
</dl>
</dd>
<dt><span>三、</span></dt>
<dd>
<p>已知连续时间信号 <span class="tex-math">x(t)=\dfrac{\sin[2\pi(10^3t-1)]}{2\pi(t-10^{-3})}\cos(2\pi\times10^6t)</span> 毫安，若它是能量信号，试求其能谱密度函数和它在单位电阻上消耗的能量；若它是功率信号，则求其功率谱密度函数和它在单位电阻上消耗的平均功率。（共 14 分）</p>
</dd>
<dt><span>四、</span></dt>
<dd>
<p>已知 <span class="tex-math">\tilde{x}[n]</span> 是周期为 4 的周期序列，且已知 8 点序列 <span class="tex-math">x[n]=\tilde{x}[n]</span>，<span class="tex-math">0\le n\le7</span>，的 8 点 DFT 系数为：<span class="tex-math">X(0)=X(2)=X(4)=X(6)=1</span>，<span class="tex-math">X(k)=0</span>，其它 <span class="tex-math">k</span>。试求：（共 24 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>周期序列 <span class="tex-math">\tilde{x}[n]</span>，并概画出它的序列图形；（12 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>该周期序列 <span class="tex-math">\tilde{x}[n]</span> 通过单位冲激响应为 <span class="tex-math">h[n]=(-1)^2\dfrac{\sin^2(\pi n/2)}{\pi^2n^2}</span>（原文如此）的数字滤波器后的输出 <span class="tex-math">y[n]</span>，并概画出它的序列图形。（12 分）</p>
</dd>
</dl>
</dd>
<dt><span>五、</span></dt>
<dd>
<p>已知 <span class="tex-math">x(t)</span> 是最高频率为 4 kHz 的连续时间带限信号，（共 24 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若对 <span class="tex-math">x(t)</span> 进行<strong>平顶抽样</strong>获得的已抽样信号 <span class="tex-math">x_{\mathrm{P}}(t)</span> 如图 5 所示，试求由 <span class="tex-math">x_{\mathrm{P}}(t)</span> 恢复出 <span class="tex-math">x(t)</span> 的重构滤波器的频率响应 <span class="tex-math">H_{\mathrm{L}}(\omega)</span>，并概画出其幅频响应和相频响应；（16 分）</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>你在 1 小题求得的重构滤波器为什么不可实现？为实现<strong>无失真</strong>恢复原信号，需对抽样频率和重构滤波器频率响应 <span class="tex-math">H_{\mathrm{L}}(\omega)</span> 作怎样的修改？（8 分）</p>
</dd>
</dl>
</dd>
<dt><span>六、</span></dt>
<dd>
<p>如图 6 的信号流图所示的数字滤波器，试求：（共 22 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>它的系统函数 <span class="tex-math">H(z)</span> 及其收敛域，并画出它用一个一阶全通滤波器和一个 4 阶 FIR 滤波器的<strong>级联</strong>实现的方框图或信号流图；（12 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>概画出该数字滤波器的幅频响应 <span class="tex-math">\bigl|\tilde{H}(\varOmega)\bigr|</span>（或 <span class="tex-math">\bigl|H(\mathrm{e}^{\mathrm{j}\varOmega})\bigr|</span>）。（10 分）</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2005-grad-entrance-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>七、</span></dt>
<dd>
<p>某连续时间实的<strong>因果</strong> LTI 系统的零、极点见图 7，并已知 <span class="tex-math">\displaystyle\int_{0_-}^{\infty}h(t)\,\mathrm{d}t=1.5</span>，其中 <span class="tex-math">h(t)</span> 为该系统的单位冲激响应。试求：（共 24 分）</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>它是什么类型的系统（全通或最小相移系统），并求 <span class="tex-math">h(t)</span>（应为<strong>实函数</strong>）；（14 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>写出它的线性实系数微分方程表示；（2 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>它的<strong>逆系统</strong>的单位冲激响应 <span class="tex-math">h_{\mathrm{I}}(t)</span>，该逆系统是可以实现（即既因果又稳定）的吗？（8 分）</p>
</dd>
</dl>
</dd>
</dl>
</div>
