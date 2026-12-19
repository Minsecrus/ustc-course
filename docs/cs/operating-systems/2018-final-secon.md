---
title: "2018 年操作系统原理与设计期末试卷（secon 整理回忆版）"
---

# 2018 年操作系统原理与设计期末试卷（secon 整理回忆版）

<div class="exam-links">

[下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/operating-systems/pdf/2018-final-secon.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/operating-systems/latex/2018-final-secon/2018-final-secon.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：本卷由 secon 回忆整理，各部分题目不全，多数题只记录了考查内容。最后有两道附加题共 8 分，因此卷面满分 108 分。）</span></p>
</div>

## 第一部分：概念题

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：回忆者称这部分比较简单，抄书即可，但有些反例需要自己想，书和 PPT 都没有；不全，因为脑细胞都死在最后一题上了，记不清了。另称有些反例课上讲过，老师上课挺有意思，信息量比较大，注意记下有用的东西。）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>概念：PCB、FCB、优先级、程序、进程、管程。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>举几个反例，如基于平均周转周期和最大等待时间的调度算法在什么情况下会产生冲突（总共三个）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>内存分配的算法的优劣性。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>地址查找的范围以及与其相关的文件最大大小（有点绕）。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>什么时候多线程不比单线程效率高？</p>
</dd>
</dl>
</div>

## 第二部分：应用题

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：回忆者称这部分更加简单，大部分考的是应用型；依旧不全。）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>用信号量处理一个互斥问题（抄书就行）。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>用 LRU 算法、FIFO 算法、最优算法计算缺页次数，然后比较。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>分析内存的分配如果溢出可能出现的问题，就是当你 copy 了一个长度大于 malloc 的空间的字符串会出现什么样子的问题。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>对局部性进行考察，让你分析一个程序的缺页次数和效率的问题。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>磁盘读写的电梯算法和 FCFS 算法的执行过程。</p>
</dd>
</dl>
</div>

## 第三大题

<div class="exam-body" v-pre>
<p>基于一个比较现实的模型来分析系统的运行模式，本次考试的模型是短时间内的大量并发访问（双十一、世界杯），并以此来分析操作系统的模型。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>一个请求，多个进程处理，如何实现互斥？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>如何采用进程池和连接池来实现效率优化？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（第三、四题）分别问阻塞型进程和非阻塞型进程在处理大量并发请求时的不同表现。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>一个进程执行完后通过线性查找来寻找空闲 socket，这种方式在大量请求时会出什么问题？</p>
</dd>
</dl>
</div>

## 附加题（两题共 8 分）

<div class="exam-body" v-pre>
<p>问两种浏览器服务器模型的执行上的优劣性的原因。</p>
<p><span class="exam-recall-note">（回忆版注：回忆者认为附加题是上面第三大题的综合，其中很多机制在上面都有解释，不难。）</span></p>
</div>
