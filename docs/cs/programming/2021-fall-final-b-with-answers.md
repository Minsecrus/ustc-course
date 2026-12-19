---
title: "2021 年秋季学期计算机程序设计期末试卷（B 卷）及参考解答"
---

# 2021 年秋季学期计算机程序设计期末试卷（B 卷）及参考解答

<div class="exam-links">

[试题](/cs/programming/2021-fall-final-b) / [答案](/cs/programming/2021-fall-final-b-answers) / **试题+答案** · [下载 PDF（148 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2021-fall-final-b-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2021-fall-final-b/2021-fall-final-b.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：答案以官方参考答案为准；“另一份学生解答”为另一份学生整理的解答（含说明），与官方答案不一致处并列给出）</span></p>
<h2 class="unnumbered" id="一单选题共-26-分第-1sim20-题每题-1-分第-21sim24-题每题-1.5-分">一、单选题（共 26 分，第 1<span class="tex-math">\sim</span>20 题每题 1 分，第 21<span class="tex-math">\sim</span>24 题每题 1.5 分）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>关于 C 语言程序下列错误的是（）</p>
<p>A) 每个 C 程序都必须在某个位置包含一个 <code>main()</code> 函数</p>
<p>B) 每个 C 程序都是由函数和变量组成的</p>
<p>C) 每个 C 程序都从 main 函数的起点开始执行</p>
<p>D) 由于 main 函数不能被任何函数调用，所以它不能带参数</p>
<p><strong>【解答】</strong> B</p>
<p><span>【另一份学生解答】</span>D。main 函数可以被其他函数及其自己调用，也可以添加命令行参数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>下列 C 语言用户标识符中合法的是（）</p>
<p>A) <code>_sum</code>B) <code>2year</code>C) <code>long</code>D) <code>Mr.Wang</code></p>
<p><strong>【解答】</strong> A</p>
<p><span>【另一份学生解答】</span>A。B 不能数字开头，C 保留关键字，D 中 <code>.</code> 在标识符中是非法字符。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>将两个 8 位有符号数运算后的结果按 8 位无符号数处理其值为 160，实际上它代表（）</p>
<p>A) <span class="tex-math">-95</span>B) <span class="tex-math">-96</span>C) <span class="tex-math">-128</span>D) <span class="tex-math">-160</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>逻辑运算符两侧运算对象的数据类型（）</p>
<p>A) 只能是 0 或 1B) 只能是 0 或非 0 正数</p>
<p>C) 只能是整型或字符型数据D) 可以是任何类型的数据</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>以下程序所表示的分段函数是（）</p>
<pre><code>#include&lt;stdio.h&gt;
int main(){
    int x,y;
    printf(&quot;Enter x:&quot;);
    scanf(&quot;%d&quot;,&amp;x);
    y=x&gt;=0?2*x+1:0;
    printf(&quot;x=%d:f(x)=%d&quot;,x,y);
    return 0;
}</code></pre>
<table>
<tbody>
<tr>
<td style="text-align: left;">A) <span class="tex-math">f(x)=\begin{cases}0 &amp; (x\le 0)\\ 2x+1 &amp; (x&gt;0)\end{cases}</span></td>
<td style="text-align: left;">B) <span class="tex-math">f(x)=\begin{cases}0 &amp; (x\ge 0)\\ 2x+1 &amp; (x&lt;0)\end{cases}</span></td>
</tr>
<tr>
<td style="text-align: left;">C) <span class="tex-math">f(x)=\begin{cases}2x+1 &amp; (x&lt;0)\\ 0 &amp; (x\ge 0)\end{cases}</span></td>
<td style="text-align: left;">D) <span class="tex-math">f(x)=\begin{cases}0 &amp; (x&lt;0)\\ 2x+1 &amp; (x\ge 0)\end{cases}</span></td>
</tr>
</tbody>
</table>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设有语句：<code>int a=2,b=3,c=4; float x=3.5,y=4.8;</code> 则表达式 <code>!(a+b)+c-1&amp;&amp;b+c/2</code> 和表达式 <code>x+a  A) 0 和 3.50000\qquad B) 1 和 3.50000\qquad C) 0 和 4.50000\qquad D) 1 和 4.50000    \textbf{【解答】}\  B     \item[{7.}]  执行下列程序后，变量 \texttt{i} 的值是（\qquad） \begin{lstlisting} int i=10,b=1; switch ( i ) {     case 9:     ++i;     case 10:    i*2;     case 11:    b=(i=++b,i+3,i/3);             break;     default :   i+=1; } \end{lstlisting} A) 20\qquad B) 2\qquad C) 11\qquad D) 1    \textbf{【解答】}\  B  \stu B。执行 case 10 和 case 11 中的内容。     \item[{8.}]  以下程序的输出结果是（\qquad） \begin{lstlisting} #include&lt;stdio.h&gt; int main() {     int a,b;     for(a=1,b=1;a&lt;=100;a++) {         if(b&gt;=10) break;         if(b%3==1) {             b+=3;             continue;         }     }     printf("%d\n",a);     return 0; } \end{lstlisting} A) 101\qquad B) 6\qquad C) 15\qquad D) 4    \textbf{【解答】}\  D     \item[{9.}]  在 C 语言程序中，有关函数的定义正确的是（\qquad）  A) 函数的定义可以嵌套，但函数的调用不可以嵌套  B) 函数的定义不可以嵌套，但函数的调用可以嵌套  C) 函数的定义和函数的调用均不可以嵌套  D) 函数的定义和函数的均可以嵌套    \textbf{【解答】}\  B     \item[{10.}]  以下程序的正确运行结果是（\qquad） \begin{lstlisting} #include&lt;stdio.h&gt; int f(int a) {     int b = 0;     static int c = 4;     b++; c++;     return(a + b + c); } int main() {     int a = 2, i;     for (i = 0; i&lt; 3; i++)         printf("%4d", f(a));     return 0; } \end{lstlisting} A) 8\quad 8\quad 8\qquad B) 8\quad 11\quad 14\qquad C) 8\quad 10\quad 12\qquad D) 8\quad 9\quad 10    \textbf{【解答】}\  D  \stu D（其实空格有问题）。     \item[{11.}]  以下程序的运行结果是（\qquad） \begin{lstlisting} int a[2][3] = {0,1,2,3,4,5}; int *p = &amp;a[0][0]; printf("%d", p[1*3+0]); \end{lstlisting} A) 2\qquad B) 3\qquad C) 4\qquad D) 5    \textbf{【解答】}\  B  \stu B。\lstinline</code>p[1*3+0]! 也就是 <code>a[1][0]</code>，也就是第四个元素。</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>如下代码中，要获得“103”，以下描述不正确的是（）</p>
<pre><code>struct ND   {
    int id;
    struct ND *next;
}*p,*q,*r;
p=(struct ND*)malloc(sizeof(struct ND)); p-&gt;id=101;
q=(struct ND*)malloc(sizeof(struct ND)); q-&gt;id=102;
r=(struct ND*)malloc(sizeof(struct ND)); r-&gt;id=103;
p-&gt;next=q;
q-&gt;next=r;</code></pre>
<p>A) <code>r-&gt;id</code>B) <code>r-&gt;next-&gt;id</code>C) <code>q-&gt;next-&gt;id</code>D) <code>p-&gt;next-&gt;next-&gt;id</code></p>
<p><strong>【解答】</strong> B</p>
<p><span>【另一份学生解答】</span>B。表示内容为 <code>r-&gt;id</code>。</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>以下代码的输出结果是（）</p>
<pre><code>int a[2][3]={1,2,3,4,5,6};
int (*p)[3]=&amp;a[0];
printf(&quot;%d,&quot;,(*++p)[1]);
p=a;
printf(&quot;%d&quot;,(*p)[1]);</code></pre>
<p>A) 2,2B) 2,5C) 4,2D) 5,2</p>
<p><strong>【解答】</strong> D</p>
<p><span>【另一份学生解答】</span>D。<code>(*++p)[1]</code> 即 <code>a[1][1]</code>，<code>(*p)[1]</code> 即 <code>p[0][1]</code>。</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<pre><code>int mystrlen(char *s) {
    int n;
    for (n = 0; *s != &#39;\0&#39;; s++)
        n++;
    return n;
}
int main() {
    char s[10]=&quot;USTC&quot;;
    char *p1=&quot;USTC&quot;;
    char *p2=p1;
    ***
}</code></pre>
<p>在主函数中 <code>***</code> 处调用 mystrlen 函数的错误语句是（）</p>
<p>A) <code>mystrlen(s);</code>B) <code>mystrlen(&amp;s[0]);</code>C) <code>mystrlen(p1);</code>D) <code>mystrlen(*p2);</code></p>
<p><strong>【解答】</strong> D</p>
<p><span>【另一份学生解答】</span>D。<code>*p2</code> 是 char 类型，参数不对。</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>已知 <code>char x[]="hello", y[]={'h','e','l','l','o'};</code> 则关于两个数组长度的正确描述是（）</p>
<p>A) 相同B) <code>x</code> 大于 <code>y</code>C) <code>x</code> 小于 <code>y</code>D) 以上答案都不对</p>
<p><strong>【解答】</strong> B</p>
<p><span>【另一份学生解答】</span>B。<code>x</code> 末尾有 <code>'\0'</code>，<code>y</code> 无。</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>已知学生记录及变量的定义如下</p>
<pre><code>struct student {
    int no;
    char name[20];
    char gender;
    struct{int year,month,day;}birth;
}
struct student s,*ps;
ps=&amp;s;</code></pre>
<p>以下能给 <code>s</code> 中的 <code>year</code> 成员赋值 2005 的语句是（）</p>
<p>A) <code>s.year=2005;</code>B) <code>ps.year=2005;</code>C) <code>ps-&gt;year=2005;</code>D) <code>s.birth.year=2005;</code></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>当运行时输入：<code>abcd$abcde</code>，下面程序的运行结果是（）</p>
<pre><code>#include&lt;stdio.h&gt;
int main() {
    while(putchar(getchar())!=&#39;$&#39;);
    printf(&quot;end&quot;);
}</code></pre>
<p>A) <code>abcd$abcde</code>B) <code>abcdend</code>C) <code>abcd$end</code>D) <code>abcd$abcdeend</code></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>下列语句中，将 <code>p</code> 定义成一个指针型变量的是（）。</p>
<p>A) <code>double *p[5];</code>B) <code>double (*p)[5];</code>C) <code>double *p(5);</code>D) <code>double *p();</code></p>
<p><strong>【解答】</strong> B</p>
<p><span>【另一份学生解答】</span>B。A 是数组类型，C 不合法，D 是函数类型。</p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>以下程序的运行结果是（）</p>
<pre><code>#include &lt;stdio.h&gt;
void fun(int x) {
    if(x/2&gt;0)
        fun(x/2-2);
    printf(&quot;%d &quot;,x);
}
int main() {
    fun(20);
    printf(&quot;\n&quot;);
    return(0);
}</code></pre>
<p>A) 20 8 2 <span class="tex-math">-1</span>B) 2 8 20C) 8D) <span class="tex-math">-1</span> 2 8 20</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>以下代码运行后，<code>i,j,k,m,n</code> 的输出结果为（）</p>
<pre><code>#include &lt;string.h&gt;
int main() {
    char *ps=&quot;0123456789&quot;;
    char buffer[]=&quot;Hello&quot;;
    int i=sizeof(ps);
    int j=sizeof(*ps);
    int k=strlen(ps);
    int m=strlen(buffer);
    int n=sizeof(buffer);
    printf(&quot;%d %d %d %d %d\n&quot;,i,j,k,m,n);
}</code></pre>
<p>A) 8 1 10 5 6B) 8 4 10 5 6C) 1 1 11 6 5D) 8 1 10 5 5</p>
<p><strong>【解答】</strong> A</p>
<p><span>【另一份学生解答】</span>A。<code>ps</code> 是指针，在 64 位程序中大小为 8 字节；<code>*ps</code> 是 char 类型；ps 数组有 10+1（<code>'\0'</code>）个元素；buffer 字符串有 5 个元素；数组大小为 6（<code>'\0'</code>）。</p>
</dd>
<dt><span>21.</span></dt>
<dd>
<p>以下说法错误的是（）</p>
<p>A) 指针是一种保存变量地址的变量。</p>
<p>B) 一般情况下，同其它类型的变量一样，指针也可以初始化。</p>
<p>C) 对指针有意义的初始化只能是表示地址的表达式。</p>
<p>D) 指针若赋值 NULL 则指向 0x0 这个地址。</p>
<p><strong>【解答】</strong> C</p>
<p><span>【另一份学生解答】</span>D。NULL 表示不指向任意内容，具体根据编译器实现，一般为 0x0。</p>
</dd>
<dt><span>22.</span></dt>
<dd>
<p>以下程序的运行结果是（）</p>
<pre><code>#include &lt;stdio.h&gt;
void fun(int *p, int n) {
    int i,t;
    for(i=0;i&lt;n/2;i++)  {
        t=*(p+i);
        p[i]=p[n-1-i];
        *(p+n-1-i)=t;
    }
}
int main() {
    int i,a[10]={9,8,7,6,5,4,3,2,1,0};
    fun(a,10);
    printf(&quot;%3d&quot;,a[5]);
}</code></pre>
<p>A) 5B) 6C) 4D) 7</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>23.</span></dt>
<dd>
<p>以下程序的运行结果是（）</p>
<pre><code>struct {
    int id;
    char name[15];
}stu[4]={2101,&quot;Darkness&quot;,2102,&quot;Gorgeous&quot;,2103,&quot;Light&quot;,2104,&quot;Tread&quot;},*p=stu;
p++;
printf(&quot;%c\n&quot;,++p-&gt;name[1]);</code></pre>
<p>A) EB) oC) pD) L</p>
<p><strong>【解答】</strong> C</p>
<p><span>【另一份学生解答】</span>C。<code>++</code> 最后执行。</p>
</dd>
<dt><span>24.</span></dt>
<dd>
<p>若有函数定义如下：</p>
<pre><code>int func(int n) {
    if (n&gt;0)
        return n+func(n-1);
    return 0;
}</code></pre>
<p>则 <code>func(10)</code> 的值为（）。</p>
<p>A. 0B. 10C. 45D. 55</p>
<p><strong>【解答】</strong> D</p>
</dd>
</dl>
</div>

## 二、多选题（共 9 分，每题 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>以下表达式的值是整型的有（）</p>
<p>A: <code>sizeof(double)</code>B: <code>3.5-0.5</code>C: <code>'x'</code>D: <code>3.5&gt;0.5</code></p>
<p><strong>【解答】</strong> ACD</p>
<p><span>【另一份学生解答】</span>AD。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设 <code>x</code>、<code>y</code> 和 <code>z</code> 是 int 型变量，且 <code>x=3,y=4,z=5</code>，则下面表达式中值为 0 的是（）</p>
<p>A) <code>'x'&amp;&amp;'y'</code>B) <code>x&gt;=y;</code>C) <code>x||y+z&amp;&amp;y-z</code>D) <code>!((x&lt;y)&amp;&amp;!z||1)</code></p>
<p><strong>【解答】</strong> BD</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>以下关于编译预处理的叙述中正确的是（）</p>
<p>A) 预处理命令行必须以 # 开始</p>
<p>B) 一条有效的预处理命令必须单独占据一行</p>
<p>C) 预处理命令行只能位于源程序中所有语句之前</p>
<p>D) 预处理命令不是 C 语言本身的组成部分</p>
<p><strong>【解答】</strong> ABD</p>
<p><span>【另一份学生解答】</span>ABD。预处理命令可以在其他位置（似乎是任意位置，例如 <code>#ifdef</code>），预处理命令由预处理器处理，不由编译器（核心）处理，不属于 C 语言本身。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若有说明语句如下：</p>
<pre><code>char a[]=&quot;It is mine&quot;;
char *p=a;</code></pre>
<p>则以下正确的叙述是（）</p>
<p>A) <code>a+2</code> 表示的是字符 <code>'t'</code> 所在存储单元的地址</p>
<p>B) <code>p</code> 指向另外的字符串时，字符串的长度不受限制</p>
<p>C) <code>*(p+i)</code> 等价于 <code>p[i]</code></p>
<p>D) <code>a</code> 中只能存放 10 个字符</p>
<p><strong>【解答】</strong> BC</p>
<p><span>【另一份学生解答】</span>BC。D：<code>a</code> 大小是 11，该种初始化方式会添加 <code>'\0'</code>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>在一个单链表结构中，指针 <code>p</code> 指向链表的倒数第二个结点，指针 <code>s</code> 指向新结点，则能将 <code>s</code> 所指的结点插入到链表末尾的语句组是（）</p>
<p>A) <code>p=p-&gt;next; s-&gt;next=p; p-&gt;next=s</code></p>
<p>B) <code>p=(*p).next; (*s).next=(*p).next; (*p).next=s</code></p>
<p>C) <code>s-&gt;next=NULL; p=p-&gt;next; p-&gt;next=s</code></p>
<p>D) <code>p=p-&gt;next; s-&gt;next=p-&gt;next; p-&gt;next=s</code></p>
<p><strong>【解答】</strong> BCD</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>以下说法正确的是（）</p>
<p>A) 在函数之外定义的变量是全局变量</p>
<p>B) 全局变量可以被本文件中的其他函数访问</p>
<p>C) 局部变量仅仅在其所在的函数内部范围内有效</p>
<p>D) 静态（static）变量的生存期贯穿于整个程序的运行期间</p>
<p><strong>【解答】</strong> ABCD</p>
<p><span>【另一份学生解答】</span>ABD。C 语言的早期版本只允许在函数开头定义局部变量，因此可以认为 C 正确（现在版本允许在函数内的任意大括号内定义局部变量，只在该大括号内可用）。</p>
</dd>
</dl>
</div>

## 三、填空（共 10 分，每空 1 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>已定义 <code>float x = 213.82631;</code> 语句 <code>printf("    \textbf{【解答】}\  (1) 213.82 <span class="exam-errata">（勘误：按 \texttt{\%-4.2f} 四舍五入输出应为 213.83）</span>  \stu 213.83。     \item[{2.}]  若有以下定义：\lstinline</code>char c =’’;! 则变量 C 中包含的字符个数为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> (2) 1</p>
<p><span>【另一份学生解答】</span>1。<code>\X41</code> 表示用 16 进制表示的 ASCII 码。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>有定义 <code>char str[]="\nUSTC\n2021";</code> 则表达式 <code>sizeof(str) /sizeof(str[0])</code> 的值是：<span class="blank"></span>。</p>
<p><strong>【解答】</strong> (3) 11</p>
<p><span>【另一份学生解答】</span>11。10 个字符加 <code>'\0'</code>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>若有以下定义：<code>char array[2]="0", *p=array;</code> 则表达式 <code>(*p++) == '\0'</code> 的值为：<span class="blank"></span>。</p>
<p><strong>【解答】</strong> (4) 0</p>
<p><span>【另一份学生解答】</span>0。<code>*p++</code> 是取 <code>p</code> 指向内容，为 <code>'0'</code>，然后把 <code>p</code> 自增，<code>'0'</code> 值是 48，不是 0。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>程序中有下列程序语句：（2 分）</p>
<pre><code>unsigned char x=100, y=200;
do{
    x = x+y, y = x-y, x = x-y;
}while (0);
printf (&quot;%d %d\n&quot;, x, y);</code></pre>
<p>输出结果应为：<span class="blank"></span></p>
<p><strong>【解答】</strong> (5) 200(6) 100</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>设有定义 <code>char x, y;</code> 请写出描述“<code>x</code>, <code>y</code> 同时为小写字母或者同时为大写字母”的表达式：<span class="blank"></span></p>
<p><strong>【解答】</strong> (7)</p>
<pre><code>(x&gt;=&#39;A&#39; &amp;&amp; y&gt;=&#39;A&#39; &amp;&amp; x&lt;=&#39;Z&#39; &amp;&amp; y&lt;=&#39;Z&#39; || x&gt;=&#39;a&#39; &amp;&amp; y&gt;=&#39;a&#39; &amp;&amp; x&lt;=&#39;z&#39; &amp;&amp; y&lt;=&#39;z&#39;)</code></pre>
<p><span>【另一份学生解答】</span></p>
<pre><code>(((x&gt;=&#39;a&#39;)&amp;&amp;(x&lt;=&#39;z&#39;&gt;))&amp;&amp;((y&gt;=&#39;a&#39;)&amp;&amp;y&lt;=&#39;z&#39;))
||(((x&gt;=&#39;A&#39;)&amp;&amp;(x&lt;=&#39;Z&#39;))&amp;&amp;((y&gt;=&#39;A&#39;)&amp;&amp;(y&lt;=&#39;Z&#39;)))</code></pre>
<p><span class="exam-errata">（勘误：学生解答中 <code>(x&lt;=’z’&gt;)</code> 多了一个 <code>&gt;</code>）</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>现已定义 <code>int i=100;</code> 执行语句 <code>while(i-- &gt;0){ if (!i) break;}</code> 后，<code>i</code> 的值为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> (8) 0</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><code>printf("    \textbf{【解答】}\  (9) $-1$     \item[{9.}]  有定义 \lstinline</code>int i=1, a[10][5]=<span>1,2,3,4,5,6,7,8,9,10</span>, (*p)[5]=a;! 则表达式 <code>*(*(p+i)+5)</code> 的值为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> (10) 0</p>
<p><span>【另一份学生解答】</span>0。表达式等价于 <code>a[2][0]</code>，未被初始化赋值的部分。</p>
</dd>
</dl>
</div>

## 四、程序填空题（共 30 分，每空 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>统计给定数组 <code>a</code> 中素数的个数并输出。</p>
<pre><code>#include &lt;stdio.h&gt;
int prinum(int *a) {
    int count=0,i,j,k;
    for(i=0;i&lt;10;i++)   {
       for (j=2;j&lt;=a[i]-1;j++)
           if(&lt;@\blank{1}@&gt;) &lt;@\blank{2}@&gt;;
              break;
       if(&lt;@\blank{3}@&gt;)
           count++;
    }
    return count;
}
int main()
{   int a[10]={11,3,50,17,81,9,10,101,111,12};
    printf(&quot;prime numbers are: %d \n&quot;, prinum(&lt;@\blank{4}@&gt;) );
}</code></pre>
<p><strong>【解答】</strong> (1) <code>a[i]&amp;j==0</code> <span class="exam-errata">（勘误：疑为 <code>a[i]%j==0</code>）</span>(2) <code>break</code>(3) <code>j==a[i]</code>(4) <code>a</code></p>
<p><span>【另一份学生解答】</span>(1) <code>(a[i]     \item[{2.}]  统计字符串中字母的个数，请填空。 \begin{lstlisting} int main() {    char str[50];    int i, &lt;@\blank{5}@&gt;;    scanf("%s", &lt;@\blank{6}@&gt;);    for(i=0; &lt;@\blank{7}@&gt;;i++)      if(&lt;@\blank{8}@&gt;)    j++;    printf("j=%d\n",j); } \end{lstlisting}    \textbf{【解答】}\  (5) \lstinline!j=0!\qquad (6) \lstinline!str!\qquad (7) \lstinline</code>str[i]!=’’| 或 <code>i&lt;strlen(str)</code></p>
<p>(8) <code>str[i]&gt;='A'&amp;&amp;str[i]&lt;='Z'||str[i]&gt;='a'&amp;&amp;str[i]&lt;='z'</code></p>
<p><span>【另一份学生解答】</span>(7) <code>str[i]!='\0'</code>；(8) <code>((str[i]&gt;='a')&amp;&amp;(str[i]&lt;='z'))||((str[i]&gt;='A')&amp;&amp;(str[i]&lt;='Z'))</code>；其余同上。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>下数组 <code>a</code> 中存放 <code>N</code> 个由小到大排列的有序整数。把从键盘输入的整数 <code>m</code> 插入到数组 <code>a</code> 中，使插入后的数组 <code>a</code> 仍然有序，请填空。</p>
<pre><code>#define N 6
int main() {
   int i,j,m;
   int a[&lt;@\blank{9}@&gt;]={10,20,30,40,50,60};
   scanf(&quot;%d&quot;,&amp;m);
   for(j=0;j&lt;N;j++)
      if(&lt;@\blank{10}@&gt;&lt;a[j])  break;
   for(i=N;i&gt;j;i--)
      a[i]=a[&lt;@\blank{11}@&gt;];
   a[j]=&lt;@\blank{12}@&gt;;
   for(i=0;i&lt;N+1;i++)
         printf(&quot;%d&quot;,a[i]);
}</code></pre>
<p><strong>【解答】</strong> (9) <code>N+1</code>(10) <code>m</code>(11) <code>i-1</code>(12) <code>m</code></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>下列函数 <code>tax</code> 根据收入金额 <code>salary</code>（<span class="tex-math">\ge 0</span>）对应不同税率计算应缴税额，并返回应缴税额。税率计算公式 <span class="tex-math">f(x)</span> 如下： <span class="tex-math tex-display">f(x)=\begin{cases}
0, &amp; x&lt;1000\\
5\%, &amp; 1000\le x&lt;3500\\
10\%, &amp; 3500\le x&lt;5000\\
15\%, &amp; x\ge 5000
\end{cases}</span></p>
<pre><code>float tax(int salary){
    switch (&lt;@\blank{13}@&gt;)   {
        case 0:
        case 1:
            return 0;
        case 2:
        case 3:
        case 4:
        case 5:
        case 6:
            &lt;@\blank{14}@&gt;;
        case 7:
        case 8:
        case 9:
            return salary*0.1;
        default:
            &lt;@\blank{15}@&gt;;
    };
}</code></pre>
<p><strong>【解答】</strong> (13) <code>salary/500</code>(14) <code>return salary*0.05;</code>(15) <code>return salary*0.15;</code></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>折半查找算法。已知数组中的元素按照从小到大排列，本函数使用折半查找算法从数组中查找指定数字。若找到该数字，则返回该元素的下标；若未找到该数字，则返回 <span class="tex-math">-1</span>。</p>
<pre><code>#include &lt;stdio.h&gt;
#define N  11
int binary_search (int *a, int n, int key){
     int low=0, mid, high=n-1;
     while (low &lt;= high) {
        mid = (low + high) / 2;
        if (key &gt; a[mid])
            low = &lt;@\blank{16}@&gt;;
        else if (key == a[mid])
            return &lt;@\blank{17}@&gt;;
        else
            high = &lt;@\blank{18}@&gt;;
      }
    return &lt;@\blank{19}@&gt;;
}
​
int main(){
    int a[N]={5, 13, 19, 21, 37, 56, 64, 75, 80, 88, 92};
    int key, index;
    printf(&quot;Input key: \n&quot;);
    scanf(&quot;%d&quot;, &amp;key);
    index = binary_search(&lt;@\blank{20}@&gt;);
    if (index &lt; 0)
        printf(&quot;The key is not found!\n&quot;);
    else
        printf(&quot;index=%d, key=%d\n&quot;, index, key);
    return 0;
}</code></pre>
<p><strong>【解答】</strong> (16) <code>mid+1</code>(17) <code>mid</code> 或 <code>(mid)</code>(18) <code>mid-1</code>(19) <code>-1</code>(20) <code>a,N,key</code> 或 <code>a,11,key</code></p>
<p><span>【另一份学生解答】</span>(18) <code>mid</code>；(20) 未给出；其余同上。</p>
</dd>
</dl>
</div>

## 五、编程题（共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（5 分）编写计算并返回字符串 <code>str2</code> 在字符串 <code>str1</code> 中的起始位置（从 1 开始计数）的函数，其中 <code>str1</code> 和 <code>str2</code> 都是函数的参数，找不到时返回 0。</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：官方参考答案未给出编程题解答，以下为另一份学生解答）</span></p>
<pre><code>int find_str(char *str1, char *str2)
{
    int i, j, flag = -1;
    for (i = 0, j = 0; str1[i] != NULL; i++)
    {
        while (str1[i] == str2[j] &amp;&amp; str1[i] &amp;&amp; str2[j])
        {
            i++;
            j++;
            if (str2[j] == NULL)
            {
                flag = i - j;
                return flag;
            }
        }
        j = 0;
    }
    return flag;
}</code></pre>
<p><span class="exam-note">（注：该解答返回从 0 开始计数的位置、找不到时返回 <span class="tex-math">-1</span>，与题目要求（从 1 开始计数、找不到返回 0）不一致）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（12 分）某公司员工基本信息为：姓名（<code>name</code>，7 个汉字以内）、工资号（<code>id</code>，整形数据）和每月工资（<code>salary</code>，在 float 范围内），员工数量为 <code>N</code>。结构体数组和主函数代码如下：</p>
<pre><code>#include&lt;stdio.h&gt;
#define N 5
struct employee {
    char name[30];
    int id;
    float salary;
} empy[N];
int main() {
    indata(empy);
    sort(empy);
    findata(empy);
    foutdata(empy);
    return 0;
}</code></pre>
<p>要求完成如下函数。</p>
<p>（1）输入函数 <code>indata</code>，从键盘输入公司员工的信息到结构体数组中；（2 分）</p>
<p>（2）排序函数 <code>sort</code>，按 <code>salary</code> 从低到高用插入排序法完成升序排序；（5 分）</p>
<p>（3）写入文件函数 <code>findata</code>，将结构体数组信息写入文件 <code>d:\employee.txt</code> 中；（2 分）</p>
<p>（4）读取文件函数 <code>foutdata</code>，从文件 <code>d:\employee.txt</code> 中读出员工信息并在屏幕上输出。（3 分）</p>
<p>函数原型如下：</p>
<pre><code>void indata(struct employee empy[]);
void sort(struct employee empy[]);
void findata(struct employee empy[]);
void foutdata(struct employee empy[]);</code></pre>
<p><strong>【解答】</strong> <span class="exam-note">（注：以下为另一份学生解答）</span></p>
<pre><code>#include &lt;stdio.h&gt;
#define N 5
struct employee
{
    char name[30];
    int id;
    float salary;
} empy[N];
void indata(struct employee *empy)
{
    for (int i = 0; i &lt; N; i++)
    {
        scanf(&quot;%s%d%f&quot;, empy[i].name, &amp;empy[i].id, &amp;empy[i].salary);
    }
}
void sort(struct employee *empy)
{
    int i, j;
    struct employee tmp;
    for (i = 0; i &lt; N - 1; i++)
        for (j = 0; j &lt; N - 1 - i; j++)
            if (empy[j].id &gt; empy[j + 1].id)
            {
                tmp = empy[j];
                empy[j] = empy[j + 1];
                empy[j + 1] = tmp;
            }
}
int main()
{
    indata(empy);
    sort(empy);
    findata(empy);
    foutdata(empy);
    return 0;
}</code></pre>
<p><span class="exam-note">（注：该解答的 <code>sort</code> 按 <code>id</code> 冒泡排序，而题目要求按 <code>salary</code> 插入排序；且未给出 <code>findata</code>、<code>foutdata</code> 的实现）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（8 分）Link 节点定义和 main 函数如下，</p>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
typedef struct Link {
    char c;
    struct Link *next;
}link;
int main () {
    link *h = initlink( 5 );
    h = reverselink(h);
    return 0;
}</code></pre>
<p>(1) 请实现 <code>initlink</code> 函数，形参为链表长度，从键盘读入字符 <code>c</code> 值，用头插法建立链表（3 分）</p>
<p>(2) 请实现 <code>reverselink</code> 函数，实现链表原地逆置。原地逆置是指，不使用额外链表节点，借助若干指针，完成链表逆置。（5 分）</p>
<p><strong>【解答】</strong> <span class="exam-note">（注：以下为另一份学生解答）</span></p>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
typedef struct Link
{
    char c;
    struct Link *next;
} link;
​
link *initlink(int num)
{
    link *head = (link *)malloc(sizeof(link));
    head-&gt;next=NULL;
    link *tmp = head;
    for (int i = 0; i &lt; num; i++)
    {
        tmp=(link*)malloc(sizeof(link));
        tmp-&gt;next = head-&gt;next;
        head-&gt;next=tmp;
        scanf(&quot;%c&quot;, &amp;(tmp-&gt;c));
    }
    return head;
}
link *reverselink(link *L)
{
    link *p;
    p = L-&gt;next;
    L-&gt;next = NULL;
    while (p != NULL)
    {
        link *tmp;
        tmp = p-&gt;next;
        p-&gt;next = L-&gt;next;
        L-&gt;next = p;
        p = tmp;
    }
    return L;
}
int main()
{
    link *h = initlink(5);
    h = reverselink(h);
    while (h-&gt;next != NULL)
    {
        h = h-&gt;next;
        printf(&quot;%c&quot;, h-&gt;c);
    }
    return 0;
}</code></pre>
</dd>
</dl>
</div>
