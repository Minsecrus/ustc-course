---
title: "2021 年秋季学期理论力学期末试卷（潘海俊班）参考解答"
---

# 2021 年秋季学期理论力学期末试卷（潘海俊班）参考解答

<div class="exam-links">

阅读：[试题](/physics/theoretical-mechanics/2021-fall-final-phj) / **答案** / [试题+答案](/physics/theoretical-mechanics/2021-fall-final-phj-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/pdf/2021-fall-final-phj-answers.pdf) · [⬇️ 下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/physics/theoretical-mechanics/pdf/2021-fall-final-phj-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/latex/2021-fall-final-phj/2021-fall-final-phj.tex) · [🗂️ 原合集（第 4-6 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/theoretical-mechanics-2021-fall-phj-midterm-final.pdf) · [🗂️ 原合集（第 1-2 页）](https://github.com/Minsecrus/ustc-course/blob/main/courses/physics/theoretical-mechanics/raw/theoretical-mechanics-2021-fall-final-answers.pdf)

</div>

<div class="exam-body" v-pre>
<div class="center">
<p>2022 年 1 月 15 日 14:30–16:40（有部分魔改）</p>
</div>
</div>

## 一

<div class="exam-body" v-pre>
<p>（1）由母函数的微分关系： <span class="tex-math tex-display">dF_1(q,Q,t)=p\,dq-P\,dQ+(\tilde H-H)\,dt</span> 易得： <span class="tex-math tex-display">p=\frac{\partial F_1}{\partial q}=\omega q\cot(2\pi Q),\qquad P=-\frac{\partial F_1}{\partial Q}=\pi\omega q^2\csc^2(2\pi Q)</span> 整理后可得相应的正则变换为： <span class="tex-math tex-display">q=\Big(\frac{P}{\pi\omega}\Big)^{1/2}\sin(2\pi Q),\qquad p=\Big(\frac{P\omega}{\pi}\Big)^{1/2}\cos(2\pi Q)</span></p>
<p>（2）新的哈密顿函数为： <span class="tex-math tex-display">\tilde H(Q,P)=\frac{\partial F_1}{\partial t}+H=H\big(q(Q,P),p(Q,P)\big)=\frac{\omega}{2\pi}P\equiv\nu P</span> 其中 <span class="tex-math">\nu\equiv\dfrac{\omega}{2\pi}</span> 为谐振子的频率．</p>
<p>（3）根据哈密顿正则方程有： <span class="tex-math tex-display">\dot Q=\frac{\partial\tilde H}{\partial P}=\nu,\qquad \dot P=-\frac{\partial\tilde H}{\partial Q}=0</span> 积分上两式： <span class="tex-math tex-display">Q(t)=\nu(t-t_0),\qquad P(t)=\text{const.}=\frac{E}{\nu}</span> 代入正则变换，得： <span class="tex-math tex-display">q(t)=a\sin\omega(t-t_0),\qquad p(t)=a\,\omega\cos\omega(t-t_0)</span> 其中 <span class="tex-math">a</span> 为谐振子的振幅，定义为： <span class="tex-math tex-display">a\equiv\frac{\sqrt{2E}}{\omega}</span></p>
</div>

## 二

<div class="exam-body" v-pre>
<p>（1）由泊松定理， <span class="tex-math tex-display">\frac{dG}{dt}=[G,H]=-\frac k2A_{ij}p_ir_j+\frac1{2m}B_{ij}r_ip_j-\frac1mC_{ij}p_ip_j+kC_{ij}r_ir_j=0
\ \Longrightarrow\ \begin{cases}A=\dfrac1mD\\[4pt] B=kD\\[2pt] C^T=-C\end{cases}</span> 即 <span class="tex-math">A,B</span> 必须是成正比的对称矩阵， <span class="tex-math tex-display">B=mkA</span> 并且 <span class="tex-math">C</span> 是反对称矩阵．</p>
<p>（2）<span class="tex-math">G</span> 可以写成 <span class="tex-math tex-display">G=D_{ij}\Big(\frac1{2m}p_ip_j+\frac12kr_ir_j\Big)+\frac12C_{ij}(r_ip_j-r_jp_i)</span> 是 9 个守恒量的线性组合，分别为对称张量 <span class="tex-math tex-display">\frac1{2m}p_ip_j+\frac12kr_ir_j</span> 有 6 个独立分量；以及反对称张量 <span class="tex-math tex-display">r_ip_j-r_jp_i</span> 有 3 个独立分量（是角动量）．</p>
</div>

## 三

<div class="exam-body" v-pre>
<p>（注：参考答案按 <span class="tex-math">H=\dfrac{p^2}{2}+\dfrac1{q^2}</span> 求解．）</p>
<p>（1） <span class="tex-math tex-display">\dot q=\frac{\partial H}{\partial p}=p,\qquad \dot p=-\frac{\partial H}{\partial q}=\frac2{q^3}</span></p>
<p>（2）哈密顿-雅可比方程为 <span class="tex-math tex-display">\frac12\Big(\frac{\partial W}{\partial q}\Big)^2+\frac1{q^2}=P</span> 所以 <span class="tex-math tex-display">S=W-Pt=\int\sqrt{2\Big(P-\frac1{q^2}\Big)}\,dq-Pt</span> 因而 <span class="tex-math tex-display">Q=\frac{\partial S}{\partial P}=\int\frac{dq}{\sqrt{2\big(P-\frac1{q^2}\big)}}-t=\frac{\sqrt{Pq^2-1}}{\sqrt2\,P}-t</span> 利用初始条件得到 <span class="tex-math">P=H=1</span>，<span class="tex-math">Q=0</span>．由此给出 <span class="tex-math tex-display">t=\sqrt{\frac{q^2-1}{2}}</span> 由此得到 <span class="tex-math tex-display">q(t)=\sqrt{1+2t^2}</span></p>
</div>

## 四

## 五

## 六
