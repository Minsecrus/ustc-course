---
title: "信号与系统期末试卷（年份不详，部分题目）"
---

# 信号与系统期末试卷（年份不详，部分题目）

<div class="exam-links">

阅读：**试题** / [答案](/cs/signals-and-systems/undated-final-answers) / [试题+答案](/cs/signals-and-systems/undated-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/undated-final.pdf) · [⬇️ 下载 PDF（57 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/undated-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/undated-final/undated-final.tex) · [🗂️ 原合集（第 17-19,30-31 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/signals-and-systems-final-review-2020.pdf)

</div>

<div class="exam-body" v-pre>
<p><em>说明：本卷来源于 2020.6.4 习题课讲解幻灯片，原卷不完整，仅保留了以下几道题（一、3，一、4，一、6，一、7，四），题号沿用原卷编号。</em></p>
</div>

## 一、

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>3.</span></dt>
<dd>
<p>已知信号 <span class="tex-math">x(t)</span> 的傅里叶频谱 <span class="tex-math">X(j\omega)</span> 如图 1.3 所示，试求 <span class="tex-math">x(t)</span>。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/undated-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p>图 1.3</p>
</div>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>差分方程 <span class="tex-math">y[n]-0.5y[n-1]=x[n]</span> 描述一个起始松弛的离散时间系统，试求当输入信号 <span class="tex-math">x[n]=1+(-1)^n</span>，<span class="tex-math">-\infty&lt;n&lt;\infty</span> 时系统的输出 <span class="tex-math">y[n]</span>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>某一个实的连续时间因果稳定系统具有最小相移，其频率响应 <span class="tex-math">H(\omega)</span> 满足关系 <span class="tex-math tex-display">|H(\omega)|^2=\frac{\omega^2+9}{\omega^4+5\omega^2+4},</span> 试求系统函数 <span class="tex-math">H(s)</span>，并概画出零极点图和收敛域。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>已知 <span class="tex-math">x(t)=\dfrac{\sin(\pi t)}{\pi t}</span>，<span class="tex-math">y(t)=\Bigl[\dfrac{\sin(\pi t/2)}{\pi t}\Bigr]^2</span>，求 <span class="tex-math">x(t)</span> 和 <span class="tex-math">y(t)</span> 的互相关函数 <span class="tex-math">R_{xy}(t)</span>。</p>
</dd>
</dl>
</div>

## 四、（20 分）

<div class="exam-body" v-pre>
<p>某一个稳定的 LTI 系统，已知其系统函数 <span class="tex-math">H(z)</span> 的零点为 <span class="tex-math">z_1=-4</span>，<span class="tex-math">z_2=2</span>，极点为 <span class="tex-math">p_1=-0.25</span>，<span class="tex-math">p_2=0.5</span>。而且该系统对于常数序列的放大系数为 <span class="tex-math">-1</span>。试求：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统所对应的差分方程，给出它由一阶系统级联实现的方框图；（4 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>概画该系统的幅频响应特性曲线和相频响应特性曲线；（6 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当输入 <span class="tex-math">x[n]=(0.5)^{n-3}u[n]</span> 时，已知 <span class="tex-math">y[0]=-4</span>，<span class="tex-math">y[-1]=8</span>，求该系统的零输入响应 <span class="tex-math">y_{zi}[n]</span> 和零状态响应 <span class="tex-math">y_{zs}[n]</span>。（10 分）</p>
</dd>
</dl>
</div>
