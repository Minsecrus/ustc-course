---
title: "2021 年操作系统原理与设计期末试卷（回忆版）及参考解答"
---

# 2021 年操作系统原理与设计期末试卷（回忆版）及参考解答

<div class="exam-links">

[试题](/cs/operating-systems/2021-final) / [答案](/cs/operating-systems/2021-final-answers) / **试题+答案** · [下载 PDF（68 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/operating-systems/pdf/2021-final-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/operating-systems/latex/2021-final/2021-final.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-recall-note">（回忆版注：本卷为助教整理的回忆提纲，只记录了各题考点，并附简要答案。原注：答案仅供参考，如果对答案有不同的看法欢迎联系助教（助教手里也没卷子和标答）。）</span></p>
</div>

## 一、填空题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>操作系统定义。</p>
<p><strong>【解答】</strong> 操作系统是一组控制和管理计算机软硬件资源、合理地对各类作业进行调度以及方便用户的程序的集合。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>信号量的类型和作用（题目给出了代码，判断其中信号量类型并说明其作用）。</p>
<p><strong>【解答】</strong> 计数信号量：控制对由有限数量组成的给定资源的访问。</p>
<p>二进制信号量：提供互斥、形成互斥锁，可以处理临界区。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>死锁的条件。</p>
<p><strong>【解答】</strong> 互斥、持有并等待、非抢占、循环等待。</p>
</dd>
</dl>
</div>

## 二、名词解释

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>VFS</p>
<p><strong>【解答】</strong> 是虚拟文件系统，提供一种面向对象的方式来实现文件系统。定义了一个清晰的 VFS 接口，将文件的通用操作和具体实现分开。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>进程基本状态</p>
<p><strong>【解答】</strong> New（创建进程）、Running（进程正在运行）、Waiting（进程在等待资源）、Ready（进程已经就绪，等待 CPU 的调度）、Terminated（进程终止）。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>RAID1</p>
<p><strong>【解答】</strong> 是指磁盘冗余阵列级别为 1 的冗余方案，也即 drive mirroring（镜像）。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>基本 I/O 控制方式</p>
<p><strong>【解答】</strong> 轮询方式、中断方式、DMA（Direct Memory Access）方式、通道。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>page fault</p>
<p><strong>【解答】</strong> 当进程试图调入未调入内存的页时，就会产生页错误。</p>
</dd>
</dl>
</div>

## 三、简答题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>FAT</p>
<p><strong>【解答】</strong> 是指文件分配表，指的是在显式链接分配中用来记录文件所在位置的表格。</p>
</dd>
</dl>
</div>

## 四、计算题

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>磁盘调度：</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>给出一个请求队列，使用 SSTF、SCAN、C-SCAN 调度方式给出磁盘调度的顺序。</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>描述 SSTF、SCAN、C-SCAN 调度的优缺点。</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>从用户态到内核态的具体过程。</p>
<p><strong>【解答】</strong> </p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>保存寄存器状态；</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>CPU 上下文切换；</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>将 CPU 的字段改为内核态，将内核段对应的代码地址写入 PC 寄存器中。</p>
</dd>
</dl>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>银行家算法。</p>
<p><strong>【解答】</strong> 与课后作业的第七章一致。</p>
</dd>
</dl>
</div>

## 五、编程题（基本集中于进程同步这一章）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>银行排队问题：客户进入银行进行排队并在若干个窗口进行服务。</p>
<p><strong>【解答】</strong> 属于双重生产者消费者问题。</p>
</dd>
</dl>
</div>
