---
title: "2020 年春季学期微机原理与嵌入式系统期末试卷（A 卷）"
---

# 2020 年春季学期微机原理与嵌入式系统期末试卷（A 卷）

<div class="exam-links">

[下载 PDF（128 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/microcomputer-embedded/pdf/2020-spring-final.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/microcomputer-embedded/latex/2020-spring-final/2020-spring-final.tex)

</div>

## 一、填空题（共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1．</span></dt>
<dd>
<p>冯<span class="tex-math">\cdot</span>诺依曼从逻辑结构上将计算机划分为<span class="blank"></span>、<span class="blank"></span>、<span class="blank"></span>、输入设备和输出设备五大部件．</p>
</dd>
<dt><span>2．</span></dt>
<dd>
<p>在字长 <span class="tex-math">n=8</span> 的计算机中，考虑补码表示法，一个有符号整数 1000 0000b 表示的十进制真值是<span class="blank"></span>，一个无符号整数 1111 1111b 表示的十进制真值是<span class="blank"></span>．</p>
</dd>
<dt><span>3．</span></dt>
<dd>
<p><span class="blank"></span>、<span class="blank"></span>和控制相关冲突会导致指令流水线出现断流．</p>
</dd>
<dt><span>4．</span></dt>
<dd>
<p>常见存储器类型有<span class="blank"></span>、<span class="blank"></span>和光存储器等．</p>
</dd>
<dt><span>5．</span></dt>
<dd>
<p>主存块到 Cache 块的地址映射包括<span class="blank"></span>、<span class="blank"></span>、<span class="blank"></span>三种地址映射方案．</p>
</dd>
<dt><span>6．</span></dt>
<dd>
<p>Cortex-M3 处理器进入异常处理子程序之前需要把<span class="blank"></span>、<span class="blank"></span>、LR、R0~R3、R12 等寄存器的值保护起来．</p>
</dd>
<dt><span>7．</span></dt>
<dd>
<p>常见的 I/O 端口编址方式有<span class="blank"></span>、<span class="blank"></span>两种．</p>
</dd>
<dt><span>8．</span></dt>
<dd>
<p>一个 8 位有符号数“1000 0001b”经符号扩展转换至 16 位有符号数，结果为<span class="blank"></span>．</p>
</dd>
<dt><span>9．</span></dt>
<dd>
<p>总线操作周期一般可以分为：请求及仲裁、<span class="blank"></span>、<span class="blank"></span>及结束等阶段．</p>
</dd>
<dt><span>10．</span></dt>
<dd>
<p>Cortex-M3/M4 中断向量表中保存的是<span class="blank"></span>．</p>
</dd>
</dl>
</div>

## 二、单项选择题（共 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>11．</span></dt>
<dd>
<p>以下属于串行接口的是（）．</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A．I<span class="tex-math">^2</span>C</td>
<td style="text-align: left;">B．PCI</td>
<td style="text-align: left;">C．AHB</td>
<td style="text-align: left;">D．APB</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>12．</span></dt>
<dd>
<p>Cortex-M3 内部的 NVIC 支持（）个外部中断的管理．</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A．127</td>
<td style="text-align: left;">B．128</td>
<td style="text-align: left;">C．240</td>
<td style="text-align: left;">D．255</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>13．</span></dt>
<dd>
<p>Cortex-M3 采用的是以下哪种堆栈（）．</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A．Full Ascending Stack</td>
<td style="text-align: left;">C．Empty Ascending Stack</td>
</tr>
<tr>
<td style="text-align: left;">B．Full Descending Stack</td>
<td style="text-align: left;">D．Empty Descending Stack</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>14．</span></dt>
<dd>
<p>Cortex-M3 处理器中寄存器 R14 代表了（）．</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A．通用寄存器</td>
<td style="text-align: left;">C．程序计数器</td>
</tr>
<tr>
<td style="text-align: left;">B．链接寄存器</td>
<td style="text-align: left;">D．程序状态寄存器</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>15．</span></dt>
<dd>
<p>以下关于 Cortex-M3 描述正确的有（）．</p>
<dl class="exam-list">
<dt><span>A．</span></dt>
<dd>
<p>存储器访问指令只能支持对齐数据传输</p>
</dd>
<dt><span>B．</span></dt>
<dd>
<p>特定的存储器区域可支持位段（Bit-Band，也称作位带）操作</p>
</dd>
<dt><span>C．</span></dt>
<dd>
<p>存放在 SRAM（0x2000 0000 — 0x3FFF FFFF）区的代码是不允许执行的</p>
</dd>
<dt><span>D．</span></dt>
<dd>
<p>Cortex-M3 不会改变代码的执行顺序，因此不需要存储器屏障指令</p>
</dd>
</dl>
</dd>
<dt><span>16．</span></dt>
<dd>
<p>以下关于 T32 指令集寻址方式描述不正确的是（）．</p>
<dl class="exam-list">
<dt><span>A．</span></dt>
<dd>
<p>前变址寻址时，当前操作数地址由基址与偏移加和形成</p>
</dd>
<dt><span>B．</span></dt>
<dd>
<p>后变址寻址时，当前操作数地址即基址寄存器中的数值</p>
</dd>
<dt><span>C．</span></dt>
<dd>
<p>寄存器间接寻址时，把基址寄存器的值与地址偏移量相加得到操作数地址</p>
</dd>
<dt><span>D．</span></dt>
<dd>
<p>立即数寻址时，操作数本身包含在指令中</p>
</dd>
</dl>
</dd>
<dt><span>17．</span></dt>
<dd>
<p>以下关于微型计算机存储器系统描述不正确的是（）．</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A．内存即主存储器</td>
<td style="text-align: left;">C．闪存属于 ROM</td>
</tr>
<tr>
<td style="text-align: left;">B．缓存的访问速度快于闪存</td>
<td style="text-align: left;">D．内存属于 ROM</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>18．</span></dt>
<dd>
<p>以下关于微机和嵌入式系统说法不正确的是（）．</p>
<dl class="exam-list">
<dt><span>A．</span></dt>
<dd>
<p>嵌入式系统的内核小</p>
</dd>
<dt><span>B．</span></dt>
<dd>
<p>嵌入式系统的专用性强</p>
</dd>
<dt><span>C．</span></dt>
<dd>
<p>嵌入式系统针对多任务执行优化</p>
</dd>
<dt><span>D．</span></dt>
<dd>
<p>在通用任务处理方面微机比嵌入式系统有优势</p>
</dd>
</dl>
</dd>
<dt><span>19．</span></dt>
<dd>
<p>以下关于指令周期说法正确的是（）．</p>
<table>
<tbody>
<tr>
<td style="text-align: left;">A．指令周期就是 T 周期（时钟周期）</td>
<td style="text-align: left;">C．时钟频率越高，时钟周期就越长</td>
</tr>
<tr>
<td style="text-align: left;">B．总线周期就是 T 周期（时钟周期）</td>
<td style="text-align: left;">D．CPU 周期也称为总线周期</td>
</tr>
</tbody>
</table>
</dd>
<dt><span>20．</span></dt>
<dd>
<p>以下关于 AHB 说法正确的是（）．</p>
<dl class="exam-list">
<dt><span>A．</span></dt>
<dd>
<p>AHB Lite 支持多主控设备</p>
</dd>
<dt><span>B．</span></dt>
<dd>
<p>AHB 的突发传输不仅支持单个数据的传输，也支持数据块的传输</p>
</dd>
<dt><span>C．</span></dt>
<dd>
<p>AHB 的突发传输在传输开始前必须指定传输数据的长度</p>
</dd>
<dt><span>D．</span></dt>
<dd>
<p>AHB 所传输的数据本身和数据的地址需要在同一个时钟周期推送到总线上</p>
</dd>
</dl>
</dd>
</dl>
</div>

## 三、判断题（共 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>21．</span></dt>
<dd>
<p>Cortex-M3 处理器内核采用了冯诺依曼结构的三级流水线．（）</p>
</dd>
<dt><span>22．</span></dt>
<dd>
<p>Cortex-M3 处理器工作在线程模式下时，代码一定是非特权的．（）</p>
</dd>
<dt><span>23．</span></dt>
<dd>
<p>Cortex-M3 中某些特殊寄存器只有特权访问等级才能访问．（）</p>
</dd>
<dt><span>24．</span></dt>
<dd>
<p>在单主控设备、多从控设备的情形下是不需要总线仲裁的．（）</p>
</dd>
<dt><span>25．</span></dt>
<dd>
<p>AHB 所传输的数据及其地址必须在同一个时钟周期推送到总线上．（）</p>
</dd>
<dt><span>26．</span></dt>
<dd>
<p>冯<span class="tex-math">\cdot</span>诺依曼结构和哈佛结构是两种不同的 ISA．（）</p>
</dd>
<dt><span>27．</span></dt>
<dd>
<p>Cortex-M3 系列处理器支持 Thumb-2 指令集．（）</p>
</dd>
<dt><span>28．</span></dt>
<dd>
<p>Cortex-M3 中 MOV 指令可将数据从一个寄存器送到寄存器的特定位置．（）</p>
</dd>
<dt><span>29．</span></dt>
<dd>
<p>Cortex-M3 中异常的类型号越小，该异常所对应的优先级就越高．（）</p>
</dd>
<dt><span>30．</span></dt>
<dd>
<p>存储器字扩展时，各芯片不同位数据线分别与数据总线 <span class="tex-math">\mathrm{D}_7</span>~<span class="tex-math">\mathrm{D}_0</span> 位并联．（）</p>
</dd>
</dl>
</div>

## 四、简答题（共 24 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>31．</span></dt>
<dd>
<p>作为一种性能指标，MIPS 是否能客观反映计算机的运算速度？为什么？</p>
</dd>
<dt><span>32．</span></dt>
<dd>
<p>简述机器指令、微程序、微指令的联系．</p>
</dd>
<dt><span>33．</span></dt>
<dd>
<p>简要对比 SRAM 和 DRAM．</p>
</dd>
<dt><span>34．</span></dt>
<dd>
<p>为什么 AMBA 总线中没有定义电气特性和机械特性？</p>
</dd>
<dt><span>35．</span></dt>
<dd>
<p>接口电路的输入需要用缓冲器，而输出需要用锁存器．为什么？</p>
</dd>
<dt><span>36．</span></dt>
<dd>
<p>简述 Cortex-M 处理器的中断优先级分组机制．</p>
</dd>
</dl>
</div>

## 五、程序设计题（共 16 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>37．</span></dt>
<dd>
<p>阅读以下代码并回答问题（提示：汇编指令可参考附录 1）．</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: left;">MOV R0，#76</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">MOV R0，#-1</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">CMP R0，R1</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;">MOVH1 R2，#100</td>
<td style="text-align: left;">;①</td>
</tr>
<tr>
<td style="text-align: left;">MOVLS R2，#50</td>
<td style="text-align: left;">;②</td>
</tr>
<tr>
<td style="text-align: left;">LOOP B LOOP</td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
<p><span class="exam-errata">（勘误：原卷“MOVH1”疑为“MOVHI”（附录 1 中条件码助记符为 HI））</span></p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>这段代码的功能是？</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>执行这段代码后 R2 寄存器里完整内容是什么？（注意 R2 位数，写出 16 进制数值）</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>如果代码①和代码②分别改为 <code>MOVGT R2，#100</code> 和 <code>MOVLE R2，#50</code>．那么执行完这段代码后 R2 寄存器里完整内容是什么？（写出 16 进制数值）</p>
</dd>
</dl>
</dd>
<dt><span>38．</span></dt>
<dd>
<p>汇编程序中调用 C 函数实现求两个整数相加的和（汇编程序和 C 函数要有完整代码）．</p>
</dd>
</dl>
</div>

## 六、综合设计题（共 20 分）

<div class="exam-body" v-pre>
<p>在一个 STM32 点亮 LED 的应用中，部分程序代码如附录 2 所示．请回答以下问题．</p>
<dl class="exam-list">
<dt><span>39．</span></dt>
<dd>
<p>简述 GPIO_Configuration 函数对 IO 接口配置的步骤．</p>
</dd>
<dt><span>40．</span></dt>
<dd>
<p>分析该程序，LED 分别连接在哪些 IO 引脚上？请画出一个简明硬件连线图；根据此连线图，当引脚输出高电平时，是点亮还是熄灭 LED？</p>
</dd>
<dt><span>41．</span></dt>
<dd>
<p>分析循环点亮 LED 代码，补充相应的注释①②．</p>
</dd>
<dt><span>42．</span></dt>
<dd>
<p>可以用定时器实现精确循环（点亮）功能．已知系统时钟为 72MHz，采用定时器 TIM2 产生周期为 500ms 的定时时间间隔（控制 LED 的亮灭）．请简述定时器配置的主要步骤，并补充完整定时函数的空余部分③④．</p>
</dd>
</dl>
</div>

## 附录 1：ARM 汇编指令相关信息

<div class="exam-body" v-pre>
<p><strong>CMP 指令</strong></p>
<p>寄存器内数值与立即数比较的汇编语法为“<code>CMP[cond] [q]&lt;Rd&gt;，&lt;Ra&gt;</code>”，该指令将更新标志位 APSR.N、APSR.Z、APSR.C、APSR.V．CMP 指令类似 SUB 指令（如“<code>SUB R2，R1</code>”指令 R2-R1 的结果存入 R2），只不过 CMP 指令仅更新标识位，但不写目的寄存器．</p>
<p><strong>B 指令</strong></p>
<p>跳转指令，其典型汇编语法为“<code>B[cond] &lt;label&gt;</code>”．</p>
<p><strong>T32 指令集的条件码含义</strong></p>
<div class="center">
<p>表 1整数运算时 T32 指令集的条件码含义（仅含部分条件码）<br />
</p>
<table>
<thead>
<tr>
<th style="text-align: center;"><strong>条件码</strong></th>
<th style="text-align: center;"><strong>助记符</strong></th>
<th style="text-align: center;"><strong>含义</strong></th>
<th style="text-align: center;"><strong>APSR 标志位取值</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0000</td>
<td style="text-align: center;">EQ</td>
<td style="text-align: center;">等于</td>
<td style="text-align: center;">Z == 1</td>
</tr>
<tr>
<td style="text-align: center;">0010</td>
<td style="text-align: center;">CS</td>
<td style="text-align: center;">产生了进位</td>
<td style="text-align: center;">C == 1</td>
</tr>
<tr>
<td style="text-align: center;">0100</td>
<td style="text-align: center;">MI</td>
<td style="text-align: center;">负数</td>
<td style="text-align: center;">N == 1</td>
</tr>
<tr>
<td style="text-align: center;">0110</td>
<td style="text-align: center;">VS</td>
<td style="text-align: center;">溢出</td>
<td style="text-align: center;">V == 1</td>
</tr>
<tr>
<td style="text-align: center;">1000</td>
<td style="text-align: center;">HI</td>
<td style="text-align: center;">无符号比较大于</td>
<td style="text-align: center;">C == 1 且 Z == 0</td>
</tr>
<tr>
<td style="text-align: center;">1001</td>
<td style="text-align: center;">LS</td>
<td style="text-align: center;">无符号比较小于等于</td>
<td style="text-align: center;">C == 0 或 Z == 1</td>
</tr>
<tr>
<td style="text-align: center;">1010</td>
<td style="text-align: center;">GE</td>
<td style="text-align: center;">有符号比较大于等于</td>
<td style="text-align: center;">N == V</td>
</tr>
<tr>
<td style="text-align: center;">1011</td>
<td style="text-align: center;">LT</td>
<td style="text-align: center;">有符号比较小于</td>
<td style="text-align: center;">N != V</td>
</tr>
<tr>
<td style="text-align: center;">1100</td>
<td style="text-align: center;">GT</td>
<td style="text-align: center;">有符号比较大于</td>
<td style="text-align: center;">Z == 0 且 N == V</td>
</tr>
<tr>
<td style="text-align: center;">1101</td>
<td style="text-align: center;">LE</td>
<td style="text-align: center;">有符号比较小于等于</td>
<td style="text-align: center;">Z == 1 或 N != V</td>
</tr>
</tbody>
</table>
</div>
</div>

## 附录 2：综合设计题程序代码

<div class="exam-body" v-pre>
<pre><code>void GPIO_Configuration(void)
{
   GPIO_InitTypeDef GPIO_InitStructure;
   GPIO_InitStructure.GPIO_Pin = GPIO_Pin_2 | GPIO_Pin_3;
   GPIO_InitStructure.GPIO_Speed = GPIO_Speed_50MHz;
   GPIO_InitStructure.GPIO_Mode = GPIO_Mode_Out_PP;
   GPIO_Init(GPIOA, &amp;GPIO_InitStructure);
}
//(*\ldots*)
while (1)
{
   /*(*循环点亮*)LED*/
   GPIO_WriteBit(GPIOA, GPIO_Pin2, (BitAction)0x01);  //(*\textcircled{\small 1}*)
   Delay(0xFFFFF);
   GPIO_WriteBit(GPIOA, GPIO_Pin2, (BitAction)0x00);  //(*\textcircled{\small 2}*)
   Delay(0xFFFFF);
   GPIO_WriteBit(GPIOA, GPIO_Pin3, (BitAction)0x01);
   Delay(0xFFFFF);
   GPIO_WriteBit(GPIOA, GPIO_Pin3, (BitAction)0x00);
   Delay(0xFFFFF);
}
//(*\ldots*)
void TIM2_Delay500MS()
{
   TIM_TimeBaseInitTypeDef TIM_TimeBaseStructure;
   RCC_APB | PeriphClockCmd(RCC_APB | Prtiph_TIM2, ENABLE);
   TIM_TimeBaseStructure.TIM_Prescaler = (*\textcircled{\small 3}*);
   TIM_TimeBaseStructure.TIM_Period = (*\textcircled{\small 4}*);
   TIM_TimeBaseStructure.TIM_CounterMode = TIM_CounterMode_Up;
   TIM_TimeBaseInit(TIM2, &amp;TIM_TimeBaseStructure);
   TIM_ClearFlag(TIM2, TIM_FLAG_Update);
   TIM_Cmd(TIM2, ENABLE);
   while (TIM_GetFlagStatus(TIM2, TIM_FLAG_Update) == RESET);
}</code></pre>
<p><span class="exam-errata">（勘误：时钟使能一行原卷如此，疑为 <code>RCC_APB1PeriphClockCmd(RCC_APB1Periph_TIM2, ENABLE);</code>）</span></p>
</div>
