---
title: "2020 年秋季学期计算机程序设计期末试卷（A 卷）及参考解答"
---

# 2020 年秋季学期计算机程序设计期末试卷（A 卷）及参考解答

<div class="exam-links">

[试题](/cs/programming/2020-fall-final-a) / [答案](/cs/programming/2020-fall-final-a-answers) / **试题+答案** · [下载 PDF（163 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2020-fall-final-a-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2020-fall-final-a/2020-fall-final-a.tex)

</div>

<div class="exam-body" v-pre>
<p>答题要求：单选题、多选题在答题卡上填涂答案，其它题在试卷上作答。</p>
</div>

## 一、单选题（共 25 分，每题 1 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>下列选项中，<strong>错误</strong>的转义字符是（）</p>
<p>A) <code>'\n'</code>B) <code>'\x78'</code>C) <code>'\78'</code>D) <code>'\''</code></p>
<p><strong>【解答】</strong> <span class="exam-note">（注：本卷答案均为学生手写答案，仅供参考）</span></p>
<p>C</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若有定义 <code>int a=7;  float x=2.5,  y=4.7;</code> 则表达式 <code>x+a  A) 2.5\qquad B) 2.75\qquad C) 3.5\qquad D) 0    \textbf{【解答】}\  A    \item[{3.}]  现有字符型变量 c，且 c 满足 \lstinline</code>(’A’&lt;=c &amp;&amp; c&lt;=’Z’)@，则执行下列赋值语句后，不满足 <code>('a'&lt;=c&amp;&amp;'z'&gt;=c)</code> 的是：（）</p>
<p>A) <code>c=('A'+c)  C) \lstinline</code>c=c-’A’+’a’;@D) <code>c=(c-'A')    \textbf{【解答】}\  A    \item[{4.}]  表达式 \lstinline</code>a+=a-=a=9@ 的值是（）</p>
<p>A) 18B) <span class="tex-math">-9</span>C) 0D) 9</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>以下叙述中错误的是（）</p>
<p>A) 同一个数组中所有元素的类型相同</p>
<p>B) 初始化时不可以跳过前面的数组元素给后面的元素赋初值</p>
<p>C) 定义语句 <code>int a[10]={0};</code> 给 a 数组中所有元素赋初值 0</p>
<p>D) 若有定义语句 <code>int a[4]={1,2,3,4,5};</code> 编译时将忽略多余的初值</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>已定义 <code>char s[5], *p=s;</code> 则下列语句中，能正确输出 abcd 的是（）</p>
<p>A) <code>printf("  C) \lstinline</code>printf("</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>设 <code>int year=2020,*p=&amp;year ;</code> 以下语句中<strong>不能</strong>使变量 year 的值增至 2021 的语句是（）</p>
<p>A) <code>(*p)++;</code>B) <code>*p++;</code>C) <code>++(*p);</code>D) <code>*p+=1;</code></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>已定义 <code>int a[4]={0};</code> 下列表达式中有语法错误的是（）</p>
<p>A) <code>*a</code>B) <code>*(a+1)</code>C) <code>&amp;a[3]</code>D) <code>++a</code></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>运行以下程序，while 循环的执行次数是（）</p>
<pre><code>#include &lt;stdio.h&gt;
int  main( )
{int i = 0;
 while(i&lt;10)
  { if (i&lt;1)  continue;
    if (i==5)  break;
    i++;
  }
  return 0;
}</code></pre>
<p>A) 1B) 无限循环C) 6D) 10</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>设自定义函数 f 的原型为 <code>void f(int x);</code> 在 <code>main()</code> 函数中有局部变量 <code>int y=1;</code> 且有调用语句 <code>f(y);</code> 则下列关于函数形参和实参的叙述中正确的是（）</p>
<p>A) 形参 x 和实参 y 实际占同一存储单元</p>
<p>B) 形参 x 只是形式上的存在，并不占用实际的存储单元</p>
<p>C) 函数 f 被调用时，形参 x 和实参 y 分别占用不同的存储单元</p>
<p>D) 如果将形参变量名也改为 y，则形参 x 实参 y 实际占同一存储单元将占用同一存储单元</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>已定义 <code>int a[][3]={1,2,3,4,5}, y ,*p=*a;</code> 则执行语句 <code>y=(*++p)--;</code> 之后数组 a 各元素值变为（）</p>
<p>A) 1，1，3，4，5，0B) 0，1，2，3，4，5</p>
<p>C) 2，1，3，4，5，0D) 2，3，4，5，0</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>函数 fun 的定义如下，你认为调用 <code>fun("abc")</code> 的作用是（）</p>
<pre><code>int fun(char *s)
{   char *t=s;
    while(*t++);
    return(t-s);
}</code></pre>
<p>A) 求字符串 s 长度，并返回 3B) 比较两个字符串的大小，并返回 1</p>
<p>C) 将串 s 复制到串 t 中，并返回 0D) 求字符串 s 所占字节数，并返回 4</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>在调用函数时，如果实参和形参都是数组，则以下描述正确的是（）</p>
<p>A) 形参只复制了实参的起始地址B) 形参复制了实参的存储空间</p>
<p>C) 形参复制了实参的地址与大小D) 形参复制了实参的所有元素</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>有以下程序：</p>
<pre><code>struct st {
  int x;
  int *y;
} *pt ;
int a[ ]={1,2}, b[ ]={3,4} ;
struct st c[ ] = {10, a, 20, b};
pt=c;</code></pre>
<p>以下选项中表达式值为 11 的是（）</p>
<p>A) <code>++pt-&gt;x</code>B) <code>pt-&gt;x</code>C) <code>*pt-&gt;y</code>D) <code>(pt++)-&gt;x</code></p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>以下不正确的描述是（）。</p>
<p>A) 使用 while 和 do-while 循环时，循环变量初始化的操作应在循环语句之前完成</p>
<p>B) do-while 和 for 循环均是先执行循环体语句，后判断表达式</p>
<p>C) while 循环是先判断表达式后执行循环体语句</p>
<p>D) for、while、do-while 循环中的循环体均可以由空语句构成</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>设有定义：</p>
<pre><code>struct {
    char mark[2];
    int  num;
    char *name;
}t1={&quot;A&quot;,85, &quot;Li&quot;}, t2;</code></pre>
<p>下列语句中<strong>错误</strong>的是（）</p>
<p>A) <code>t2=t1;</code>B) <code>t2.num=t1.num;</code>C) <code>t2.mark=t1.mark;</code>D) <code>t2.name=t1.name;</code></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>设 <code>int x=5,n=5;</code> 则执行语句 <code>x+=n++;</code> 之后，x 和 n 的值分别为（）。</p>
<p>A) 11, 5B) 11, 6C) 10, 5D) 10, 6</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>表达式 <code>sizeof( "m\x43\\\np\182q" )</code> 的值为（）。</p>
<p>A) 16B) 15C) 10D) 8</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>若有定义：<code>int a=1,b=2,c=0;</code> 则表达式 <code>!a+a/b-1&amp;&amp;++c</code> 的值为（）</p>
<p>A) 1B) <span class="tex-math">-1</span>C) 0D) <span class="tex-math">-0.5</span></p>
<p><strong>【解答】</strong> A（手写批注：<code>!a+a/b-1</code> 即 <span class="tex-math">0+0-1</span>）</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>若有定义：<code>int a[2][3]={2,4,6,8,10,12};</code> 则 <code>*a[1]+1</code> 的值为（）</p>
<p>A) 11B) 5C) 9D) 3</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>21.</span></dt>
<dd>
<p>若有以下调用语句：</p>
<pre><code>int main() {
  int a[50],n;
  ...
  fun(n, &amp;a[9]);
  ...
}</code></pre>
<p>则<strong>不正确</strong>的 fun 函数的首部是（）。</p>
<p>A) <code>void fun(int m, int x[])</code>B) <code>void fun(int s, int h[51])</code></p>
<p>C) <code>void fun(int p, int *s)</code>D) <code>void fun(int n, int a)</code></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>22.</span></dt>
<dd>
<p>下面程序输出结果为（）。</p>
<pre><code>#include&lt;stdio.h&gt;
int main()
{
    int x=12,y;
    y=!x?++x:x++;
    printf(&quot;%d,%d&quot;, x, y);
}</code></pre>
<p>A) 13,13B) 13,12C) 12,12D) 12,13</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>23.</span></dt>
<dd>
<p>关于 C 语言运算符和表达式，以下叙述中正确的是（）。</p>
<p>A) 逻辑表达式的值可能是任意整型数值</p>
<p>B) 关系表达式的值可能是任意整型数值</p>
<p>C) 任意整型数据都可以作为逻辑运算符的操作数</p>
<p>D) 只有关系表达式和逻辑表达式才能作为逻辑运算符的操作数</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>24.</span></dt>
<dd>
<p>以下说法<strong>错误</strong>的是（）。</p>
<p>A) 如果定义函数时未给出函数类型，那么该函数的类型是 int</p>
<p>B) 函数内部可以声明一个和形参同名的局部变量</p>
<p>C) 函数原型声明时，形参列表中的形参名可以忽略</p>
<p>D) 调用函数时，实参可以是同一函数的调用</p>
<p><strong>【解答】</strong> B（手写先写 A，后划掉改为 B）</p>
</dd>
<dt><span>25.</span></dt>
<dd>
<p>以下语句有<strong>错误</strong>的是（）。</p>
<p>A) <code>int *p,a[3]; p=a;</code>B) <code>int *p[3],a; p=&amp;a;</code></p>
<p>C) <code>char *p="abc"; p="efg";</code>D) <code>char c,*p=&amp;c;</code></p>
<p><strong>【解答】</strong> B（另一字母已被划掉）</p>
</dd>
</dl>
</div>

## 二、多选题（共 9 分，每题 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>C 语言中，以下可以作为合法的用户标识符的有（）。</p>
<p>A) <code>PRINTF2</code>B) <code>double</code>C) <code>my-car</code>D) <code>_speed</code>E) <code>4float</code></p>
<p><strong>【解答】</strong> AD</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>定义 <code>int a;</code> 则正确表达数学关系 <span class="tex-math">74.5&lt;a&lt;85</span> 的 C 语言表达式是（）。</p>
<p>A) <code>74&lt;a&lt;85</code>B) <code>!(a&lt;75||a&gt;=85)</code>C) <code>a&gt;74.5 &amp;&amp; a&lt;85</code></p>
<p>D) <code>!(a&lt;74.5) &amp;&amp; !(a&gt;=85)</code>E) <code>a&gt;74.5||a&lt;85</code></p>
<p><strong>【解答】</strong> BCD</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>定义下面几个程序段，会出现死循环的有（）。</p>
<p>A) <code>int i=100;   while(1)   { i=i  B) \lstinline</code>int i=100; for(;i=1;) printf("</p>
<p>C) <code>int i=100;   do  { ++i;} while (i&gt;=1000);</code></p>
<p>D) <code>int i=100;   while(i); --i;</code></p>
<p>E) <code>int i;       for(i=100;;i--);</code></p>
<p><strong>【解答】</strong> ABDE手写答案末一字母与印刷题号重叠，辨认为 D EXAMNOTEE</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知 <code>int a[5][6];</code> 则其元素 <code>a[2][3]</code> 的<strong>地址</strong>可以表示为（）。</p>
<p>A) <code>a[2]+3</code>B) <code>&amp;a[2][3]</code>C) <code>*(a+2)+3</code>D) <code>*(*(a+2)+3)</code>E) <code>a[0]+15</code>F) <code>a+15</code></p>
<p><strong>【解答】</strong> ABCE</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>以下可以用作单目运算符的有（）。</p>
<p>A) <code>sizeof</code>B) <code>    \textbf{【解答】}\  ACDE    \item[{6.}]  下面选项中合法的实数表示形式有（\qquad）。  A) \lstinline</code>-36.5E2.0@B) <code>-3.65e3.0</code>C) <code>-3650.0</code>D) <code>-365e1</code>E) <code>0.365E-3</code></p>
<p><strong>【解答】</strong> CDE</p>
</dd>
</dl>
</div>

## 三、填空（共 15 分，每空 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>若 n 是一个三位正整数，请给出能求出 n 的十位上的数字的表达式：①<span class="blank"></span>。（例如当 n 为 583 时求出 8）</p>
<p><strong>【解答】</strong> ① <code>n/10    \item[{2.}]  下列程序的功能是将所输入字符串中的字符 \lstinline</code>’a’@ 都删掉，然后输出处理后的字符串。例如：输入串为 <code>"eatcake"</code>，输出串为 <code>"etcke"</code>。请填上所需的语句。</p>
<pre data-escapechar="@"><code>#include &lt;stdio.h&gt;
int main() {
    char s[40];
    int i, j;
    fgets(s, 40, stdin);
    for (i = j = 0; s[i] != &#39;\0&#39;; i++)
        if (s[i] != &#39;a&#39;)         {
             @\blank{2}@;
             @\blank{3}@;
        }
    s[j] = &#39;\0&#39;;
    puts(s);
    return 0;
}</code></pre>
<p><strong>【解答】</strong> ② <code>s[j]=s[i]</code>③ <code>++j</code></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>有以下程序：</p>
<pre><code>#include &lt;stdio.h&gt;
int main(){
 FILE *f1,*f2;
 f1=fopen(&quot;D:\\file1.txt&quot;,&quot;r+&quot;);
 f2=fopen(&quot;D:\\file2.txt&quot;,&quot;w&quot;);
 fprintf(f1,&quot;abc&quot;);
 fprintf(f2,&quot;abc&quot;);
 fclose(f1);
 fclose(f2);
 return 0;
}</code></pre>
<p>若文本文件 file1.txt 和 file2.txt 中原有内容均为 hello，则运行以上程序后，file1.txt 的内容为④<span class="blank"></span>，file2.txt 的内容为⑤<span class="blank"></span>。</p>
<p><strong>【解答】</strong> ④ abclo⑤ abc</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>下列函数 <code>findx()</code> 的功能是在已知大小为 10 的数组 a 中顺序查找 x，若 x 存在，则立即返回所发现的 x 元素下标；若不存在，则返回 <span class="tex-math">-1</span>。</p>
<pre data-escapechar="@"><code>int findx(int a[], int x) {
  int i;
  for(i=0;i&lt;10;i++)
    if(@\blank{6}@)
      return (@\blank{7}@);
  return (@\blank{8}@);
}</code></pre>
<p><strong>【解答】</strong> ⑥ <code>a[i]==x</code>⑦ <code>i</code>⑧ <code>-1</code></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>以下函数利用公式 <span class="tex-math">\pi/4 = 1 - 1/3 + 1/5 - 1/7 + 1/9 \cdots\cdots 1/(2n-1)</span> 求 <span class="tex-math">\pi</span> 近似值。请填空完成该功能：</p>
<pre data-escapechar="@"><code>double pif(long int n)  {
    double s=1.0;
    long int  i,t=1;
    for(i=1;i&lt;n;i++)  {
        t=-t;
        s=s+@\blank{9}@;
    }
    return(@\blank{10}@);
}</code></pre>
<p><strong>【解答】</strong> ⑨ <code>t*1.0/(2*i+1)</code>⑩ <code>s*4</code></p>
</dd>
</dl>
</div>

## 四、阅读程序，写出程序运行结果（共 20 分，每题 4 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>第 1 题</span></dt>
<dd>
<pre><code>#include&lt;stdio.h&gt;
#define ai(a,b) a*b
int main() {
  int x=4,y=5;
  printf(&quot;%d&quot;,ai(x+1,y+1));
  return 0;
}</code></pre>
<p>程序运行结果：<span class="blank"></span></p>
<p><strong>【解答】</strong> 10</p>
</dd>
<dt><span>第 2 题</span></dt>
<dd>
<pre><code>#include &lt;stdio.h&gt;
int foo( int a,  int b)
{
  if (a%b == 0)
     return b;
  else
     return foo(b, a%b);
}
int main()
{
  int a = 1781;
  int b = 91;
  printf(&quot;%d\n&quot;, foo(a,b));
  return 0;
}</code></pre>
<p>程序运行结果：<span class="blank"></span></p>
<p><strong>【解答】</strong> 13</p>
</dd>
<dt><span>第 3 题</span></dt>
<dd>
<pre><code>#include &lt;stdio.h&gt;
int main() {
    char ch1 = &#39;a&#39;, ch2 = &#39;b&#39;;
    switch (ch1)
    {
    case &#39;a&#39;:
        switch (ch2)
        {
        case &#39;a&#39;:
            printf(&quot;aaa&quot;);
            break;
        case &#39;b&#39;:
            printf(&quot;bbb&quot;);
            break;
        }
    case &#39;b&#39;:
        printf(&quot;ccc&quot;);
        break;
    }
    return 0;
}</code></pre>
<p>程序运行结果：<span class="blank"></span></p>
<p><strong>【解答】</strong> bbbccc</p>
</dd>
<dt><span>第 4 题</span></dt>
<dd>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
int main()
{
    char a[20] = &quot;kill&quot;;
    char s[20] = &quot;case&quot;, *p;
    int i, j;
    for (p = s; *p; p++)
    {
        j = 0;
        while (*p &gt;= a[j] &amp;&amp; a[j] != &#39;\0&#39;)
            j++;
        for (i = strlen(a); i &gt;= j; i--)
            a[i + 1] = a[i];
        a[j] = *p;
    }
    printf(&quot;%s&quot;, a);
    return 0;
}</code></pre>
<p>程序运行结果：<span class="blank"></span></p>
<p><strong>【解答】</strong> acekills</p>
</dd>
<dt><span>第 5 题</span></dt>
<dd>
<pre><code>#include &lt;stdio.h&gt;
int main() {
    short int i, j, k=10;
    for (i=0; i&lt;2; i++)
    {
       k++;
       {
           short int k=0;
           for (j=0; j&lt;=3; j++)
           {
               if (j % 2) continue;
               k++;
           }
       }
       k++;
    }
    printf(&quot;k=%d\n&quot;, k);
    return 0;
}</code></pre>
<p>程序运行结果：<span class="blank"></span></p>
<p><strong>【解答】</strong> <code>k=14</code></p>
</dd>
</dl>
</div>

## 五、编程应用题（共 31 分，写在试卷其它地方时请务必注明）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>第 1 题</span></dt>
<dd>
<p>（9 分）已知二项式定理如下： <span class="tex-math tex-display">\begin{aligned}
(x+y)^n = {}&amp;\binom{n}{0}x^n y^0 + \binom{n}{1}x^{n-1}y^1 + \binom{n}{2}x^{n-2}y^2 + \cdots\\
&amp;+\binom{n}{n-1}x^1 y^{n-1} + \binom{n}{n}x^0 y^n
\end{aligned}</span> 其中 <span class="tex-math">\displaystyle\binom{n}{k} = \frac{n!}{k!(n-k)!}</span>。</p>
<p>完成 fact 和 coef 函数，分别实现求阶乘、求 n 次二项式展开式的各项系数的功能：</p>
<pre><code>int fact(int n) { //返回n的阶乘，不考虑整数溢出的情况
​
}
int * coef(int n) { //求n次二项式展开式的各项系数
//1.要求在计算二项式系数时，调用fact函数计算阶乘；
//2.当参数n&lt;0时，返回NULL;当n&gt;=0时，返回由malloc函数生成的存储空间的起始地址，该空间存放n次二项式系数序列。
​
}</code></pre>
<p><strong>【解答】</strong> </p>
<pre><code>int fact(int n) {
    int a=1;
    for(int i=1; i&lt;=n; ++i) a*=i;
    return a;
}
int * coef(int n) {
    if(n&lt;0) return NULL;
    int *p=(int *)malloc(sizeof(int)*(n+1));
    int *q=p;
    for(int i=0; i&lt;=n; ++i){
        *q=fact(n)/fact(i)/fact(n-i);
        ++q;
    }
    return p;
}</code></pre>
</dd>
<dt><span>第 2 题</span></dt>
<dd>
<p>（10 分）以下程序实现从文件中读不超过 100 个数据并求中位数，请补全两个函数的内容：</p>
<pre><code>#include &lt;stdio.h&gt;
#define N 100
int readdata(char *fname,int d[]);
int median(int d[],int n);
int main() {
    int data[N],n;
    char fn[N];
    printf(&quot;请输入文件名：\n&quot;);
    scanf(&quot;%s&quot;,fn); //fn中存放输入的文件名
    if((n=readdata(fn,data))==0) { //打开文件失败，或未能从文件中读取数据
        printf(&quot;No data.\n&quot;);
        return -1;
    }
    printf(&quot;中位数是%d\n&quot;,median(data,n));
}
int readdata(char *fname,int d[]) {
//将文件fname中的数据读入数组d中并返回数据个数
//打开文件失败，或未能从文件中读取数据时返回0
​
}
int median(int d[],int n) { //返回中位数
//用冒泡法对数组d中的n个数据排序，如果数据个数是奇数，则中间那个数据是中位数；
//如果数据个数是偶数，则中间那2个数据的算术平均值取整是中位数.
​
}</code></pre>
<p><strong>【解答】</strong> </p>
<pre><code>int readdata(char *fname,int d[]) {
    FILE *fp;  int cnt=0;
    if(!(fp=fopen(*fname,&quot;r&quot;))) return 0;
    while(fscanf(fp,&quot;%d&quot;,d)!=EOF) ++d, ++cnt;   fclose(fp);
    return cnt;
}
int median(int d[],int n) {
    for(int i=0; i&lt;n-1; ++i)
        for(int j=0; j&lt;n-1-i; ++j)
            if(d[j]&gt;d[j+1]){
                int t=d[j];
                d[j]=d[j+1];
                d[j+1]=t;
            }
    if(n%2==1) return d[n/2];
    else return (d[n/2-1]+d[n/2])/2;
}</code></pre>
<p><span class="exam-errata">（勘误：手写答案 <code>fopen(*fname,"r")</code> 中的 <code>*fname</code> 应为 <code>fname</code>）</span></p>
</dd>
<dt><span>第 3 题</span></dt>
<dd>
<p>（12 分）以下程序循环接收从键盘输入的无序词条（词条是只包含小写字母、标点符号与空格，且以小写字母开头的字符串），边接收边按字典序（从 a 到 z 的顺序）插入到链表形式的词典中。</p>
<pre><code>#include&lt;stdio.h&gt;
#include&lt;stdlib.h&gt;
#include&lt;string.h&gt;
struct dict {
    char *entry; //指向存放词条的动态空间
    struct dict* next; //后向指针
};
struct dict *sortdict(struct dict *head, struct dict *pdict);
void printdict(struct dict *head);
int main() {
    struct dict *head=NULL;
    char str[100],*pstr;
    int slen;
    gets(str);
    while(slen=strlen(str)) //循环从键盘接收词条，直至遇到空行结束循环
    { //本语句块应实现如下功能，请补全语句：
      //1.根据每个词条的长度分配动态空间并将词条放入其中
      //2.创建struct dict*类型的结点，并将entry指针指向上述动态空间
      //3.调用sortdict函数，将结点插入到链表中
​
        gets(str);
    }
    printdict(head); //打印链表中所有的字符串
}
struct dict *sortdict(struct dict *head, struct dict *ps) { //按字典序插入结点
    //本函数将结点ps按字典序插入head指向的链表中，请补全语句
​
}
void printdict(struct dict *head) { //本函数打印链表中所有的词条，请补全语句
​
}</code></pre>
<p><strong>【解答】</strong> main 函数循环体中补全：</p>
<pre><code>pstr=(char *)malloc(sizeof(char)*(slen+1));
struct dict *pd=(struct dict *)malloc(sizeof(struct dict));
pd-&gt;entry=pstr;
for(int i=0; i&lt;slen; ++i){
    *pstr=str[i];
    ++pstr;
}
*pstr=&#39;\0&#39;;  head=sortdict(head,pd);</code></pre>
<p>sortdict 与 printdict 函数，以及辅助函数 check：</p>
<pre><code>struct dict *sortdict(struct dict *head, struct dict *ps) {
    if(!head){
        head=ps;
        return head;
    }
    int check(char *a, char* b);
    if(check(head-&gt;entry, ps-&gt;entry)){
        ps-&gt;next=head;
        return ps;
    }
    for(struct dict *p=head; p-&gt;next &amp;&amp; check(ps-&gt;entry, p-&gt;entry); p=p-&gt;next);
    ps-&gt;next=p-&gt;next;
    p-&gt;next=ps;
    return head;
}
void printdict(struct dict *head) {
    struct dict *p=head;
    while(p){
        printf(&quot;%s \n&quot;, p-&gt;entry);
        p=p-&gt;next;
    }
}
int check(char *a, char *b){
    while(*p &amp;&amp; *b &amp;&amp; *a==*b){
        ++a;
        ++b;
    }
    if(!*b) return 1;
    if(*b&lt;=*a) return 1;
    return 0;
}</code></pre>
<p><span class="exam-note">（注：答题者在 check 函数后自注：好像可以直接用 <code>strcmp(a,b)</code>）</span></p>
<p><span class="exam-errata">（勘误：check 函数 while 条件中的 <code>*p</code> 原文如此，疑为 <code>*a</code>；sortdict 中 for 循环内定义的 <code>p</code> 在循环外使用，且新结点的 <code>next</code> 未初始化为 <code>NULL</code>）</span></p>
</dd>
</dl>
</div>
