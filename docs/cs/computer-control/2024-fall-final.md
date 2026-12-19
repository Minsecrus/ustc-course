---
title: "2024 年秋季学期计算机控制基础期末试卷（A 卷）"
---

# 2024 年秋季学期计算机控制基础期末试卷（A 卷）

<div class="exam-links">

[下载 PDF（83 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/computer-control/pdf/2024-fall-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/computer-control/latex/2024-fall-final/2024-fall-final.tex)

</div>

## 一、（10 分）判断题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>[] 1.</span></dt>
<dd>
<p>自动控制是指在有人直接参与的情况下，使机器、设备或生产过程的某个工作状态或参数自动地按照预定的规律运行。</p>
</dd>
<dt><span>[] 2.</span></dt>
<dd>
<p>任意线性系统都可以用传递函数来建模。</p>
</dd>
<dt><span>[] 3.</span></dt>
<dd>
<p>若要求系统的快速性越好，则闭环极点应距离虚轴越远越好。</p>
</dd>
<dt><span>[] 4.</span></dt>
<dd>
<p>线性系统是稳定的，则系统对参考输入信号的跟踪误差渐近趋于零。</p>
</dd>
<dt><span>[] 5.</span></dt>
<dd>
<p>利用伯德图可以方便地得到增益裕度和相角裕度。</p>
</dd>
<dt><span>[] 6.</span></dt>
<dd>
<p>对于二阶系统而言，其开环系统的相角裕度与闭环系统的超调量对应。</p>
</dd>
<dt><span>[] 7.</span></dt>
<dd>
<p>积分控制可以改善系统的动态性能。</p>
</dd>
<dt><span>[] 8.</span></dt>
<dd>
<p>影响闭环系统稳态误差的因素包括开环传递函数和输入信号函数。</p>
</dd>
<dt><span>[] 9.</span></dt>
<dd>
<p>一个线性系统能观性反映的是能否在有限的时间内通过观测输出量，识别出系统的状态。</p>
</dd>
<dt><span>[] 10.</span></dt>
<dd>
<p>采样是将时间上连续的信号转换成时间上离散的脉冲或数字序列的过程；保持是将离散的采样信号恢复到连续信号的过程。</p>
</dd>
</dl>
</div>

## 二、（15 分）选择题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>关于系统状态空间中状态变量的选取，结论正确的是（）。</p>
<dl class="exam-list">
<dt><span>A.</span></dt>
<dd>
<p>选取状态变量是唯一的，其状态变量的个数也是唯一的</p>
</dd>
<dt><span>B.</span></dt>
<dd>
<p>选取状态变量不是唯一的，其状态变量的个数也不是唯一的</p>
</dd>
<dt><span>C.</span></dt>
<dd>
<p>选取状态变量是唯一的，其状态变量的个数不是唯一的</p>
</dd>
<dt><span>D.</span></dt>
<dd>
<p>选取状态变量不是唯一的，其状态变量的个数是唯一的</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>某系统的传递函数为 <span class="tex-math">G(s)=\dfrac{2500}{(s+20)(s^2+10s+125)}</span>。利用主导极点的概念，估算系统的超调量为（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. <span class="tex-math">\approx5\%</span></td>
<td style="text-align: left;">B. <span class="tex-math">\approx20\%</span></td>
<td style="text-align: left;">C. <span class="tex-math">\approx50\%</span></td>
<td style="text-align: left;">D. 没有超调</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>对于一阶环节 <span class="tex-math">G(s)=\dfrac{1}{Ts+1}</span>，当频率为 <span class="tex-math">\omega=\dfrac{1}{T}</span> 时，相角为（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. <span class="tex-math">45^\circ</span></td>
<td style="text-align: left;">B. <span class="tex-math">-45^\circ</span></td>
<td style="text-align: left;">C. <span class="tex-math">90^\circ</span></td>
<td style="text-align: left;">D. <span class="tex-math">-90^\circ</span></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对控制系统的基本要求包括（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. 稳定性</td>
<td style="text-align: left;">B. 快速性</td>
<td style="text-align: left;">C. 准确性</td>
<td style="text-align: left;">D. 以上都是</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>考虑广义被控对象的传递函数为 <span class="tex-math">G(z)=\dfrac{z+0.9}{(z-1)(z-0.9)}</span>，拟采用基于极点配置的直接数字设计实现闭环系统对阶跃输入序列的稳态误差为零。在闭环 <span class="tex-math">Z</span> 传递函数选取中，错误的选取为（）。</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A. <span class="tex-math">W_c(z)=0.3421\dfrac{z+0.9}{z^2-0.4z+0.05}</span></td>
<td style="text-align: left;">B. <span class="tex-math">W_c(z)=\dfrac{1}{z}</span></td>
</tr>
<tr>
<td style="text-align: left;">C. <span class="tex-math">W_c(z)=0.7895\dfrac{z+0.9}{z+0.5}</span></td>
<td style="text-align: left;">D. <span class="tex-math">W_c(z)=\dfrac{0.6661}{z^2-0.4114z+0.07753}</span></td>
</tr>
</tbody>
</table>
</dd>
</dl>
</div>

## 三、（20 分）简答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（6 分）简述开环控制系统与闭环控制系统优缺点。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（4 分）简述增大 PD 控制中的微分项系数对系统性能的影响。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（5 分）简述离散等效设计的设计步骤及其应用限制。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>（5 分）简述计算机控制系统中信号转换过程。</p>
</dd>
</dl>
</div>

## 四、（15 分）

<div class="exam-body" v-pre>
<p>考虑如图 1 所示计算机控制系统。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/computer-control/2024-fall-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p><strong>图 1题四系统</strong></p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>求系统的开环 <span class="tex-math">Z</span> 传递函数；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>当 <span class="tex-math">K=5</span>，<span class="tex-math">T=0.2</span> 时，分析系统的稳定性；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当输入为 <span class="tex-math">r(t)=t^2</span> 时，求系统稳态误差值。</p>
</dd>
</dl>
</div>

## 五、（22 分）

<div class="exam-body" v-pre>
<p>考虑如下系统（可近似描述盘旋直升机纵向运动）。 <span class="tex-math tex-display">\dot x=\begin{bmatrix}-0.4&amp;0&amp;-0.01\\1&amp;0&amp;0\\-1.4&amp;9.8&amp;-0.02\end{bmatrix}x+\begin{bmatrix}6.3\\0\\9.8\end{bmatrix}u,\qquad
y=\begin{bmatrix}0&amp;0&amp;1\end{bmatrix}x</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>确定系统的开环极点；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>确定全状态反馈控制律 <span class="tex-math">u=Kx</span> 将控制极点配置在 <span class="tex-math">-1\pm j1</span> 和 <span class="tex-math">-2</span>；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>为系统设计一个观测器使得观测器极点在 <span class="tex-math">-4\pm j4\sqrt3</span> 和 <span class="tex-math">-8</span>；</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>利用上述设计的反馈增益和观测器确定输出反馈控制器，计算输出反馈控制器（从 <span class="tex-math">y</span> 到 <span class="tex-math">u</span>）的传递函数 <span class="tex-math">C(s)</span>；</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>用后向差分法计算题 4 中 <span class="tex-math">C(s)</span> 的离散等效数字控制器（采样周期 <span class="tex-math">T=0.1</span> 秒）。</p>
</dd>
</dl>
</div>

## 六、（18 分）

<div class="exam-body" v-pre>
<p>考虑如图 2 所示的单位负反馈控制系统。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/computer-control/2024-fall-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p><strong>图 2题六系统</strong></p>
</div>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>采用比例增益 <span class="tex-math">G_c(s)=K</span>。试确定 <span class="tex-math">K</span> 的取值满足闭环系统的相角裕度 <span class="tex-math">\geq45^\circ</span>；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>在满足相角裕度 <span class="tex-math">\geq45^\circ</span> 的前提下，设计合适的滞后补偿器 <span class="tex-math">D(s)</span>，得到滞后控制控制 <span class="tex-math">G_c(s)=KD(s)</span> 使得闭环系统还满足速度误差常数 <span class="tex-math">\geq2</span> 的额外要求。</p>
</dd>
</dl>
</div>
