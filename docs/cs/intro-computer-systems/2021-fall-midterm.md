---
title: "2021 年秋季学期计算机系统概论期中试卷"
---

# 2021 年秋季学期计算机系统概论期中试卷

<div class="exam-links">

[下载 PDF（61 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/intro-computer-systems/pdf/2021-fall-midterm.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/intro-computer-systems/latex/2021-fall-midterm/2021-fall-midterm.tex)

</div>

## PART A: Short answers (20 points)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>A1</span></dt>
<dd>
<p>(3 points): Add the two hexadecimal 2’s complement integers below:</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: right;">x985</td>
</tr>
<tr>
<td style="text-align: right;"><u><span class="tex-math">+</span>x4123</u></td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>A2</span></dt>
<dd>
<p>(3 points): The result of adding two floating point numbers x7F800000 and xFF800000.</p>
</dd>
<dt><span>A3</span></dt>
<dd>
<p>(3 points): I need a memory that contains a total of 4G Bytes. If the size of instruction or the data stored in each memory location is 32-bit, what are the address space and the addressability of the memory?</p>
</dd>
<dt><span>A4</span></dt>
<dd>
<p>(3 points): What’s the largest positive normalized number that <strong><em>can be represented</em></strong> using the 32-bit IEEE floating point number?</p>
</dd>
<dt><span>A5</span></dt>
<dd>
<p>(3 points): What’s the smallest positive integer that a <strong><em>normalized</em></strong> floating point number with <span class="tex-math">n</span>-bit fraction <strong><em>cannot represent</em></strong>? Assume the number of bit of the <strong><em>exponent</em></strong> is large enough.</p>
</dd>
<dt><span>A6</span></dt>
<dd>
<p>(5 points): Consider the following LC-3 instruction (x3500 is the address where the instruction is located):</p>
<div class="center">
<p>x3500LD R5,<span class="blank"></span> ; we want to load register R5 with the value x2BFF</p>
</div>
<p>Where could the value x2BFF be stored in memory? Please give the memory address range.</p>
</dd>
</dl>
</div>

## PART B: Digital Logic Structures (29 points)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>B1</span></dt>
<dd>
<dl class="exam-list">
<dt><span>i)</span></dt>
<dd>
<p>(4 points) Prove that NOR is logically complete.</p>
</dd>
<dt><span>ii)</span></dt>
<dd>
<p>(4 points) Implement 2-4 decoder use only NOR and NOT gates.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/intro-computer-systems/2021-fall-midterm-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
</dd>
</dl>
</dd>
<dt><span>B2</span></dt>
<dd>
<p>(10 points): Rock/paper/scissors（石头/布/剪刀）is a two-person game which most of you played in your childhood. During each round of the game, the two players simultaneously form one of three SHAPES (rock, paper, or scissors) with an outstretched arm. If one player shows rock and the other shows scissors, the player showing rock wins (since rock crushes scissors). Similarly paper covers rock, and scissors cuts paper. If both players choose the same shape, the round ends in a draw（平局）. The players continue to play rounds as long as they wish to play the game.</p>
<p>Zhang San has devised a strategy for rock/paper/scissors. The strategy is as follow:</p>
<dl class="exam-list">
<dt><span>•</span></dt>
<dd>
<p>He always plays “scissors” in the first round.</p>
</dd>
<dt><span>•</span></dt>
<dd>
<p>He plays the same shape again unless he lost the last three rounds. In that case, he plays the shape his opponent played in the previous round.</p>
</dd>
</dl>
<p><strong>Your job:</strong> Construct a finite state machine for what Zhang San should play in the current round. The input is the shape that his opponent plays in the current round. On your finite state machine designate “rock” as “R”, “paper” as “P”, and “scissors” as “S”.</p>
<p><strong>Note:</strong> Your finite state machine will not provide any signals to designate the winner or loser of a round. It will also not designate when the players stop playing the game.</p>
<p><strong>Hint:</strong> If Zhang San plays the same shape as his opponent, the round ends in a draw (i.e., Zhang San did not lose that round).</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/intro-computer-systems/2021-fall-midterm-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
</dd>
<dt><span>B3</span></dt>
<dd>
<p>(11 points) Shown below is a transistor circuit, having four inputs (A, B, C, D) and one output (out). Also shown is the truth table for this circuit. The gates of some of the transisors are not labeled, and the outputs of some of the input combinations in the truth table are not shown.</p>
<p><strong>Your job:</strong> Complete the transistor diagram by labeling the missing inputs to the gates, and by adding the missing outputs to the truth table. Every input combination produces an ouput of either 0 or 1. The result will be a transistor diagram and the truth table describing its behavior.</p>
<div class="center">
<div class="minipage">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/intro-computer-systems/2021-fall-midterm-fig-03.svg" alt="图 3" loading="lazy" /></span></div>
</div>
<div class="minipage">
<table>
<thead>
<tr>
<th style="text-align: center;">A</th>
<th style="text-align: center;">B</th>
<th style="text-align: center;">C</th>
<th style="text-align: center;">D</th>
<th style="text-align: center;">OUT</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
</div>
</dd>
</dl>
</div>

## PART C: The Von Neumann Model (20 points)

<div class="exam-body" v-pre>
<p>For the following question, refer to the LC-3 Von Neumann Model below. The current PC and register file is provided, and the LC-3 computer is about to perform a FETCH.</p>
<dl class="exam-list">
<dt><span>C1</span></dt>
<dd>
<p>(4 points) The data in memory locations x3080, x3081 and x3082 are indicated in hexadecimal on the diagram. For each data word shown in memory, translate them into LC-3 assembly language.</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">Address</th>
<th style="text-align: left;">LC-3</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">x3080</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: center;">x3081</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: center;">x3082</td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>C2</span></dt>
<dd>
<p>(16 points) In the diagram below, the LC-3 is about to start the instruction cycle for the instruction at x3080. Update the diagram to reflect the state of the machine after the execution of <strong>three</strong> full instruction cycles (before fetch the forth instruction). Clearly denote the final values in the following components within the diagram below.</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/intro-computer-systems/2021-fall-midterm-fig-04.svg" alt="图 4" loading="lazy" /></span></div>
</div>
<dl class="exam-list">
<dt><span>i)</span></dt>
<dd>
<p>(4 points) Register File</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">Component</th>
<th style="text-align: left;">R0</th>
<th style="text-align: left;">R1</th>
<th style="text-align: left;">R2</th>
<th style="text-align: left;">R3</th>
<th style="text-align: left;">R4</th>
<th style="text-align: left;">R5</th>
<th style="text-align: left;">R6</th>
<th style="text-align: left;">R7</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Value(Hex)</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>ii)</span></dt>
<dd>
<p>(4 points) IR and PC</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">Component</th>
<th style="text-align: left;">IR</th>
<th style="text-align: left;">PC</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Value(Hex)</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>iii)</span></dt>
<dd>
<p>(4 points) MAR and MDR</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">Component</th>
<th style="text-align: left;">MAR</th>
<th style="text-align: left;">MDR</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Value(Hex)</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
</dd>
<dt><span>iv)</span></dt>
<dd>
<p>(4 points) Memory</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;">Address</th>
<th style="text-align: left;">x3080</th>
<th style="text-align: left;">x3081</th>
<th style="text-align: left;">x3082</th>
<th style="text-align: left;">x3083</th>
<th style="text-align: left;">x3084</th>
<th style="text-align: left;">x3085</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">Value(Hex)</td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
<td style="text-align: left;"></td>
</tr>
</tbody>
</table>
</div>
</dd>
</dl>
</dd>
</dl>
</div>

## PART D: The LC-3 (30 points)

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>D1.</span></dt>
<dd>
<p>(5 points) The code below is an program to multiply two positive integers in R1 and R2 respectively. The result is written into R0.</p>
<div class="center">
<table>
<tbody>
<tr>
<td style="text-align: left;">x3000</td>
<td style="text-align: center;">0101 0000 0010 0000</td>
<td style="text-align: left;">AND R0 <span class="tex-math">\leftarrow</span> R0, #0</td>
</tr>
<tr>
<td style="text-align: left;">x3001</td>
<td style="text-align: center;">0001 0010 0111 1111</td>
<td style="text-align: left;">ADD R1 <span class="tex-math">\leftarrow</span> R1, #-1</td>
</tr>
<tr>
<td style="text-align: left;">x3002</td>
<td style="text-align: center;">0000 1000 0000 0010</td>
<td style="text-align: left;">BRnx3005</td>
</tr>
<tr>
<td style="text-align: left;">x3003</td>
<td style="text-align: center;">0001 0000 1000 0000</td>
<td style="text-align: left;">ADD R0 <span class="tex-math">\leftarrow</span> R2, R0</td>
</tr>
<tr>
<td style="text-align: left;">x3004</td>
<td style="text-align: center;">0000 1111 1111 1100</td>
<td style="text-align: left;">BRnzp x3001</td>
</tr>
<tr>
<td style="text-align: left;">x3005</td>
<td style="text-align: center;">1111 0000 0010 0101</td>
<td style="text-align: left;">HALT</td>
</tr>
</tbody>
</table>
</div>
<p>What results will be stored in R0 if we replace the instruction in x3003 with <strong><em>ADD R0 <span class="tex-math">\boldsymbol{\leftarrow}</span> R0, R1</em></strong>? Use R1 or R2 to represent your answer.</p>
</dd>
<dt><span>D2.</span></dt>
<dd>
<p>(5 points) The LC-3 ISA contains an instruction LDR. After the instruction is decoded, the following operations (called micro-instructions) are carried out to complete the processing of the LDR instruction:</p>
<blockquote>
<p>MAR <span class="tex-math">\leftarrow</span> BaseR + SEXT(Offset6) ; set up the memory address<br />
MDR <span class="tex-math">\leftarrow</span> Memory[MAR] ; read mem at BaseR + offset<br />
DR <span class="tex-math">\leftarrow</span> MDR ; load DR</p>
</blockquote>
<p>We want to add a new instruction <strong><em>MOVE DR, SR</em></strong> that would copy <strong><em>the data</em></strong> in memory location whose address is in SR and store it into the memory location whose address is in DR. What sequence of microinstructions of <strong><em>MOVE</em></strong>, following the decode operation, would be?</p>
</dd>
<dt><span>D3.</span></dt>
<dd>
<p>(20 points) The program starts at x3000 and compares two numbers that are stored in x3100 and x3101 respectively, and it puts the larger number in R1. If the numbers are equal, then R1 is set equal to 0. The program only uses R1, R2, R3, and R4, and all these registers are initialized with 0.</p>
<dl class="exam-list">
<dt><span>i)</span></dt>
<dd>
<p>(10 points) Fill in the remaining entries in the program.</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">Address</th>
<th style="text-align: center;">Instruction</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">x3000</td>
<td style="text-align: center;">0010 0100 1111 1111</td>
</tr>
<tr>
<td style="text-align: center;">x3001</td>
<td style="text-align: center;">0010 <span class="blank"></span> <span class="blank"></span> <span class="blank"></span></td>
</tr>
<tr>
<td style="text-align: center;">x3002</td>
<td style="text-align: center;">1001 1000 1111 1111</td>
</tr>
<tr>
<td style="text-align: center;">x3003</td>
<td style="text-align: center;">0001 <span class="blank"></span> <span class="blank"></span> <span class="blank"></span></td>
</tr>
<tr>
<td style="text-align: center;">x3004</td>
<td style="text-align: center;">0001 0011 0000 0010</td>
</tr>
<tr>
<td style="text-align: center;">x3005</td>
<td style="text-align: center;">0000 <span class="blank"></span> <span class="blank"></span> <span class="blank"></span></td>
</tr>
<tr>
<td style="text-align: center;">x3006</td>
<td style="text-align: center;">0000 1000 0000 0001</td>
</tr>
<tr>
<td style="text-align: center;">x3007</td>
<td style="text-align: center;">0000 0010 0000 0010</td>
</tr>
<tr>
<td style="text-align: center;">x3008</td>
<td style="text-align: center;"><span class="blank"></span> <span class="blank"></span> <span class="blank"></span> <span class="blank"></span></td>
</tr>
<tr>
<td style="text-align: center;">x3009</td>
<td style="text-align: center;">0000 1110 0000 0001</td>
</tr>
<tr>
<td style="text-align: center;">x3010</td>
<td style="text-align: center;"><span class="blank"></span> <span class="blank"></span> <span class="blank"></span> <span class="blank"></span></td>
</tr>
<tr>
<td style="text-align: center;">x3011</td>
<td style="text-align: center;">1111 0000 0010 0101</td>
</tr>
</tbody>
</table>
</div>
<p><span class="exam-errata">（勘误：按十六进制顺序，x3009 之后的 x3010、x3011 疑应为 x300A、x300B）</span></p>
</dd>
<dt><span>ii)</span></dt>
<dd>
<p>(10 points) Assume the value in address x3100 is x1001 and the value in x3101 is x0090. Please fill in the remaining entries in the following table.</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"></th>
<th style="text-align: center;"><strong>IR</strong></th>
<th style="text-align: center;"><strong>MAR</strong></th>
<th style="text-align: center;"><strong>MDR</strong></th>
<th style="text-align: center;"><strong>R1</strong></th>
<th style="text-align: center;"><strong>R2</strong></th>
<th style="text-align: center;"><strong>R3</strong></th>
<th style="text-align: center;"><strong>R4</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Initially</strong></td>
<td style="text-align: center;"><span>-</span><span>-</span><span>-</span><span>-</span></td>
<td style="text-align: center;"><span>-</span><span>-</span><span>-</span><span>-</span></td>
<td style="text-align: center;"><span>-</span><span>-</span><span>-</span><span>-</span></td>
<td style="text-align: center;">x0000</td>
<td style="text-align: center;">x0000</td>
<td style="text-align: center;">x0000</td>
<td style="text-align: center;">x0000</td>
</tr>
<tr>
<td style="text-align: left;"><strong>After instruction at x3000</strong></td>
<td style="text-align: center;">x24FF</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">x0000</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">x0000</td>
<td style="text-align: center;">x0000</td>
</tr>
<tr>
<td style="text-align: left;"><strong>After instruction at x3001</strong></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">x0000</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">x0000</td>
</tr>
<tr>
<td style="text-align: left;"><strong>After instruction at x3002</strong></td>
<td style="text-align: center;">x98FF</td>
<td style="text-align: center;">x3002</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">x0000</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: left;"><strong>After instruction at x3003</strong></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">x0000</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
<tr>
<td style="text-align: left;"><strong>After instruction at x3004</strong></td>
<td style="text-align: center;">x1302</td>
<td style="text-align: center;"></td>
<td style="text-align: center;">x1302</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
</tr>
</tbody>
</table>
</div>
</dd>
</dl>
</dd>
</dl>
</div>
