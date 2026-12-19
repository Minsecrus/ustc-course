---
title: "2018 年春季学期操作系统原理与设计期末试卷（回忆版）"
---

# 2018 年春季学期操作系统原理与设计期末试卷（回忆版）

<div class="exam-links">

[下载 PDF（71 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/operating-systems/pdf/2018-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/operating-systems/latex/2018-spring-final/2018-spring-final.tex)

</div>

## 一、填空题（12 空，每空 1%，共 12%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>Fork 3 次创建<span class="blank"></span>个进程？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>操作系统是与硬件紧密结合的程序，从这个角度来看，它是一个<span class="blank"></span>和一个<span class="blank"></span>。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>系统服务的软件接口是<span class="blank"></span>。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>进程通信的两种基本模型：<span class="blank"></span>和<span class="blank"></span>。</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p><span class="blank"></span>技术允许子进程和父进程开始共享同一段内存，只有在修改时子进程才会进行数据复制。</p>
</dd>
<dt><span>（6）</span></dt>
<dd>
<p>如果满足<span class="blank"></span>条件就可以消除竞争条件（race condition）。</p>
</dd>
<dt><span>（7）</span></dt>
<dd>
<p>死锁的四个条件：<span class="blank"></span>，<span class="blank"></span>，<span class="blank"></span>，<span class="blank"></span>。</p>
</dd>
</dl>
</div>

## 二、概念解释题（6 题，每题 2%，共 12%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>多道程序与多任务</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>线程管理方式/模型</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>段错误</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>缺页异常</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>Belady 异常</p>
</dd>
<dt><span>（6）</span></dt>
<dd>
<p><span class="exam-recall-note">（回忆版注：原回忆卷此题空缺）</span></p>
</dd>
</dl>
</div>

## 三、简答题（6 题，每题 4%，共 24%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>操作系统提供哪些服务？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>解释系统调用、API 与操作系统的关系？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>临界区问题解决需要满足的三个条件？</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>文件系统采取连续分配空间有哪些坏处？</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>FAT32 与 EXT2/3 目录文件有何异同？</p>
</dd>
<dt><span>（6）</span></dt>
<dd>
<p>硬链接与软链接有何区别？</p>
</dd>
</dl>
</div>

## 四、解答题（共 52%）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>写出 fork 之后 X 行和 Y 行输出结果。 （5%）</p>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;stdio.h&gt;
#include &lt;unistd.h&gt;
​
#define SIZE 5
​
int nums[SIZE] = {0,1,2,3,4};
​
int main()
{
int i;
pid_t pid;
​
   pid = fork();
​
   if (pid == 0) {
      for (i = 0; i &lt; SIZE; i++) {
         nums[i] *= -i;
         printf(&quot;CHILD: %d &quot;,nums[i]); /* LINE X */
      }
   }
   else if (pid &gt; 0) {
      wait(NULL);
      for (i = 0; i &lt; SIZE; i++)
         printf(&quot;PARENT: %d &quot;,nums[i]); /* LINE Y */
   }
​
   return 0;
}</code></pre>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>根据先到先服务、最近优先、SCAN 算法计算。 （9%）</p>
<p>Suppose that a disk drive has 5,000 cylinders, numbered 0 to 4999. The drive is currently serving a request at cylinder 2150, and the previous request was at cylinder 1805. The queue of pending requests, in FIFO order, is: 2069, 1212, 2296, 2800, 544, 1618, 356, 1523, 4965, and 3681. Starting from the current head position, what is the total distance (in cylinders) that the disk arm moves to satisfy all the pending requests for each of the following disk-scheduling algorithms?</p>
<dl class="exam-list">
<dt><span>a.</span></dt>
<dd>
<p>FCFS</p>
</dd>
<dt><span>b.</span></dt>
<dd>
<p>SSTF</p>
</dd>
<dt><span>c.</span></dt>
<dd>
<p>SCAN</p>
</dd>
</dl>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>阐述如何从根目录访问 <code>\os\files</code> 目录，假设所有 iNode 均未被缓存。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>计算使读取平均时间达到 200 ns 的最大缺页率。</p>
<p>Assume we have a demand-paged memory. It takes 8 milliseconds to service a page fault if an empty page is available or the replaced page is not modified, and 20 milliseconds if the replaced page is modified. Memory access time is 100 nanoseconds. Assume that the page to be replaced is modified 70 percent of the time. What is the maximum acceptable page-fault rate for an effective access time of no more than 200 nanoseconds?</p>
<p>在此基础上，增加一个条件：TLB 命中率 50%。</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>设计写者优先的读者写者问题（第二类读者写者问题）的解决方案。</p>
</dd>
</dl>
</div>
