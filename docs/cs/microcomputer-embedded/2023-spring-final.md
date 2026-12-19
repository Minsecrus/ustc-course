---
title: "2023 年春季学期计算机原理与嵌入式系统期末试卷"
---

# 2023 年春季学期计算机原理与嵌入式系统期末试卷

<div class="exam-links">

[下载 PDF（205 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/microcomputer-embedded/pdf/2023-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/microcomputer-embedded/latex/2023-spring-final/2023-spring-final.tex)

</div>

## 一、填空题（10 分，请直接在试卷上答题）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>当代的 CPU 芯片，往往在单颗处理器芯片内集成冯·诺依曼结构计算机五个基本部件中的<span class="blank"></span>和<span class="blank"></span>。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>使用流水线后，指令执行过程会出现不同类型的相关冲突，其中因程序中分支跳转引起的冲突被称为<span class="blank"></span>。此类冲突产生时，“排空”流水线所带来的延迟被称为<span class="blank"></span>。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>I/O 接口的典型电路中，常包括输入数据（缓存）寄存器、输出数据（缓存）寄存器、<span class="blank"></span>、<span class="blank"></span>等 I/O 端口寄存器。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>Cortex-M3 处理器进入异常处理子程序时，被中断程序中下一条待执行指令的地址常被称为<span class="blank"></span>，而被中断程序的运行环境（如 CPU 内部各类寄存器的内容）常被称为<span class="blank"></span>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>实验过程中，IDE 采用<span class="blank"></span>软件（可进行交叉编译），宿主机通过<span class="blank"></span>仿真器（Debugger）连接实验箱并烧写代码。</p>
</dd>
</dl>
</div>

## 二、单项选择题（36 分，每小题 1.5 分，请试卷首页答题卡上答题）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>6.</span></dt>
<dd>
<p>以下关于 2023H、0010 1111 0010 0001B、2049D 三个数描述正确的有（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>若三个数均为无符号数，则最大的数是 2023H</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>若三个数均为无符号数，则最大的数是 0010 1111 0010 0001B</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>若三个数均为无符号数，则最大的数是 2049D</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>若三个数均为无符号数，则最小的数是 2023H</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>若三个数均为无符号数，则最小的数是 0010 1111 0010 0001B</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>若三个数均为无符号数，则最小的数是 2049D</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、V</td>
<td style="text-align: left;">C) III、IV</td>
<td style="text-align: left;">E) IV、V</td>
</tr>
<tr>
<td style="text-align: left;">B) II、V</td>
<td style="text-align: left;">D) III、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>某位长为 16 的计算机中，带符号整数用补码表示。变量 <span class="tex-math">a</span>、<span class="tex-math">b</span>、<span class="tex-math">c</span>、<span class="tex-math">d</span> 的机器数分别为 7FFEH、0002H、FFFEH、8001H，下列结论中，正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>a+b 运算<u>不</u>会出现溢出</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>a+c 运算<u>不</u>会出现溢出</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>b+c 运算<u>不</u>会出现溢出</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>b+d 运算<u>不</u>会出现溢出</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>c+d 运算<u>不</u>会出现溢出</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、V</td>
<td style="text-align: left;">C) II、III、IV</td>
<td style="text-align: left;">E) III、IV、V</td>
</tr>
<tr>
<td style="text-align: left;">B) I、III、V</td>
<td style="text-align: left;">D) II、III、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已知单精度 float 型数据用 IEEE754 标准（格式参见附录 5）表示。假定变量 <span class="tex-math">x</span> 的类型是 float，<span class="tex-math">x</span> 保存在寄存器中，寄存器值为 F000 0000H 时，<span class="tex-math">x</span> 的值是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) <span class="tex-math">-2^{27}</span></td>
<td style="text-align: left;">C) <span class="tex-math">-2^{96}</span></td>
<td style="text-align: left;">E) <span class="tex-math">-2^{97}</span></td>
</tr>
<tr>
<td style="text-align: left;">B) <span class="tex-math">2^{27}</span></td>
<td style="text-align: left;">D) <span class="tex-math">2^{96}</span></td>
<td style="text-align: left;">F) <span class="tex-math">2^{97}</span></td>
</tr>
</tbody>
</table>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>以下关于微程序控制器中机器指令、微指令、微操作描述正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>每一条机器指令由一段用微指令编成的微程序来解释执行</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>每一条机器指令由一条微指令来执行</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>每一条机器指令的执行可分解为一系列的微操作</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>每一条微指令由一条机器指令来执行</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>一段机器指令组成的程序可由一条微指令来执行</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>每一条微指令由若干条机器指令组成</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II</td>
<td style="text-align: left;">C) II、IIII</td>
<td style="text-align: left;">E) IV、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) I、III</td>
<td style="text-align: left;">D) IV、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
<p><span class="exam-errata">（勘误：选项 C 原文作“II、IIII”，疑为“II、III”或“II、IV”）</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>以下关于计算机体系结构说法正确的有（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>流水线机制能够有效提高 CPI（Cycles Per Instruction）</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>流水线机制能够有效提高 IPC（Instructions Per Cycle）</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>Load/Store 体系更有利于实现流水线</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>RISC 相比 CISC 更有利于实现流水线</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>标量处理器可以使用多条流水线来提升性能</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>超标量处理器可以使用多条流水线来提升性能</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) III、IV、V</td>
<td style="text-align: left;">E) III、V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III、IV</td>
<td style="text-align: left;">D) IV、V、VI</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>若将流水线分成 Fetch、Decode、Read、Execute、WriteBack 五个阶段，以下描述正确的有（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>不同指令的不同阶段可以重叠执行</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>各个阶段都要共用相同的功能部件</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>各个阶段的执行时间最好<u>不</u>相等</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>每个阶段的执行时间应取 5 个阶段执行时间的最小值</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>每个阶段的执行时间应取 5 个阶段执行时间的最大值</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>每个阶段的执行时间应取 5 个阶段执行时间的平均值</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、III</td>
<td style="text-align: left;">C) I、VI</td>
<td style="text-align: left;">E) IV、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) I、IV</td>
<td style="text-align: left;">D) III、IV</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>以下指令序列（指令功能参考附录 4），会导致流水线数据相关的情形包括（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>第 1 条指令为“ADD R0, R1, R2”，第 2 条指令为“ADD R3, R4, R5”</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>第 1 条指令为“ADD R0, R1, R2”，第 2 条指令为“ADD R2, R1, R0”</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>第 1 条指令为“LDR R1, [R0]”，第 2 条指令为“ADD R0, R1, R2”</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>第 1 条指令为“LDR R0, [R1]”，第 2 条指令为“ADD R3, R4, R5”</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>第 1 条指令为“ADD R0, R1, R2”，第 2 条指令为“LDR R1, [R0]”</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>第 1 条指令为“ADD R3, R4, R5”，第 2 条指令为“LDR R1, [R0]”</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) II、III、V</td>
<td style="text-align: left;">E) II、IV、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III、IV</td>
<td style="text-align: left;">D) III、V、VI</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>在多级存储体系中，缓存——主存结构的作用是解决（）问题。</p>
<dl class="exam-list">
<dt><span>A)</span></dt>
<dd>
<p>主存与 CPU 速度不匹配</p>
</dd>
<dt><span>B)</span></dt>
<dd>
<p>主存和辅存速度不匹配</p>
</dd>
<dt><span>C)</span></dt>
<dd>
<p>辅存与 CPU 速度不匹配</p>
</dd>
<dt><span>D)</span></dt>
<dd>
<p>外设与 CPU 速度不匹配</p>
</dd>
<dt><span>E)</span></dt>
<dd>
<p>主存容量不足</p>
</dd>
<dt><span>F)</span></dt>
<dd>
<p>辅存容量不足</p>
</dd>
</dl>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>以下关于缓存（Cache）地址映射方式说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>全相联映射方式的缓存命中率一般会高于直接相联映射方式</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>直接相联映射方式的缓存命中率一般会高于组相联映射方式</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>直接相联映射方式的硬件电路比全相联映射方式要简单</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>组相联映射方式中，Cache 组内的块数一般取值较小（如 16）</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>组相联映射方式中，Cache 的组数目一般取值较小（如 16）</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>实验所用 STM32F407 系列处理器采用了组相联映射方式</p>
</dd>
<dt><span>VII.</span></dt>
<dd>
<p>PC 上所用处理器一般会采用组相联映射方式</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II</td>
<td style="text-align: left;">C) IV、V</td>
<td style="text-align: left;">E) VI、VII</td>
</tr>
<tr>
<td style="text-align: left;">B) III、IV</td>
<td style="text-align: left;">D) V、VI</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>以下关于半导体存储器说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>半导体存储与磁存储、光存储相比，具有体积小、重量轻的优点</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>半导体存储被广泛用于芯片内存储、计算机主存和外存</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>U 盘使用了半导体存储技术</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>硬磁盘（HDD）使用了半导体存储技术</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>现代计算机上的内存条使用了半导体存储技术</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>实验所用 STM32F407 系列芯片使用了半导体存储技术</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) II、III、IV</td>
<td style="text-align: left;">E) IV、V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) I、III、IV</td>
<td style="text-align: left;">D) III、IV、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>以下关于计算机辅存接口说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>早期 PC 往往采用 IDE（Integrated Drive Electronics）和 ATA（Advanced Technology Attachment）连接硬磁盘（HDD）</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>当代 PC 往往采用 SATA 连接硬磁盘（HDD）</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>当代 PC 可以采用 SATA 连接固态磁盘（SSD）</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>当代 MCU 系统往往采用 SATA 连接硬磁盘（HDD）</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>当代 MCU 系统可以采用 SPI 连接外部存储芯片</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>当代 MCU 系统可以采用 I<span class="tex-math">^2</span>C 连接外部存储芯片</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) III、IV、V</td>
<td style="text-align: left;">E) IV、V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) I、IV、VI</td>
<td style="text-align: left;">D) III、IV、VI</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>以下关于计算机总线说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>总线的设计思想是把不同部件均接到一个公共的通道上</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>总线上的设备一般分为总线主设备和总线从设备</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>连接在同一套总线上的所有设备必须按照统一的时钟工作</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>多主设备环境才需要总线仲裁</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>单主设备环境也需要总线仲裁</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>单主设备的总线系统中，总线操作周期可仅包含寻址和数据传输 2 个阶段</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) II、III、IV</td>
<td style="text-align: left;">E) IV、V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) I、II、IV</td>
<td style="text-align: left;">D) III、IV、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>以下关于“地址”描述<u>不</u>正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>地址总线不同信号线对应到地址的不同位</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>一般来说，计算机存储器地址按照字节编码</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>地址可以用来寻址存储器内的存储单元</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>地址<u>不</u>能用来寻址 I/O 端口寄存器</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>缓存（Cache）地址空间和主存地址空间是相同的地址空间</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>虚存空间中的虚拟地址可以转换为物理地址</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II</td>
<td style="text-align: left;">C) III、IV</td>
<td style="text-align: left;">E) V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III</td>
<td style="text-align: left;">D) IV、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>以下关于 AHB 总线描述<u>不</u>正确的有（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>AHB 总线支持多主设备</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>AHB 总线的地址总线和数据总线是复用的</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>AHB 的读数据和写数据复用同一组信号线</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>AHB 总线采用了异步总线时序</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>AHB 中，“驱动地址”和“驱动数据”可构成两级“流水线”操作</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>AHB 总线的读写通道是分离的</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II</td>
<td style="text-align: left;">C) II、III</td>
<td style="text-align: left;">E) IV、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) I、III</td>
<td style="text-align: left;">D) III、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>以下关于 AHB 突发传输描述<u>不</u>正确的有（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>突发传输可以通过 HSIZE[2:0] 指定传输数据块的长度</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>突发传输通过 HTRANS[1:0] 指示传输状态如“SEQ”、“IDLE”等</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>突发传输在传输开始前必须指定传输数据的长度</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>突发传输所传输数据的地址既可以顺序递增也可以循环递增</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>突发传输通过支持数据块的连续传输来提高传输效率</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>WRAP4 类型的突发传输支持的传输数据块长度必须是 4 个字</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II</td>
<td style="text-align: left;">C) III、IV</td>
<td style="text-align: left;">E) III、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III</td>
<td style="text-align: left;">D) IV、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>21.</span></dt>
<dd>
<p>以下关于 Cortex-M3 中断向量表说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>中断向量表缺省是保存在数据（SRAM）区的</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>中断向量表<u>不</u>可以保存在数据（SRAM）区</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>中断向量表缺省是保存在代码（CODE）区的</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>中断向量表中保存的是跳转指令</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>中断向量表中保存的是中断服务子程序的入口地址</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>中断向量表中每个表项占用 4B</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) II、IV、V</td>
<td style="text-align: left;">E) III、V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III、IV</td>
<td style="text-align: left;">D) III、IV、VI</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>22.</span></dt>
<dd>
<p>某基于 Cortex-M4 的计算机，存储空间按照字节编址，那么一个对准存放的 unsigned int 类型临时变量（字数据）可能的起始地址是（）</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">I.</td>
<td style="text-align: left;">0x0000 0000</td>
<td style="text-align: left;">III.</td>
<td style="text-align: left;">0xFF00 0000</td>
<td style="text-align: left;">V.</td>
<td style="text-align: left;">0x2023 0002</td>
</tr>
<tr>
<td style="text-align: left;">II.</td>
<td style="text-align: left;">0x2000 0000</td>
<td style="text-align: left;">IV.</td>
<td style="text-align: left;">0x2022 0004</td>
<td style="text-align: left;">VI.</td>
<td style="text-align: left;">0x2023 0008</td>
</tr>
</tbody>
</table>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) III、IV、V</td>
<td style="text-align: left;">E) IV、V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、IV、VI</td>
<td style="text-align: left;">D) III、V、VI</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>23.</span></dt>
<dd>
<p>以下关于实验所用 STM32F407 系列处理器描述正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>复位后具有非特权访问等级</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>复位后使用主栈指针 MSP</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>具有 Thumb 状态和调试状态两种操作状态</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>具有处理模式和线程模式两种操作模式</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>非特权访问等级可以访问 4GB 空间的各个区域</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>非特权访问等级可以访问所有的寄存器</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) II、III、IV</td>
<td style="text-align: left;">E) II、IV、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) I、II、IV</td>
<td style="text-align: left;">D) II、IV、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>24.</span></dt>
<dd>
<p>以下关于 Cortex-M3/M4 存储器子系统说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>既可以配置为大端模式，也可以配置为小端模式</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>外部 RAM 区用于存放数据，<u>不</u>能存放代码</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>具有 4GB 线性地址空间</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>内置写缓冲，可以提高程序的执行速度</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>地址段 0x0000 0000 <span class="tex-math">\sim</span> 0x0000 FFFF 属于代码（CODE）区</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>处理器读存储器时，存储器系统会检查所访问区域的存储器访问属性</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) II、III、IV</td>
<td style="text-align: left;">E) III、V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) I、II、IV</td>
<td style="text-align: left;">D) II、IV、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>25.</span></dt>
<dd>
<p>以下关于位带（Bit-Band）操作说法正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>存储空间 CODE 区域中有 1MB 位段区被映射为 32MB 位带别名区域</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>存储空间片上外设区域中有 1MB 位段区被映射为 32MB 位带别名区域</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>存储空间片外外设区域中有 1MB 位段区被映射为 32MB 位带别名区域</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>存储空间 SRAM 区域中有 1MB 位段区被映射为 32MB 位段带名区域<span class="exam-errata">（勘误：疑为“位带别名区域”）</span></p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>存储空间外部 RAM 区域中有 1MB 位段区被映射为 32MB 位段带名区域<span class="exam-errata">（勘误：疑为“位带别名区域”）</span></p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>位带操作可以避免“读→修改→写”问题</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II</td>
<td style="text-align: left;">C) III、IV</td>
<td style="text-align: left;">E) V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III</td>
<td style="text-align: left;">D) IV、VI</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>26.</span></dt>
<dd>
<p>以下关于 Cortex-M3/M4 堆栈说法<u>不</u>正确的是（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>具有双栈的结构，有 MSP 和 PSP 两个堆栈指针</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>MSP 和 PSP 的值在初始化程序中进行设置</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>非特权线程模式只能使用 PSP 而<u>不</u>能使用 MSP</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>往栈内放置一个新的数据后，栈指针数值会增加</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>栈空间只能放置在 4GB 空间的 SRAM 区</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>栈空间可以放置在 4GB 空间的任何一个区</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) III、IV、V</td>
<td style="text-align: left;">E) I、V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III、IV</td>
<td style="text-align: left;">D) IV、V、VI</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>27.</span></dt>
<dd>
<p>以下关于 STM32F103 系列处理器时钟描述<u>不</u>正确的有（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>LSE 和 LSI 时钟源是<u>不</u>能与 PLL 配合工作的</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>HSE 和 HSI 时钟源由于时钟频率高，需要从芯片外部输入</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>SYSCLK 既可以由芯片外部时钟源产生，也可以由芯片内部时钟源产生</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>各个定时器的时钟均可由系统时钟 SYSCLK 分频得到</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>独立看门狗模块的时钟可由系统时钟 SYSCLK 分频得到</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>各个 GPIO 端口的时钟可由系统时钟 SYSCLK 分频得到</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II</td>
<td style="text-align: left;">C) II、V</td>
<td style="text-align: left;">E) V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III</td>
<td style="text-align: left;">D) IV、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>28.</span></dt>
<dd>
<p>以下关于“地址”描述正确的有（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>“I/O 端口地址”既可以和存储器地址统一规划，也可以独立规划</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>STM32 处理器中特定的“I/O 端口地址”代表了特定的寄存器</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>STM32 处理器中 USART1 模块 SR 寄存器的地址<u>不</u>属于“I/O 端口地址”</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>STM32 处理器中 GPIOA 模块 ODR 寄存器的地址属于“I/O 端口地址”</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>“I<span class="tex-math">^2</span>C 总线规范中定义的地址”是 I<span class="tex-math">^2</span>C 器件地址</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>“I<span class="tex-math">^2</span>C 总线规范中定义的地址”是 I<span class="tex-math">^2</span>C 器件中 I/O 端口的地址</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II、III</td>
<td style="text-align: left;">C) II、IV、VI</td>
<td style="text-align: left;">E) IV、V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III、IV</td>
<td style="text-align: left;">D) III、IV、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>29.</span></dt>
<dd>
<p>以下关于 STM32F103 单片机 USART 接口说法正确的有（）</p>
<dl class="exam-list">
<dt><span>I.</span></dt>
<dd>
<p>USART 模块既支持异步串行通信，也支持同步串行通信</p>
</dd>
<dt><span>II.</span></dt>
<dd>
<p>USART 模块可以触发中断</p>
</dd>
<dt><span>III.</span></dt>
<dd>
<p>USART 中断的优先级是固定的</p>
</dd>
<dt><span>IV.</span></dt>
<dd>
<p>USART 模块使用前<u>不</u>需要配置引脚复用方式</p>
</dd>
<dt><span>V.</span></dt>
<dd>
<p>USART 模块可通过对数据寄存器 DR 的读/写实现收/发</p>
</dd>
<dt><span>VI.</span></dt>
<dd>
<p>所有 USART 模块均挂接在 APB1 总线上</p>
</dd>
</dl>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) I、II</td>
<td style="text-align: left;">C) III、IV</td>
<td style="text-align: left;">E) V、VI</td>
</tr>
<tr>
<td style="text-align: left;">B) II、III</td>
<td style="text-align: left;">D) IV、V</td>
<td style="text-align: left;">F) ABCDE 均不正确</td>
</tr>
</tbody>
</table>
</dd>
</dl>
<h2 class="unnumbered" id="三判断题14-分打-checkmark-或-times请试卷首页答题卡上答题">三、判断题（14 分，打 <span class="tex-math">\checkmark</span> 或 <span class="tex-math">\times</span>，请试卷首页答题卡上答题）</h2>
<dl class="exam-list">
<dt><span>30.</span></dt>
<dd>
<p>ARM 处理器摒弃了冯·诺依曼结构，均采用哈佛结构设计。</p>
</dd>
<dt><span>31.</span></dt>
<dd>
<p>存储器芯片的地址线和数据线是<u>不</u>可以复用的。</p>
</dd>
<dt><span>32.</span></dt>
<dd>
<p>计算机中缓存地址空间和主存地址空间是相同的地址空间。</p>
</dd>
<dt><span>33.</span></dt>
<dd>
<p>AHB 和 APB 都具备独立的读写数据通道。</p>
</dd>
<dt><span>34.</span></dt>
<dd>
<p>Cortex-M3 处理器流水线的 3 级是指取指令、指令译码、指令执行。</p>
</dd>
<dt><span>35.</span></dt>
<dd>
<p>Cortex-M3 系统中，子优先级高的异常可以打断子优先级低的异常。</p>
</dd>
<dt><span>36.</span></dt>
<dd>
<p>Cortex-M3 系统中，MSP 的值<u>不</u>能设置为 0x0000 0000。</p>
</dd>
<dt><span>37.</span></dt>
<dd>
<p>Cortex-M3 系统中，异常的优先级寄存器只能由特权访问等级代码访问。</p>
</dd>
<dt><span>38.</span></dt>
<dd>
<p>所有 Cortex-M3/M4 的存储器访问指令都支持非对齐的数据传输。</p>
</dd>
<dt><span>39.</span></dt>
<dd>
<p>指令周期指的是 CPU 执行一条指令的时间。</p>
</dd>
<dt><span>40.</span></dt>
<dd>
<p>Cortex-R 处理器利用多处理器锁步（lock-step）技术来提高可靠性。</p>
</dd>
<dt><span>41.</span></dt>
<dd>
<p>STM32F407 系列处理器的每一根外部中断线都各自对应一个不同的中断向量。</p>
</dd>
<dt><span>42.</span></dt>
<dd>
<p>微处理器最小硬件系统一般<u>不</u>包括 SPI、I<span class="tex-math">^2</span>C 模块。</p>
</dd>
<dt><span>43.</span></dt>
<dd>
<p>STM32F103 系列 MCU 只有 16 位的定时器，故看门狗的最大时延是 65536 个 SYSCLK 周期。</p>
</dd>
</dl>
<h2 class="unnumbered" id="四设计及综合题40-分每题-10-分6-题选做-4-题在稿纸上答题">四、设计及综合题（40 分，每题 10 分，<u><strong>6 题选做 4 题</strong></u>，在稿纸上答题）</h2>
<dl class="exam-list">
<dt><span>44.</span></dt>
<dd>
<p>已知图 1 为某 Cortex-M3 系统中总线上数据传输的某个片段。综合运用课程知识，并参考<u><strong>附录 3</strong></u>信息，回答下列问题。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>图 1 所示时序描述的 AHB 传输中数据的传输方向是什么？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>HREADY 信号起什么作用？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>写出数据 B 和数据 C 对应的地址。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>若数据 B 的值为“0x2000 2000”、数据 C 的值为“0x0800 0800”，分析数据 B、数据 C 各有何含义？</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>依据 Cortex-M3 存储空间的区域定义，图 1 中总线操作访问的是哪个存储器区域？并简要说明该区域的主要用途。</p>
</dd>
</dl>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/microcomputer-embedded/2023-spring-final-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
<p><span>图 1某 Cortex-M 系统 AHB 总线上的数据传输片段</span></p>
</div>
</dd>
<dt><span>45.</span></dt>
<dd>
<p>某计算机系统采用 STM32F103ZE 处理器（Cortex-M3，32 根地址线，32 根数据线）。现有数量充足的规格为 1MB<span class="tex-math">\times</span>16 位的 SRAM 芯片，试为该计算机设计一个具有 4MB 容量的片外扩展 SRAM 存储器子系统。（提示：Cortex-M3 定义地址范围 0x6000 0000 <span class="tex-math">\sim</span> 0x9FFF FFFF 是外部 RAM 区域）</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>计算需要该型号 SRAM 芯片的数量。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>画出地址线、数据线和 SRAM 芯片 CS 信号线的连接<u>示意图</u>（无需画出每根信号线和完整芯片，能展示信号连接关系即可）。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>列出该 4MB 存储器的地址范围。</p>
</dd>
</dl>
</dd>
<dt><span>46.</span></dt>
<dd>
<p>某计算机主存地址空间大小为 256 MB，按字节编址。指令 Cache 和数据 Cache 分离，均有 8 个 Cache 行，每个 Cache 行（cache line）大小为 64B，数据 Cache 采用直接相联映射方式。现有两个功能相同的程序 1 和程序 2，其伪代码如下所示。</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">程序 1</th>
<th style="text-align: left;">程序 2</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><pre data-xleftmargin="0pt" data-aboveskip="-0.6\baselineskip" data-belowskip="0pt"><code>int a[64][64];
int sum_array1() {
    int i, j, sum=0;
    for(i=0; i&lt;64; i++)
        for(j=0; j&lt;64; j++)
            sum += a[i][j];
    return sum;
}</code></pre></td>
<td style="text-align: left;"><pre data-xleftmargin="0pt" data-aboveskip="-0.6\baselineskip" data-belowskip="0pt"><code>int a[64][64];
int sum_array2() {
    int i, j, sum=0;
    for(j=0; j&lt;64; j++)
        for(i=0; i&lt;64; i++)
            sum += a[i][j];
    return sum;
}</code></pre></td>
</tr>
</tbody>
</table>
</div>
<p>假定 int 类型数据用 32 位补码表示；程序编译时 i，j，sum 分配在寄存器中；数组 a 按行优先方式存放，其首地址为 20D。回答下列问题，要求<u>说明理由</u>或<u>给出计算过程</u>。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>每个 Cache 行的 Tag 信息需要多少位？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>若不考虑用于 Cache 一致性维护和替换算法的控制位，则数据 Cache 的总容量（含 Tag 等信息）为多少？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>数组元素 a[0][31] 和 a[2][1] 各自所在的主存块对应的 Cache 行号分别是多少？（Cache 行号从 0 开始）</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p><u>定性说明</u>哪个程序的执行时间更短？</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>计算程序 1 的数据访问命中率（写出表达式即可）。</p>
</dd>
</dl>
</dd>
<dt><span>47.</span></dt>
<dd>
<p>已知实验所用 STM32F407 实验箱上用拨动开关 DIP0 硬件连接如图 2 所示。拟设计的程序功能为：读取拨动开关 DIP0 状态（不接地时 PE4==1、接地时 PE4==0），通过 USART 串口模块发送所读取的状态值。部分代码如附录 2 所示。请结合课程知识、实验和附录 2 信息，回答以下问题。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>代码行①所定义的 GPIOE_BASE 的值是什么？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>代码行②所定义的 GPIOE 端口输入数据寄存器 IDR 的地址是什么？</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p><u>定性说明</u>代码行③的功能。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p><u>定性说明</u>代码行④的功能。</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p><u>定性说明</u>代码行⑤的功能。</p>
</dd>
<dt><span>（6）</span></dt>
<dd>
<p>代码行⑥从哪个地址获取数据并赋值给变量 ui_dip0_value。</p>
</dd>
<dt><span>（7）</span></dt>
<dd>
<p>代码行⑦和代码行⑧分别访问了 USART 模块的状态寄存器 SR 的 TXE 和 RXNE 标志位，解释这 2 个标志位的含义。</p>
</dd>
</dl>
</dd>
<dt><span>48.</span></dt>
<dd>
<p>在实验所用 STM32F407 实验箱上用拨动开关 DIP0/DIP1 控制 LED0/LED1 亮灭。硬件连接如图 2 所示。拟设计的程序功能为：拨动开关 DIP0/DIP1 由不接地（PE4==1/PE5==1）拨动至接地（PE4==0/PE5==0）时，触发中断来实现 LED0 和 LED1 亮灭切换。部分代码如附录 1 所示。请结合课程知识，分析附录 1 代码，回答以下问题。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/microcomputer-embedded/2023-spring-final-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
<p><span>图 2实验箱的 I/O 引脚连接示意图</span></p>
</div>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>根据附录 3 表 1 关于 GPIO 寄存器的描述，解释代码行①和②的含义。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>简要说明 main() 函数所实现的功能。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>修改 EXTI9_5_IRQHandler() 函数代码，实现如下功能：在 DIP0 接地（PE4==0）时保持原有功能，而 DIP0 不接地时点亮 LED0 并熄灭 LED1。</p>
</dd>
<dt><span>（4）</span></dt>
<dd>
<p>如果要修改附录 1 代码，实现如下功能：DIP0 拨动至接地（PE4==0）时，触发 EXTI4；在 EXTI4 中断服务子程序中熄灭 LED0 和 LED1；EXTI4 可以打断前述 EXTI5 中断服务。<u>定性说明</u>需要对附录 1 代码做哪些<strong>修改或补充</strong>。</p>
</dd>
<dt><span>（5）</span></dt>
<dd>
<p>若希望程序执行更节能，可对 main() 函数做哪些<strong>修改或补充</strong>？<u>定性说明</u>即可。</p>
</dd>
</dl>
</dd>
<dt><span>49.</span></dt>
<dd>
<p>图 3 所示为某 MCU 与外设的串行数据传输过程，SCLK 为同步时钟，SID 为数据。RW 为数据传送方向控制：H 表示数据从外设到 MCU，L 表示数据从 MCU 到外设。RS 为数据类型选择：H 表示数据是显示内容，L 表示数据是控制指令。D7<span class="tex-math">\sim</span>D4 为字节数据的高 4 位，D3<span class="tex-math">\sim</span>D0 为字节数据的低 4 位。传输过程中，只有在时钟线 SCLK 拉低时，数据线 SID 上的数据才允许变化，在时钟线 SCLK 高电平时，SID 上的数据必须保持稳定（不能变化）。</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/microcomputer-embedded/2023-spring-final-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
<p><span>图 3LCD12864 的串行数据传输过程</span></p>
</div>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>根据图 3 所示数据传输示意图，发送一个字节数据，实际帧数据有多少字节？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>假设 SCLK 和 SID 已定义好对应引脚的位带（Bit-Band）操作，即代码“SCLK=1”会在 SCLK 信号线输出“1”，“SID=0”会在 SID 信号线输出“0”；可调用的延时函数为 delay_us(int N)。<strong>编写实现数据串行发送一个字节的函数 SendByte。</strong></p>
<pre><code>typedef unsigned char u8;
void SendByte(u8 byte)
{
    .......//补充代码
}</code></pre>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>已知该外设某条指令编码为 0x01，写出 MCU 发该指令操作的代码（调用函数 SendByte 实现）。</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 附录 1：中断相关代码（main.c）

<div class="exam-body" v-pre>
<pre><code>//此处略去头文件信息
#define LED0_IsOn()     GPIO_ReadInputDataBit(GPIOG,GPIO_Pin_10)//读取 PG10
void LED0_Config (void) ;
void KEY0_Config(void) ;
void EXTI_Config (void) ;
void NVIC_Config (void) ;
​
int main (void)
{
    LED0_Config ( ) ;
    KEY0_Config ( ) ;
    EXTI_Config ( ) ;
    NVIC_Config ( ) ;
    while (1) ;
}
​
void EXTI_Config (void)
{
    EXTI_InitTypeDef EXTI_InitStructure;
    RCC_APB2PeriphClockCmd(RCC_APB2Periph_SYSCFG, ENABLE);
    SYSCFG_EXTILineConfig(EXTI_PortSourceGPIOE, GPIO_PinSource5);
    EXTI_InitStructure.EXTI_Line= EXTI_Line5;
    EXTI_InitStructure.EXTI_Mode= EXTI_Mode_Interrupt;
    EXTI_InitStructure.EXTI_Trigger=EXTI_Trigger_Falling;
    EXTI_InitStructure.EXTI_LineCmd= ENABLE;
    EXTI_Init(&amp;EXTI_InitStructure) ;
}
​
void NVIC_Config (void)
{
    NVIC_InitTypeDef NVIC_InitStructure;
    NVIC_PriorityGroupConfig (NVIC_PriorityGroup_1) ;
    NVIC_InitStructure.NVIC_IRQChannel= EXTI9_5_IRQn;
    NVIC_InitStructure.NVIC_IRQChannelPreemptionPriority= 0;
    NVIC_InitStructure.NVIC_IRQChannelSubPriority= 1;
    NVIC_InitStructure.NVIC_IRQChannelCmd= ENABLE;
    NVIC_Init ( &amp;NVIC_InitStructure) ;
}
void LED0_Config (void)
{
    GPIO_InitTypeDef GPIO_InitStructure;
    RCC_AHB1PeriphClockCmd(RCC_AHB1Periph_GPIOE | RCC_AHB1Periph_GPIOG, ENABLE);
    GPIO_InitStructure.GPIO_Pin = GPIO_Pin_11 | GPIO_Pin_10;
    GPIO_InitStructure.GPIO_Mode = GPIO_Mode_OUT;
    GPIO_InitStructure.GPIO_OType = GPIO_OType_PP;
    GPIO_InitStructure.GPIO_Speed = GPIO_Speed_50MHz;
    GPIO_InitStructure.GPIO_PuPd = GPIO_PuPd_UP;
    GPIO_Init(GPIOG, &amp;GPIO_InitStructure);
}
​
void KEY0_Config (void)
{
    GPIO_InitTypeDef GPIO_InitStructure;
    RCC_AHB1PeriphClockCmd(RCC_AHB1Periph_GPIOE, ENABLE);
    GPIO_InitStructure.GPIO_Pin    = GPIO_Pin_4 | GPIO_Pin_5;
    GPIO_InitStructure.GPIO_Mode = GPIO_Mode_IN;
    GPIO_InitStructure.GPIO_Speed = GPIO_Speed_100MHz;
    GPIO_InitStructure.GPIO_PuPd = GPIO_PuPd_UP;
    GPIO_Init (GPIOE, &amp;GPIO_InitStructure) ;
}
​
void EXTI9_5_IRQHandler (void)
{
    if (EXTI_GetITStatus (EXTI_Line5) != RESET)
        {
            if (LED0_IsOn())
                GPIOG-&gt;BSRR = 0x0C000000      //@\cnum{1}@
            else
                GPIOG-&gt;BSRR = 0x00000C00;     //@\cnum{2}@
            EXTI_ClearITPendingBit (EXTI_Line5) ;
        }
}
​
void EXTI4_IRQHandler (void)
{
}</code></pre>
<p><span class="exam-errata">（勘误：代码行①末尾缺分号，保留原样）</span></p>
</div>

## 附录 2：USART 相关代码（stm32f4xx.h、main.c）

<div class="exam-body" v-pre>
<p><strong>ST 官方库文件 stm32f4xx.h 代码片段</strong></p>
<pre><code>#define PERIPH_BASE          ((uint32_t)0x40000000)
#define AHB1PERIPH_BASE      (PERIPH_BASE + 0x00020000)
#define GPIOE_BASE           (AHB1PERIPH_BASE + 0x1000) //@\cnum{1}@
#define GPIOE                ((GPIO_TypeDef *) GPIOE_BASE)
​
typedef struct
{
  __IO uint32_t MODER;      /*Address offset: 0x00 */
  __IO uint32_t OTYPER;     /*!Address offset: 0x04 */
  __IO uint32_t OSPEEDR;    /*!Address offset: 0x08 */
  __IO uint32_t PUPDR;      /*!Address offset: 0x0C */
  __IO uint32_t IDR;        /*!Address offset: 0x10 */
  __IO uint32_t ODR;        /*!Address offset: 0x14 */
  __IO uint16_t BSRRL;      /*!Address offset: 0x18 */
  __IO uint16_t BSRRH;      /*! Address offset: 0x1A */
  __IO uint32_t LCKR;       /*!Address offset: 0x1C */
  __IO uint32_t AFR[2];     /*!Address offset: 0x20-0x24 */
} GPIO_TypeDef;</code></pre>
<p><strong>main.c</strong></p>
<pre><code>#include &quot;stm32f10x.h&quot;
​
#define BITBAND(addr, bitnum)  ((addr &amp; 0xF0000000)+0x2000000+((addr &amp;0xFFFFF)&lt;&lt;5)+(bitnum&lt;&lt;2))
#define MEM_ADDR(addr)         *((volatile unsigned long  *)(addr))
#define BIT_ADDR(addr, bitnum) MEM_ADDR(BITBAND(addr, bitnum))
#define GPIOE_IDR_Addr         (GPIOE_BASE+16) //@\cnum{2}@
#define GPIOE_ODR_Addr         (GPIOE_BASE+20)
#define PEin(n)                BIT_ADDR(GPIOE_IDR_Addr,n) //@\cnum{3}@
#define PEout(n)               BIT_ADDR(GPIOE_ODR_Addr,n)
​
void GPIOD_Config(void)
{
    GPIO_InitTypeDef GPIO_InitStructure;
    RCC_AHB1PeriphClockCmd(RCC_AHB1Periph_GPIOD,ENABLE); //@\cnum{4}@
    GPIO_PinAFConfig(GPIOD,GPIO_PinSource5,GPIO_AF_USART2);
    GPIO_PinAFConfig(GPIOD,GPIO_PinSource6,GPIO_AF_USART2); //@\cnum{5}@
    GPIO_InitStructure.GPIO_Pin = GPIO_Pin_5 | GPIO_Pin_6;
    GPIO_InitStructure.GPIO_Mode = GPIO_Mode_AF;
    GPIO_InitStructure.GPIO_Speed = GPIO_Speed_50MHz;
    GPIO_InitStructure.GPIO_OType = GPIO_OType_PP;
    GPIO_InitStructure.GPIO_PuPd = GPIO_PuPd_NOPULL;
    GPIO_Init(GPIOD,&amp;GPIO_InitStructure);
}
​
int main (void)
{
    unsigned int ui_dip0_value = 0;
    unsigned char uc_send_ch = 0;
    unsigned char uc_recv_ch = 0;
    GPIOD_Config() ;
    //GPIOE 初始化代码，此处略去
    //USART2 初始化代码，此处略去
    while (1) {
        ui_dip0_value = PEin(4); //@\cnum{6}@
        uc_send_ch = ui_dip0_value;//unsigned int 类型转换为 unsigned char
        if(USART_GetFlagStatus(USART1,USART_FLAG_TXE)==SET) //@\cnum{7}@
            USART_SendData (USART2, uc_send_ch); //向 USART2 发送数据
        if (USART_GetFlagStatus (USART2, USART_FLAG_RXNE) !=RESET) //@\cnum{8}@
            uc_recv_ch = USART_ReceiveData(USART2); //从 USART2 接收数据
    }
}</code></pre>
</div>

## 附录 3：STM32F407 系列 MCU 相关信息

<div class="exam-body" v-pre>
<div class="center">
<p><span>表 1STM32F407 的 GPIO_BSRR 寄存器位定义</span></p>
<table>
<thead>
<tr>
<th style="text-align: center;">31</th>
<th style="text-align: center;">30</th>
<th style="text-align: center;">29</th>
<th style="text-align: center;">28</th>
<th style="text-align: center;">27</th>
<th style="text-align: center;">26</th>
<th style="text-align: center;">25</th>
<th style="text-align: center;">24</th>
<th style="text-align: center;">23</th>
<th style="text-align: center;">22</th>
<th style="text-align: center;">21</th>
<th style="text-align: center;">20</th>
<th style="text-align: center;">19</th>
<th style="text-align: center;">18</th>
<th style="text-align: center;">17</th>
<th style="text-align: center;">16</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">BR15</td>
<td style="text-align: center;">BR14</td>
<td style="text-align: center;">BR13</td>
<td style="text-align: center;">BR12</td>
<td style="text-align: center;">BR11</td>
<td style="text-align: center;">BR10</td>
<td style="text-align: center;">BR9</td>
<td style="text-align: center;">BR8</td>
<td style="text-align: center;">BR7</td>
<td style="text-align: center;">BR6</td>
<td style="text-align: center;">BR5</td>
<td style="text-align: center;">BR4</td>
<td style="text-align: center;">BR3</td>
<td style="text-align: center;">BR2</td>
<td style="text-align: center;">BR1</td>
<td style="text-align: center;">BR0</td>
</tr>
<tr>
<td style="text-align: center;">15</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">13</td>
<td style="text-align: center;">12</td>
<td style="text-align: center;">11</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">8</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">4</td>
<td style="text-align: center;">3</td>
<td style="text-align: center;">2</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">BS15</td>
<td style="text-align: center;">BS14</td>
<td style="text-align: center;">BS13</td>
<td style="text-align: center;">BS12</td>
<td style="text-align: center;">BS11</td>
<td style="text-align: center;">BS10</td>
<td style="text-align: center;">BS9</td>
<td style="text-align: center;">BS8</td>
<td style="text-align: center;">BS7</td>
<td style="text-align: center;">BS6</td>
<td style="text-align: center;">BS5</td>
<td style="text-align: center;">BS4</td>
<td style="text-align: center;">BS3</td>
<td style="text-align: center;">BS2</td>
<td style="text-align: center;">BS1</td>
<td style="text-align: center;">BS0</td>
</tr>
</tbody>
</table>
</div>
<p>GPIO_BSRR[31:16]BRy: Port x reset bit y (y=0..15)<br />
BRy 为 1，表示 Port x 的输出数据寄存器（ODRx）的 y 位置 0，即 Port x 的 y 位输出 0<br />
GPIO_BSRR[15:0]BSy: Port x set bit y (y=0..15)<br />
BSy 为 1，表示 Port x 的输出数据寄存器（ODRx）的 y 位置 1，即 Port x 的 y 位输出 1</p>
<div class="center">
<div class="minipage">
<p><span>表 2STM32F407 系列 MCU 的中断向量表（部分）</span></p>
<table>
<thead>
<tr>
<th style="text-align: left;">Position</th>
<th style="text-align: left;">Priority</th>
<th style="text-align: left;">Type of priority</th>
<th style="text-align: left;">Acronym</th>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Address</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">-</td>
<td style="text-align: left;">-</td>
<td style="text-align: left;">-</td>
<td style="text-align: left;">-</td>
<td style="text-align: left;">Reserved</td>
<td style="text-align: left;">0x0000_0000</td>
</tr>
<tr>
<td style="text-align: left;">-</td>
<td style="text-align: left;"><span class="tex-math">-3</span></td>
<td style="text-align: left;">fixed</td>
<td style="text-align: left;">Reset</td>
<td style="text-align: left;">Reset</td>
<td style="text-align: left;">0x0000_0004</td>
</tr>
<tr>
<td style="text-align: left;">-</td>
<td style="text-align: left;">6</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">SysTick</td>
<td style="text-align: left;">System tick timer</td>
<td style="text-align: left;">0x0000_003C</td>
</tr>
<tr>
<td style="text-align: left;">0</td>
<td style="text-align: left;">7</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">WWDG</td>
<td style="text-align: left;">Window Watchdog interrupt</td>
<td style="text-align: left;">0x0000_0040</td>
</tr>
<tr>
<td style="text-align: left;">10</td>
<td style="text-align: left;">17</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">EXTI4</td>
<td style="text-align: left;">EXTI Line0 interrupt</td>
<td style="text-align: left;">0x0000_0068</td>
</tr>
<tr>
<td style="text-align: left;">23</td>
<td style="text-align: left;">30</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">EXTI9_5</td>
<td style="text-align: left;">EXTI Line[9:5] interrupts</td>
<td style="text-align: left;">0x0000_009C</td>
</tr>
<tr>
<td style="text-align: left;">28</td>
<td style="text-align: left;">35</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">TIM2</td>
<td style="text-align: left;">TIM2 global interrupt</td>
<td style="text-align: left;">0x0000_00B0</td>
</tr>
<tr>
<td style="text-align: left;">37</td>
<td style="text-align: left;">44</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">USART1</td>
<td style="text-align: left;">USART1 global interrupt</td>
<td style="text-align: left;">0x0000_00D4</td>
</tr>
<tr>
<td style="text-align: left;">38</td>
<td style="text-align: left;">45</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">USART2</td>
<td style="text-align: left;">USART2 global interrupt</td>
<td style="text-align: left;">0x0000_00D8</td>
</tr>
<tr>
<td style="text-align: left;">39</td>
<td style="text-align: left;">46</td>
<td style="text-align: left;">settable</td>
<td style="text-align: left;">USART3</td>
<td style="text-align: left;">USART3 global interrupt</td>
<td style="text-align: left;">0x0000_00DC</td>
</tr>
</tbody>
</table>
<p><span class="exam-errata">（勘误：表 2 中 EXTI4 的 Description 原文作 EXTI Line0 interrupt，应为 EXTI Line4 interrupt）</span></p>
</div>
</div>
</div>

## 附录 4：ARM 汇编指令相关信息

<div class="exam-body" v-pre>
<p><strong>ADD 指令</strong><br />
加法指令，典型语法是“<strong>ADD Rd, Rn, Rm</strong>”，该指令将 Rn+Rm 的结果存入 Rd。</p>
<p><strong>LDR 指令</strong><br />
从存储器读取字数据至寄存器。典型语法为“<strong>LDR Rd, [Rn, #offset]</strong>”，该指令从存储器位置 Rn+offset 读取一个字存入寄存器 Rd。若指定操作数选址方式为前变址寻址（从位置 Rn+offset 读取一个字，更新 Rn 为 Rn+offset），其典型语法为“<strong>LDR Rd, [Rn, #offset]!</strong>”。若指定操作数选址方式为后变址寻址（从位置 Rn 读取一个字，更新 Rn 为 Rn+offset），其典型语法为“<strong>LDR Rd, [Rn], #offset</strong>”。</p>
</div>

## 附录 5：数的表示方法

<div class="exam-body" v-pre>
<p><strong>补码</strong><br />
数值 <span class="tex-math">x</span> 的补码记为 <span class="tex-math">[x]_{\text{补}}</span>，假设机器字长为 <span class="tex-math">n</span> 位，那么数值 <span class="tex-math">x</span> 的补码定义如下： <span class="tex-math tex-display">[x]_{\text{补}}=\begin{cases}
x, &amp; 0\le x\le 2^{n-1}-1\\
2^n-|x|, &amp; -2^{n-1}\le x\le 0
\end{cases}</span></p>
<p><strong>浮点数</strong><br />
在国际电气和电子工程师协会 IEEE-754 标准中，32 位浮点数的格式如下：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/microcomputer-embedded/2023-spring-final-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<p><span class="tex-math">S</span> 位是 1 bit 符号位，<span class="tex-math">e</span> 是 8 bit 阶码（隐含基数为 2），<span class="tex-math">M</span> 是 23 bit 的尾数。IEEE-754 规定，上述格式所表示浮点数的真值为 <span class="tex-math">(-1)^S\times 2^{e-127}\times(1+M)</span>。</p>
</div>
