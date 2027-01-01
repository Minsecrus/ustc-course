---
title: "2025 年秋季学期计算机程序设计期末试卷（A 卷）及参考解答"
---

# 2025 年秋季学期计算机程序设计期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/cs/programming/2025-fall-final-a) / [答案](/cs/programming/2025-fall-final-a-answers) / **试题+答案** · [下载 PDF（137 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2025-fall-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2025-fall-final-a/2025-fall-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p>为节省篇幅，试题中的程序均省略头文件和 <code>main</code> 函数的 <code>return 0</code> 语句。</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：仅收录可辨认的手写作答及批注，未经核定，部分题目没有作答。）</span></p>
</div>

## 一、单选题（共 16 题，每题 1 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>以下哪项不是 C 语言的数据类型（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><code>int *</code></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><code>string</code></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><code>struct s</code></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><code>void</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>有 <code>int b; float c; double d;</code> 表达式 <code>c=b+c+d</code> 的数据类型是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><code>int</code></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><code>char</code></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><code>float</code></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><code>double</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>有逻辑表达式 <code>x++ &amp;&amp; y++;</code>，以下叙述中正确的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>若 y 的值为 0，则 <code>&amp;&amp;</code> 运算不执行，y 的值不变</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>若 x 的值为 1，则 <code>y++</code> 操作不执行，y 的值不变</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>若 x 的值为 0，则 <code>y++</code> 操作不执行，y 的值不变</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>若 y 或者 x 的值为 0，则表达式的值为 0，<code>x++</code> 和 <code>y++</code> 均不执行</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>有 <code>double x[5]={1,0,2.0,3.0,4.0,5.0}, *p=x</code>，则错误引用 x 数组元素的是（）<span class="exam-errata">（勘误：手写订正将开头的两个数改为一个数 1.0。）</span></p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><code>*p</code></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><code>x[5]</code></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><code>*(p+1)</code></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><code>*x</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>有 <code>char p[]="123", *q=p;</code> 以下不能计算出一个 char 型数据所占字节数的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><code>sizeof(*q)</code></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><code>sizeof(char)</code></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><code>sizeof("1")</code></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><code>sizeof(p[3])</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>以下叙述中正确的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>两个字符串可以用关系运算符进行大小比较</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>函数调用 <code>strlen(s)</code> 会返回字符串 s 实际占用内存的大小（以字节为单位）</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>C 语言本身没有提供对字符串进行整体操作的运算符</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>拼接两个字符串时，结果字符串占用的内存空间是两个原串占用空间的和</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>不能正确表示“当 a 大于 b 时，x 自增 1”的语句是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><code>(a&gt;b)&amp;&amp;(x++);</code></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><code>x+=(a&gt;b);</code></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><code>if(a&gt;b) x++;</code></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><code>x=(a&gt;b)?x:x+1;</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>有数组 <code>int a[3]</code> 和函数 <code>int func(int *)</code>，不能作为函数实参的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><code>a</code></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><code>*a</code></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><code>&amp;a[0]</code></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><code>&amp;a[1]</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>以下函数调用语句中，func 函数的实参个数是（）</p>
<pre><code>func(f2(v1,v2),(v3,v4,v5),(v6,max(v7,v8)));</code></pre>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>3</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>4</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>5</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>8</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>以下关于数据类型说法正确的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>长整型变量不会溢出</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>实数都可以用浮点数精确表示</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>字符型变量可以存放小整数</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>浮点常量的类型是 float</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>以下叙述中正确的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>结构体变量中的成员可以是简单变量、数组或指针变量</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>不同结构体中的成员名不能相同</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>定义结构体时，其成员的数据类型可以是本结构体类型</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>定义结构体时，类型不同的成员项之间可以用逗号隔开</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>关于变量数据类型，以下描述错误的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>若多个变量的数据类型相同，则它们占内存空间大小相同</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>变量的数据类型决定了变量值的机器内编码方式</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>若两个变量的数据类型不同，则它们的内存存储内容不能相同</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>变量的数据类型决定了该变量可以施加哪些运算</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>以下程序的输出结果有多少个 <code>'*'</code>（）</p>
<pre><code>int i;
void prt(){
    for(i=0;i&lt;5;i++) { printf(&quot;%c&quot;,&#39;*&#39;); }
}
int main(){
    for(i=0;i&lt;5;i++) { prt(); }
}</code></pre>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>0</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>5</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>10</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>25</p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>有函数声明 <code>char count(char array[]);</code> 在 <code>main</code> 函数中有局部变量 <code>char Array[]="ab";</code> 且有调用语句 <code>count(Array);</code> 则下列关于函数的叙述中正确的是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>count 函数中表达式 <code>sizeof(array)</code> 的值与 main 函数中表达式 <code>sizeof(Array)</code> 的值相等</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>函数 count 被调用时，形参 array 的数组元素与实参 Array 的数组元素实际占用同一存储空间</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>形参 array 只是形式上的存在，并不占用实际的存储单元</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>函数 count 被调用时，形参 array 的值与实参 Array 的值不同</p>
</dd>
</dl>
<p><strong>【解答】</strong> 手写勾选 B。</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>要求通过 while 循环不断读入字符，当读入字母 E 时结束循环。若变量已经正确定义，则以下正确的循环头是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><code>while((ch=getchar())=='E')</code></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><code>while((ch=getchar())!='E')</code></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><code>while(ch=getchar()='E')</code></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><code>while(ch=getchar()=='E')</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>有 <code>char *pt;</code> 则以下正确的语句是（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><code>pt={'H','a','p','p','y'};</code></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><code>scanf("%s",pt);</code></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><code>strcpy(pt,"Happy");</code></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><code>pt="Happy";</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
</dl>
</div>

## 二、多选题（共 8 题，每题 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>以下哪一个表达式可以判断年份 year 是否为闰年？闰年为真，非闰年为假（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><code>year%4==0 &amp;&amp; year%100!=0 &amp;&amp; year%400==0</code></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><code>year%4==0 &amp;&amp; year%100!=0 ||year%400==0</code></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><code>year%400==0 ||(year%4==0 &amp;&amp; year%100!=0)</code></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><code>!(year%4 || !(year%100)) ||!(year%400)</code></p>
</dd>
<dt><span>(E)</span></dt>
<dd>
<p><code>(!(year%4) &amp;&amp; year%100) ||(year%100 &amp;&amp; year%400)</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>有 <code>int a[10], i, b=1;</code> 紧接着执行以下哪些语句时，数组 a 一定不会越界，假设“……”中的代码不会修改 i 的值（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><code>do { a[i]=b; ...; i++; } while(0&lt;=i &amp;&amp; i&lt;10);</code></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><code>for (i=0; i&lt;10 &amp;&amp; b&lt;a[i]; i++) {...}</code></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><code>for (i=0; i&lt;10; a[++i]=b) {...}</code></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><code>if (0&lt;=i &amp;&amp; i&lt;10) a[i]=b;</code></p>
</dd>
<dt><span>(E)</span></dt>
<dd>
<p><code>if ((a[i]=b)&gt;2025 &amp;&amp; 0&lt;=i &amp;&amp; i&lt;10) {...}</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>以下程序分别正向和反向打印 <code>"Happy New Year!"</code>，其中有错误的语句行号是（）</p>
<pre><code>int main() {
    char *ptr1,*ptr2;
A:  *ptr1=&quot;Happy New Year!&quot;;
B:  ptr2=ptr1;
C:  while(*ptr2!=0) { putchar(*ptr2++); } //正向打印
D:  putchar(&#39;\n&#39;);
E:  while(ptr2&gt;=ptr1) { putchar(*ptr2--); } //反向打印
}</code></pre>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>设有 <code>char str[8]="USTC", *pstr=str;</code> 以下哪项的值是地址（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><code>str[0]</code></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><code>str</code></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><code>pstr</code></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><code>&amp;pstr</code></p>
</dd>
<dt><span>(E)</span></dt>
<dd>
<p><code>"USTC"</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>关于 C 语言全局变量，以下说法正确的有（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>全局变量定义在函数外部</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>全局变量默认初始值为 0</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>全局变量的作用域是整个程序</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>全局变量不能和局部变量同名</p>
</dd>
<dt><span>(E)</span></dt>
<dd>
<p>static 只用于定义静态局部变量</p>
</dd>
</dl>
<p><strong>【解答】</strong> 手写 ABC，C 旁另有问号，E 旁打叉。批注提到全局变量的定义位置及 <code>extern</code> 声明。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>以下关于 C 语言静态局部变量的说法，正确的有（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>作用域仅限于所在函数内部</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>仅能从所在函数内部访问和修改该变量的值</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>生命周期贯穿整个程序运行期间</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>若定义时有初值，则每次函数调用时都会重新初始化</p>
</dd>
<dt><span>(E)</span></dt>
<dd>
<p>不同函数间的静态局部变量不可同名</p>
</dd>
</dl>
<p><strong>【解答】</strong> 手写 ABC，另圈出 B。</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>有 <code>char s[2][4]={"abcd","efgh","ijkl"};</code> 以下表达式的值为字符 <code>'g'</code> 的有（）<span class="exam-errata">（勘误：手写订正为 <code>s[3][5]</code>。）</span></p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p><code>*(s[1]+2)</code></p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p><code>*(*s+1)+2</code></p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p><code>*(*(s+1))+2</code></p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p><code>*(*(s+1)+2)</code></p>
</dd>
<dt><span>(E)</span></dt>
<dd>
<p><code>*(s[2]-2)</code></p>
</dd>
</dl>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>关于文件，以下说法正确的有（）</p>
<dl class="exam-list">
<dt><span>(A)</span></dt>
<dd>
<p>用 <code>"a"</code> 模式打开文件时，文件必须已经存在。</p>
</dd>
<dt><span>(B)</span></dt>
<dd>
<p>fscanf 函数按指定格式从磁盘读取文件内容。</p>
</dd>
<dt><span>(C)</span></dt>
<dd>
<p>fprintf 函数按指定格式将文件内容输出到屏幕上。</p>
</dd>
<dt><span>(D)</span></dt>
<dd>
<p>用 <code>"r"</code> 模式打开文件时，若文件不存在，将返回 NULL。</p>
</dd>
<dt><span>(E)</span></dt>
<dd>
<p>如果不调用 fclose 函数，数据可能不会真正写入硬盘。</p>
</dd>
</dl>
<p><strong>【解答】</strong> 手写圈出 B。</p>
</dd>
</dl>
</div>

## 三、单项填空（共 8 空，每空 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>有 <code>int a=5, b=3;</code>，则表达式 <code>a/b + a%b</code> 的值为（1）<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>有 <code>int a[3][3]={{1,2,3},{4,5,6},{7,8,9}}; int *p=&amp;a[0][0];</code> 则 <code>*(p+2*3+1)</code> 的值为（2）<span class="blank"></span>，<code>a[2][3]</code> 的值为（3）<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 第（3）空手写批注为“越界，不确定”。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>有</p>
<pre><code>struct {
    int x; int y;
} data[2] = {{1,2}, {3,4}}, *p; p = data;</code></pre>
<p>则表达式 <code>(++p)-&gt;x</code> 的值为（4）<span class="blank"></span>，<code>++p-&gt;x</code> 的值为（5）<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>有 <code>int x, y, z</code>，请写出“x 或 y 中有一个小于 z”的表达式（6）<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>请写出求整型变量 n 十位上的数字（如 n 为 958 时求出 5）的表达式（7）<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 手写批注考虑负数，写作 <code>(n&lt;0 ? -n/10 : n/10)%10</code>。</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>有 <code>char x='X', y='y';</code> 请写出判断“x 是大写字母且 y 是小写字母”的表达式（8）<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
</dl>
</div>

## 四、读程序写输出结果（共 6 题，每题 2.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>以下程序的输出结果是<span class="blank"></span>。</p>
<pre><code>#define R 2
#define C 4
int main() {
    char a[R][C] = {&quot;abc&quot;, &quot;123&quot;};
    char c, i, j;
    for(i = 0; i &lt; R; i++) {
        for(j = 0; j &lt; C; j++) {
            c = a[i][j];
            if(c &gt;= &#39;a&#39; &amp;&amp; c &lt;= &#39;z&#39;) { c += &#39;A&#39; - &#39;a&#39;; }
            if(c &gt;= &#39;0&#39; &amp;&amp; c &lt;= &#39;9&#39;) { c=(c-&#39;1&#39;+3)%9+&#39;1&#39;; }
            a[i][j] = c;
        }
    }
    for(i = 0; i &lt; R; i++) { printf(&quot;%s&quot;, a[i]); }
}</code></pre>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>以下程序的输出结果是<span class="blank"></span>。</p>
<pre><code>int main(){
    int i;
    for(i=1;i&lt;=5;i++){
        if(i%2) { putchar(&#39;&lt;&#39;); }
        else { continue; }
        putchar(&#39;&gt;&#39;);
    }
    putchar(&#39;#&#39;);
}</code></pre>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>以下程序的输出结果是<span class="blank"></span>。</p>
<pre><code>int main(){
    char a[]=&quot;Program&quot;, *ptr;
    for(ptr=a;ptr&lt;a+7;ptr+=2) { putchar(*ptr); }
}</code></pre>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>以下程序的输出结果是<span class="blank"></span>。</p>
<pre><code>int main(){
    char *strs[]={&quot;Engl&quot;, &quot;Math&quot;, &quot;Phys&quot;}, *p;
    p=strs[1];
    printf(&quot;%c,%s\n&quot;,*(p+1),*(strs+1));
}</code></pre>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>以下程序的输出结果是<span class="blank"></span>。</p>
<pre><code>int a[3][3]={1,2,3,4,5,6,7,8,9}, *p;
void f(int *s, int p[][3]) {
    *s=p[1][1];
}
int main(){
    p=(int *)malloc(sizeof(int));
    f(p,a);
    printf(&quot;%d\n&quot;,*p);
    free(p);
}</code></pre>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>以下程序的输出结果是<span class="blank"></span>。</p>
<pre><code>void convert(char *p) {
    if (*p == &#39;\0&#39;) { return; }
    convert(p + 1);
    if (*p &gt;= &#39;A&#39; &amp;&amp; *p &lt;= &#39;Z&#39;) {
        printf(&quot;%c&quot;, *p + 32);
    } else {
        printf(&quot;%c&quot;, *p);
    }
}
int main() {
    char *str = &quot;AbC12&quot;;
    convert(str);
}</code></pre>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
</dl>
</div>

## 五、程序填空（共 18 空，每空 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>补全以下函数的代码，实现从字符串 s 复制前 n 个字符到字符数组 t，当 s 中的实际字符数小于 n 时，仅复制实际的字符，以上复制过程均不包括 <code>'\0'</code>，函数返回复制后的字符数组。</p>
<pre><code>char * u_strncpy(char *t, char *s, unsigned int n) {
    unsigned int i = 0;
    while ( (1) ____________________ ) {
        t[i] = s[i];
        i++;
    }
    t[i] = &#39;\0&#39;;
    (2) ____________________;
}</code></pre>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>补全代码，实现将两个已按升序排列的一维数组 a、b 合并为一个按升序排列的数组 c。</p>
<pre><code>int main()
{
    int a[3] = {5, 9, 19};
    int b[5] = {21, 24, 26, 37, 48};
    int c[10], i = 0, j = 0, k = 0;
    while (i &lt; 3 &amp;&amp; j &lt; 5) { //确保只要两个数组都有剩余元素，就进行比较
        c[k++] = (3) ____________________;
    } //写一个条件运算表达式，选取 a[i] 和 b[j] 中较小的那个并向后走一步
    while (i&lt;3) {
        c[k++] = (4) ______________; //如果 a 还有剩余，直接全部复制到 c
    }
    while (j&lt;5) {
        c[k++] = (5) ______________; //如果 b 还有剩余，直接全部拷贝到 c
    }
    for (i = 0; i &lt; k; i++) {
        printf(&quot;%5d&quot;, c[i]);
    }
}</code></pre>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>当两个整数相加超过 C 语言中整型数据类型表示范围时，可以通过模拟人类做加法的方式，使用字符串解决该问题。其核心思想为（1）对齐末尾，从两个字符串的最后一位开始相加；（2）处理进位，每一位的和大于等于 10 时，将进位保存到下一轮计算中。计算结果存储在数组 c 中。补全代码，实现上述算法。</p>
<pre><code>#define N 1000
int main() {
    char a[N], b[N], c[N+1], t;
    int alen, blen, i, j, k=0;
    int adigit, bdigit, sum, carry=0; //carry 用来处理进位
    scanf(&quot;%s&quot;, a);
    scanf(&quot;%s&quot;, b);
    alen = strlen(a);
    blen = strlen(b);
    i = alen - 1;
    j = blen - 1;
    while (i &gt;= 0 || j &gt;= 0 || carry) {
        adigit = i &gt;= 0 ? a[i] - &#39;0&#39; : 0; //从尾部开始计算
        bdigit = j &gt;= 0 ? b[j] - &#39;0&#39; : 0;
        sum = (6) ________________________;
        c[k] = (7) ________________________;
        carry = sum / 10;
        i--, j--, k++;
    }
    c[k] = &#39;\0&#39;;
    for (i=0; (8) ____________________; i++) { //倒转 c 中的字符串
        t = c[i];
        c[i] = c[k-i-1];
        c[k-i-1] = t;
    }
    puts(c);
}</code></pre>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>当实数 <span class="tex-math">x&gt;1</span> 时，<span class="tex-math">x</span> 的平方根必然在 <span class="tex-math">(1,x)</span> 区间内，可以不断地对区间进行二分（折半），缩小区间范围，直至该范围小于给定的值（精度），此时可以把区间的中点作为 <span class="tex-math">x</span> 的平方根的近似值，请补全代码实现二分法求平方根。</p>
<pre><code>int main()
{
    double x,left=1.0,right,mid;
    scanf(&quot;%lf&quot;,&amp;x); //x&gt;1
    right=1.0*x;
    while((right-left)&gt;1e-5){
        mid=(9) ____________________;
        if(mid*mid&lt;x) {
            (10) ____________________;
        } else {
            (11) ____________________;
        }
    }
    printf(&quot;x的平方根=%.4f\n&quot;,mid);
}</code></pre>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>以下函数在 m 行 n 列的二维数组 a 中产生范围在 <code>[min,max]</code> 的随机整数，然后通过冒泡排序实现二维数组的降序排列，请补充完整。</p>
<pre><code>void rand_2d_int(int a[][100],int m,int n,int min,int max){
    int i,j,p,q,x,y,t;
    srand(time(NULL));
    for(i=0;i&lt;m;i++){ //随机数产生
        for(j=0;j&lt;n;j++){
            a[i][j]=rand() (12) ______________________;
        }
    }
    for(x=0;x&lt;m*n-1;x++){ //冒泡排序
        p=0,q=0; //p,q 是当前元素的坐标，i,j 是下一个元素的坐标
        for(y=0;y&lt;m*n-x-1;y++) {
            if(q&lt; (13) ________) {
                i=p, (14) ______________; //调整 i 和 j
            } else {
                i=p+1, (15) ______________;
            }
            if(a[p][q]&lt;a[i][j]) {
                t=a[p][q]; a[p][q]=a[i][j]; a[i][j]=t;
            }
            if( (16) ________) { //调整 p,q
                q++;
            } else {
                q=0;
                if( (17) ________) { p++; }
                else { (18) ________; }
            }
        }
    }
}</code></pre>
<p><strong>【解答】</strong> 手写批注为“第 18 空走不到，不扣分”。</p>
</dd>
</dl>
</div>

## 六、画流程图（共 18 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（8 分）简单选择排序是一种直观的排序算法，其基本思想可以表述如下。</p>
<dl class="exam-list">
<dt><span>（1）</span></dt>
<dd>
<p>在未排序的序列中找到最小元素。</p>
</dd>
<dt><span>（2）</span></dt>
<dd>
<p>将其与未排序列的第一个元素交换位置。</p>
</dd>
<dt><span>（3）</span></dt>
<dd>
<p>然后，在剩余的未排序序列中重复上述步骤，直到整个序列有序。</p>
</dd>
</dl>
<p>请绘制流程图，描述使用简单选择排序算法对一个给定的整数数组 arr（长度为 n）进行升序排序，然后输出排序结果。</p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（10 分）字符串中数字的提取</p>
<p>从键盘输入一串字符（如 <code>"A2002-6-19 USTC room 3c101"</code>）存到数组 is 中，提取其中所有长度 <span class="tex-math">\ge 2</span> 的数字串，并以逗号分隔，数字串之间的顺序保持不变，得到的新字符串（如 <code>"2002,19,101"</code>）存到数组 os 中，输出新字符串 os 和数字串的个数 c，画出该算法的流程图。</p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
</dl>
</div>
