---
title: "2017 年春季学期操作系统原理与设计期末试卷（回忆版）"
---

# 2017 年春季学期操作系统原理与设计期末试卷（回忆版）

<div class="exam-links">

[下载 PDF（53 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/operating-systems/pdf/2017-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/operating-systems/latex/2017-spring-final/2017-spring-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：本卷第二至四大题原卷仅记录了题目的考点/题型，未给出具体题干。）</span></p>
<h2 class="unnumbered" id="一填空题1分10">一、填空题（1分*10）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>调用 <code>fork()</code> 三次，将会产生<span class="blank"></span>个子进程。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>抖动是<span class="blank"></span>，原因<span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="blank"></span>技术是一种可以推迟甚至避免复制数据的技术。内核此时并不是复制整个进程空间，而是让父进程和子进程共享同一个副本。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>置换策略有<span class="blank"></span>和<span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>基于 i386 架构的机器启动时首先进入总线为<span class="blank"></span>位的实模式，改变<span class="blank"></span>后，进入<span class="blank"></span>模式。</p>
</dd>
</dl>
<h2 class="unnumbered" id="一名词解释4分5">一、名词解释（4分*5）</h2>
<p><span class="exam-note">（注：原卷此处大题序号重复为“一、”，照录。）</span></p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>cache</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>静态重定位</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>多线程模型</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>system call</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>convoy effect</p>
</dd>
</dl>
</div>

## 二、简答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>操作系统发展的动力有哪些？</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>什么是内部碎片，采取什么措施可以避免产生内部碎片？</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>什么是 bss 段，bss 段清零有什么作用。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>FAT 计算</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>硬件保护的措施是？</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>死锁预防与死锁避免有何异同？</p>
</dd>
</dl>
</div>

## 三、计算题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>磁盘调度SCAN 算法</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>TLB + 两级页表由 EAT 计算缺页率</p>
</dd>
</dl>
</div>

## 四、综合题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>CPU 调度算法间的联系</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>记录型信号量编程题</p>
</dd>
</dl>
</div>
