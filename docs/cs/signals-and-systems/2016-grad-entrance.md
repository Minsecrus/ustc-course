---
title: "2016 年硕士研究生入学考试信号与系统试卷"
---

# 2016 年硕士研究生入学考试信号与系统试卷

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/pdf/2016-grad-entrance.pdf) · [⬇️ 下载 PDF（89 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/signals-and-systems/pdf/2016-grad-entrance.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/latex/2016-grad-entrance/2016-grad-entrance.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/signals-and-systems/raw/2016-grad-entrance.pdf)

</div>

## 一、简答题（每小题 5 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>对于输入输出关系 <span class="tex-math">y[n]=\sum\limits_{k=n-2}^{n+2}x[k]</span> 描述的系统，判断系统的记忆性、线性、时不变性、因果性、稳定性（无需说明理由）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>信号 <span class="tex-math">x(t)</span> 的傅里叶频谱为 <span class="tex-math">X(j\omega)</span>，那么信号 <span class="tex-math">x(t)</span> 的偶分量 <span class="tex-math">x_e(t)</span>、奇分量 <span class="tex-math">x_o(t)</span> 各自的频谱与 <span class="tex-math">X(j\omega)</span> 有什么关系？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对信号 <span class="tex-math">x(t)=[\sin(5\pi t)/(\pi t)]^2</span> 进行采样的奈奎斯特频率 <span class="tex-math">\omega_s</span> 和奈奎斯特间隔 <span class="tex-math">T_s</span> 是多少？</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对于长度为 <span class="tex-math">N</span> 的有限长序列 <span class="tex-math">x[n],\ n=0,1,2,\cdots,N-1</span>，试问对 <span class="tex-math">x[n]</span> 进行 <span class="tex-math">N</span> 点 DFT 运算所得到的序列 <span class="tex-math">X(k)</span> 与 <span class="tex-math">x[n]</span> 的傅里叶频谱 <span class="tex-math">X(e^{j\Omega})</span> 有何关系？对该序列 <span class="tex-math">x[n]</span> 以周期 <span class="tex-math">N</span> 左右无限延拓构成周期序列 <span class="tex-math">\tilde{x}[n]</span>，试问 <span class="tex-math">\tilde{x}[n]</span> 的傅里叶级数系数 <span class="tex-math">F_k</span> 与 <span class="tex-math">X(k)</span> 有何关系？</p>
</dd>
</dl>
</div>

## 二、计算题（每小题 8 分，共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求信号 <span class="tex-math">x(t)=u(t)-u(t-2)</span> 与 <span class="tex-math">y(t)=\cos(\pi t)[u(t)-u(t-2)]</span> 的互相关函数 <span class="tex-math">R_{xy}(t)</span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求频率响应为 <span class="tex-math">H(\omega)=\omega^2/(5-\omega^2+2\mathrm{j}\omega)</span> 的连续时间因果 LTI 系统的单位阶跃响应 <span class="tex-math">s(t)</span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>试求 <span class="tex-math">X(z)=(z^2+1)/(z^2+z-2),\ 1&lt;|z|&lt;2</span> 的逆 Z 变换。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知 <span class="tex-math">X(z)</span> 为序列 <span class="tex-math">x[n]</span> 的 Z 变换，<span class="tex-math">X(z)=Z\{x[n]\}</span>。试求以下序列的 Z 变换，要求用 <span class="tex-math">X(z)</span> 表达：1）<span class="tex-math">x[-n]</span>；2）<span class="tex-math">x^*[n]</span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>差分方程 <span class="tex-math">y[n]-0.5y[n-1]=x[n]</span> 描述一个起始松弛的离散时间系统，试求当输入信号 <span class="tex-math">x[n]=1+(-1)^n,\ -\infty&lt;n&lt;\infty</span> 时系统的输出 <span class="tex-math">y[n]</span>。</p>
</dd>
</dl>
</div>

## 三、（共 15 分）

<div class="exam-body" v-pre>
<p>在长途电话通信中，由于传输线与发射机和接收机阻抗不匹配，会导致信号在接收端和发射端来回地反射，这种传输系统可用一个因果 LTI 系统来模拟，其单位冲激响应 <span class="tex-math tex-display">h(t)=\sum_{k=0}^{\infty}\alpha^{2k+1}\delta(t-T-2kT),</span> 其中，<span class="tex-math">\alpha</span> 和 <span class="tex-math">T</span> 为从发射机到接收机信号的单程传输衰减和传播时间，且 <span class="tex-math">0&lt;\alpha&lt;1</span>。试求：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>该系统的系统函数和收敛域；（3 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>画出该系统及其逆系统的零、极点图，试问它们是全极点系统还是全零点系统？（6 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>试求这个逆系统的单位冲激响应，并写出它的微分方程表示；（3 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>如果只考虑单位冲激响应 <span class="tex-math">h(t)</span> 中的前两项，重做 3 小题。（3 分）</p>
</dd>
</dl>
</div>

## 四、（共 20 分）

<div class="exam-body" v-pre>
<p>图 4.1 所示的连续时间 LTI 系统，其中子系统 5 是图 4.2 所示 RC 积分电路，时间常数 <span class="tex-math">\tau=RC=10</span>（微秒）；已知 <span class="tex-math">h_1(t)=\sin(10\pi t)/(\pi t)</span>， <span class="tex-math tex-display">H_2(\omega)=\begin{cases}\mathrm{e}^{-\mathrm{j}0.2\omega}, &amp; |\omega|&lt;10\pi\\ 0, &amp; |\omega|&gt;10\pi\end{cases},\qquad
h_3(t)=\begin{cases}1/(\pi t), &amp; t\neq 0\\ 0, &amp; t=0\end{cases},\qquad
H_4(\omega)=\begin{cases}-\mathrm{j}, &amp; \omega&gt;0\\ \ \ \mathrm{j}, &amp; \omega&lt;0\end{cases}.</span> 在比较精确的工程近似情况下，试求：</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>整个系统的频率响应 <span class="tex-math">H(j\omega)</span>，概画出它的幅频响应和相频响应波形；（15 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当输入 <span class="tex-math">x(t)=\sum\limits_{l=-\infty}^{\infty}\{u(t-0.4l)-u(t-0.2-0.4l)\}</span> 时，求系统的输出 <span class="tex-math">y(t)</span>。（5 分）</p>
</dd>
</dl>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-grad-entrance-fig-01.svg" alt="图 1" loading="lazy" /></span></td>
<td style="text-align: center;"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-grad-entrance-fig-02.svg" alt="图 2" loading="lazy" /></span></td>
</tr>
<tr>
<td style="text-align: center;"><strong>图 4.1</strong></td>
<td style="text-align: center;"><strong>图 4.2</strong></td>
</tr>
</tbody>
</table>
</div>
</div>

## 五、（共 20 分）

<div class="exam-body" v-pre>
<p>在图 5 所示的离散时间系统中，子系统 <span class="tex-math">H_1(e^{j\Omega})</span> 的单位冲激响应为 <span class="tex-math tex-display">h_1[n]=\frac{\sin(\pi n/3)\sin(\pi n/6)}{\pi n^2}.</span></p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/signals-and-systems/2016-grad-entrance-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p><strong>图 5</strong></p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求整个系统的单位冲激响应 <span class="tex-math">h[n]</span>；（5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>画出整个系统频率响应 <span class="tex-math">H(e^{j\Omega})</span> 的频率响应特性曲线，并判断它是什么类型（低通、高通、带通等）的滤波器；（7 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当系统的输入 <span class="tex-math tex-display">x[n]=\sum_{k=-\infty}^{\infty}\delta[n-2k]\mathrm{e}^{\mathrm{j}k\pi}+\sum_{k=0}^{2}2^{-k}\cos(\pi kn/3)+\sin\left(\frac{(31n-1)\pi}{12}\right)</span> 时，求系统的输出 <span class="tex-math">y[n]</span>。（8 分）</p>
</dd>
</dl>
</div>

## 六、（共 25 分）

<div class="exam-body" v-pre>
<p>微分方程 <span class="tex-math">y''(t)+5y'(t)+6y(t)=x''(t)-3x'(t)+2x(t)</span> 所描述的因果连续时间系统的起始条件为 <span class="tex-math">y(0_-)=1,\ y'(0_-)=-1</span>。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>试求该微分方程所描述的 LTI 系统的系统函数 <span class="tex-math">H(s)</span>，并画出 <span class="tex-math">H(s)</span> 在 <span class="tex-math">s</span> 平面的零极点分布和收敛域；（5 分）</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>给出该 LTI 系统使用积分器等实现的并联型、级联型实现结构；（6 分）</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>画出该 LTI 系统的幅频响应特性曲线和相频响应特性曲线；（6 分）</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>当输入 <span class="tex-math">x(t)=e^{-2t}u(t)</span> 时，试求系统的零输入响应 <span class="tex-math">y_{zi}(t),\ t\geq 0</span>、零状态响应 <span class="tex-math">y_{zs}(t),\ t\geq 0</span>。（8 分）</p>
</dd>
</dl>
</div>

## 七、（共 10 分）

<div class="exam-body" v-pre>
<p>已知一数字系统的系统函数为 <span class="tex-math">H(z)</span>，群延迟为 <span class="tex-math">\tau(\Omega)</span>。试证明： <span class="tex-math tex-display">\tau(\Omega)=-\mathrm{Re}\left\{z\cdot\frac{dH(z)}{dz}\cdot\frac{1}{H(z)}\right\}\bigg|_{z=e^{j\Omega}}</span></p>
</div>
