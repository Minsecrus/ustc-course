---
title: "2017 年秋季学期电子电路期末试卷（A 卷）"
---

# 2017 年秋季学期电子电路期末试卷（A 卷）

<div class="exam-links">

[📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/pdf/2017-fall-final.pdf) · [⬇️ 下载 PDF（93 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/analog-electronics/pdf/2017-fall-final.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/latex/2017-fall-final/2017-fall-final.tex) · [🗂️ 原始文件](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/analog-electronics/raw/2017-fall-final.pdf)

</div>

## 一、填空题（20 分）

- (1) 安全电压是指一般环境条件下（持续/间断）接触的电压，而电击对人体的危害程度主要取决于通过人体（电流/电压）的大小和通电时间长短。随着所处环境潮湿度的增加，安全电压将会（下降/上升），并且相同条件下交流安全电压（低于/高于）直流安全电压。

- (2) 自然界所有的信号都是 信号，为了得到计算机能处理的 信号，需要首先对原信号进行采样得到 信号，再量化得到 信号。（模拟/离散/数字）

- (3) PN 结是由于（多子/少子）的（扩散/漂移）运动产生的，当外加电场和内电场的方向一致时，有利于（扩散/漂移）运动，此时 PN 结会变（厚/薄）。

- (4) 若要使晶体管工作在线性放大区，需要发射结（正偏/反偏），集电结（正偏/反偏），此时晶体管输入端口呈现（线性/非线性）特性，输出端口呈现（线性/非线性）受控源特性。

- (5) 乙类对称互补型功率放大电路由于（死区/导通）电压的存在会产生（交越/非线性）失真，此时需要用偏置电路予以改善，改善后电压信号的放大倍数会（增加/减少/维持不变），功放效率会（增大/降低）。

## 二、（10 分）

如图所示电路，求开关闭合后电路进入稳态时电容上的<u>电压</u>。（10 分，关键步骤或过程要列出。）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2017-fall-final-fig-01.svg" alt="图 1" /></div>

## 三、（10 分）

下图所示放大电路，两个晶体管参数相同，求<u>电流放大倍数 $A_{ii} \triangleq \dfrac{i_o}{i_i}$</u>。（10 分，写出推导过程。）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2017-fall-final-fig-02.svg" alt="图 2" /></div>

## 四、（10 分）

求下图所示电流源电路 <u>$I_O$</u>，假设 $r_{ce}$ 已知，试估算输出电阻 <u>$r_o$</u>。（10 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2017-fall-final-fig-03.svg" alt="图 3" /></div>

## 五、（10 分）

差动放大电路如图所示，试求 <u>$A_{uud} = \dfrac{u_o}{u_i}$</u>；（10 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2017-fall-final-fig-04.svg" alt="图 4" /></div>

## 六、（10 分）

判断<u>反馈组态</u>并试估算深度负反馈条件下 <u>$A_{uusf} \triangleq \dfrac{u_o}{u_s}$</u>。（10 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2017-fall-final-fig-05.svg" alt="图 5" /></div>

## 七、（10 分）

下图所示电路，已知各个三极管有相同的参数 $r_{be}$，$\beta$，判断<u>级间反馈组态</u>并求 <u>$r_{if}$，$r_{of}$</u>，并求深度负反馈条件下的 <u>$A_{uusf} \triangleq \dfrac{u_o}{u_s}$</u>。（10 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2017-fall-final-fig-06.svg" alt="图 6" /></div>

## 八、（10 分）

下图所示电路<u>是否可以振荡</u>？如果可以请说明<u>工作原理</u>及振荡频率 <u>$f_0$</u>；如果不行请<u>改正后</u>说明其<u>工作原理</u>并求振荡频率 <u>$f_0$</u>。（10 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2017-fall-final-fig-07.svg" alt="图 7" /></div>

## 九、（10 分）

如图所示电路，请画出其<u>交流通路</u>后判断其<u>是否能够振荡</u>？若可以振荡，叙述其<u>工作原理</u>并求出振荡频率 <u>$f_0$</u>；若不能振荡，请予以<u>改正后</u>阐述其<u>工作原理</u>并求其振荡频率 <u>$f_0$</u>。（10 分）

<div class="tikz-fig"><img src="/assets/cs/analog-electronics/2017-fall-final-fig-08.svg" alt="图 8" /></div>
