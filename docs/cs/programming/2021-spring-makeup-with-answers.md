---
title: "2021 年春季学期计算机程序设计补考试卷及参考解答"
---

# 2021 年春季学期计算机程序设计补考试卷及参考解答

<div class="exam-links">

[试题](/cs/programming/2021-spring-makeup) / [答案](/cs/programming/2021-spring-makeup-answers) / **试题+答案** · [下载 PDF（105 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2021-spring-makeup-with-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2021-spring-makeup/2021-spring-makeup.tex)

</div>

## 一、选择题（每题 1 分，共 22 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>表示关系 <span class="tex-math">12\le x\le y</span> 的 C 语言表达式为：（）</p>
<p>A) <code>(12&lt;=x)&amp;(x&lt;=y)</code>B) <code>(x&gt;=12)&amp;&amp;(x&lt;=y)</code>C) <code>12&lt;=x&lt;=y</code>D) <code>(x&gt;=12)||(x&lt;=y)</code></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>若已知 <code>int a=5</code>，<code>double b=2</code>，则表达式 <code>a/b+1</code> 的值为（）</p>
<p>A) 1B) 2C) 3D) 3.5</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>下列形式中不合法的常量是（）</p>
<p>A) <code>2.E8</code>B) <code>-.28</code>C) <code>-028</code>D) <code>2e-8</code></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>已知 a、b 是 <code>short int</code> 型变量（占用 2 个字节），<code>a = 32767</code>，计算 <code>b = a++</code> 后，a、b 的值分别为多少（）</p>
<p>A) <code>a = 32767; b = 32767;</code>B) <code>a = 32768; b = 32768;</code></p>
<p>C) <code>a = -32767; b = 32768;</code>D) <code>a = -32768; b = 32767;</code></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>x、i、j、k 都是 <code>int</code> 型变量，执行表达式 <code>x=(i=31, j=25, k=16)</code> 后 x 的值是（）</p>
<p>A) 0B) 31C) 25D) 16</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>构成 C 程序的三种基本结构是（）</p>
<p>A) 顺序结构、转移结构、递归结构B) 顺序结构、嵌套结构、递归结构</p>
<p>C) 顺序结构、选择结构、循环结构D) 选择结构、循环结构、嵌套结构</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>下列优先级最低的算符是（）</p>
<p>A) <code>=</code>B) <code>&amp;</code>C) <code>||</code>D) <code>&amp;&amp;</code></p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>若有 <code>int a=100,b;</code> 则关于循环语句 <code>for(b=100;a!=b;++a,++b) printf("***");</code> 的正确说法是（）</p>
<p>A) 循环体只执行一次B) 死循环C) 循环体一次也不执行D) 输出 <code>***</code></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>已知 <code>int a=5, b=8, c=6</code>，那么 <code>a &lt; b &gt; c + 1</code> 的值是（）</p>
<p>A) 0B) 1C) 2D) 7</p>
<p><strong>【解答】</strong> A</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>若有 <code>char ch[] = "abc"</code>，则 <code>ch[3]</code> 的内容是（）</p>
<p>A) <code>'c'</code>B) 未知C) 不合法D) <code>'\0'</code></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>C 语言中的标识符只能由三种字符构成，分别是：英文字母、（）</p>
<p>A) 下划线、点号B) 数字、点号C) 数字、下划线D) 下划线、所有可打印字符</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>设有 <code>char s[5],c;</code> 则调用 <code>scanf</code> 能正确读入数据的是（）</p>
<p>A) <code>scanf("  C) \lstinline</code>scanf("</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>有程序段如下，下面描述中正确的是（）</p>
<pre><code>int k=10;
while(k=0)  k=k-1;</code></pre>
<p>A) while 循环体执行 10 次B) 循环是无限循环</p>
<p>C) 循环体语句一次也不执行D) 循环体语句执行 1 次</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>设 a、b 为 <code>double</code> 型变量，且 <code>a=5.5</code>、<code>b=2.5</code>，则表达式 <code>(int)a+b/b</code> 的值是（）</p>
<p>A) 6.500000B) 6C) 3D) 6.000000</p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>设 <code>int x=1, y=1;</code> 表达式 <code>(!x||y--)</code> 的值是（）</p>
<p>A) 0B) 1C) 2D) <span class="tex-math">-1</span></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>有定义 <code>double (*p1)[4];</code> 其中标识符 p1 是（）</p>
<p>A) 4 个指向 <code>double</code> 型变量的指针</p>
<p>B) 指向 4 个 <code>double</code> 型变量的函数指针</p>
<p>C) 一个指向由 4 个 <code>double</code> 型元素组成的一维数组的指针</p>
<p>D) 具有 4 个指针元素的一维数组，每个元素都指向 <code>double</code> 型量</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>以下对指针说法正确的是（）</p>
<p>A) 指针是地址B) 指针不能为空C) 指针是一种数据类型D) 指针中可以存放多个变量</p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>以下哪个不是 C 语言的数据类型（）</p>
<p>A) 枚举B) 字符串C) 数组D) 空类型</p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>C 程序中，若函数无返回值，则应该对函数说明的类型是（）</p>
<p>A) <code>int</code>B) <code>null</code>C) <code>char</code>D) <code>void</code></p>
<p><strong>【解答】</strong> D</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>若有定义 <code>int a[3][4];</code> 则对 a 数组元素不正确的引用是（）</p>
<p>A) <code>a[0][2*1]</code>B) <code>a[1][3]</code>C) <code>a[0][4]</code>D) <code>a[4-2][0]</code></p>
<p><strong>【解答】</strong> C</p>
</dd>
<dt><span>21.</span></dt>
<dd>
<p>设有如下定义：<code>struct jan{int a;float b;}c2,*p;</code> 若有 <code>p=&amp;c2;</code> 则对 c2 中的成员 a 的正确引用是（）</p>
<p>A) <code>(*p).c2.a</code>B) <code>(*p).a</code>C) <code>p-&gt;c2.a</code>D) <code>p.c2.a</code></p>
<p><strong>【解答】</strong> B</p>
</dd>
<dt><span>22.</span></dt>
<dd>
<p>以下不正确的描述是（）</p>
<p>A) 使用 while 和 do-while 循环时，循环变量初始化的操作应在循环语句之前完成</p>
<p>B) while 循环是先判断表达式后执行循环体语句</p>
<p>C) do-while 和 for 循环均是先执行循环体语句，后判断表达式</p>
<p>D) for、while、do-while 循环中的循环体均可以由空语句构成</p>
<p><strong>【解答】</strong> C</p>
</dd>
</dl>
</div>

## 二、填空（每空 1 分，共 8 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>定义 <code>char a= 'B';</code> 语句 <code>printf("    \textbf{【解答】}\  \lstinline</code>b@</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>设有定义：<code>int a[2][3]={1,2,3,4,5,6},(*p)[3]=a;</code> 则 <code>*(*a+1)</code> 的值为<span class="blank"></span>，<code>*(*(a+1))</code> 的值为<span class="blank"></span>，<code>*p[1]</code> 的值为<span class="blank"></span>，<code>(*p)[1]</code> 的值为<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 2；4；4；2</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>文件操作时主要用到的两个指针是<span class="blank"></span>和<span class="blank"></span>。</p>
<p><strong>【解答】</strong> 文件指针；文件读写位置指针</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>字符串结束标识是<span class="blank"></span>。</p>
<p><strong>【解答】</strong> <code>'\0'</code></p>
</dd>
</dl>
</div>

## 三、程序填空（每空 1 分，共 10 分）

<div class="exam-body" v-pre>
<p>在程序有编号处填上适当的语句，使程序实现题目要求的功能。</p>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>将数组中元素顺序逆转。</p>
<pre data-escapechar="`"><code>#include &quot;stdio.h&quot;
invert(int *s, int num)
{ int *t,k;
  t=s+num;
  while(`\blank{1}`)
  {  k=*s; *s=*t; `\blank{2}`;
     `\blank{3}`;
     `\blank{4}`;
  }
}
int main()
{ int i,n=10,a[10]={1,2,3,4,5,6,7,8,9,10};
  invert(`\blank{5}`);
  for(i=0;i&lt;10;i++)
    printf(&quot;%d &quot;,a[i]);
  printf(&quot;\n&quot;);
  return 0;
}</code></pre>
<p><strong>【解答】</strong> ① <code>s&lt;t</code> ② <code>*t=k</code> ③ <code>++s</code> ④ <code>--t</code> ⑤ <code>a,n-1</code></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>求出 2<span class="tex-math">\sim</span>2000 间所有素数，并把它们写入文本文件“prime.txt”中，每行写 5 个素数。</p>
<pre data-escapechar="`"><code>#include &quot;stdio.h&quot;
#include &quot;math.h&quot;
int main( )
{  int i, j, k, s=0;
   FILE  *fp;
   if(`\blank{6}`==NULL)
   {  printf(&quot;can&#39;t create file\n&quot;);
      exit(0);
   }
   for(i=2; i&lt;2000 ; i++)
   {  for(k=(int)sqrt(i), j=2; `\blank{7}`; j++)
         if(`\blank{8}`) break;
      if(j&gt;k)
      {  fprintf(`\blank{9}`);
         s=s+1;
         if(s%5 ==0) `\blank{10}`;
      }
   }
   return 0;
}</code></pre>
<p><strong>【解答】</strong> ⑥ <code>(fp=fopen("prime.txt","w"))</code> ⑦ <code>j&lt;=k+1</code> ⑧ <code>i  ⑨ \lstinline</code>fp," ⑩ <code>fprintf(fp,"\n")</code></p>
</dd>
</dl>
</div>

## 四、写出程序运行结果（每小题 4 分，共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<pre><code>#include&lt;stdio.h&gt;
#define S(a,b) a*b
int main()
{
    int x=3,y=4;
    int s;
    s=S(x+y,x-y);
    printf(&quot;s=%d,x=%d,y=%d\n&quot;,s,x,y);
    return 0;
}</code></pre>
<p><strong>【解答】</strong> </p>
<pre><code>s=11,x=3,y=4</code></pre>
</dd>
<dt><span>2.</span></dt>
<dd>
<pre><code>#include&lt;stdio.h&gt;
struct m{
    int x;
    int *y;
} *p;
int a[4]={12,33,-40,100};
struct m b[4]={{10,&amp;a[2]},{9,&amp;a[3]},{8,&amp;a[0]},{7,&amp;a[1]}};
int  main()
{   p=b;
    printf(&quot;%d\n&quot;,++p-&gt;x);
    printf(&quot;%d\n&quot;,(++p)-&gt;x);
    printf(&quot;%d\n&quot;,++(*p-&gt;y));
    return 0;
}</code></pre>
<p><strong>【解答】</strong> </p>
<pre><code>11
9
101</code></pre>
</dd>
<dt><span>3.</span></dt>
<dd>
<pre><code>#include&lt;stdio.h&gt;
void fun(int *a)
{
    a[0]=a[1];
}
int main()
{   int a[10]={10,9,8,7,6,5,4,3,2,1},i;
    for(i=2;i&gt;=0;i--)
        fun(&amp;a[i]);
    for(i=0;i&lt;10;i++)
        printf(&quot;%d &quot;,a[i]);
    printf(&quot;\n&quot;);
    return 0;
}</code></pre>
<p><strong>【解答】</strong> </p>
<pre><code>7 7 7 7 6 5 4 3 2 1</code></pre>
</dd>
<dt><span>4.</span></dt>
<dd>
<pre><code>#include&lt;stdio.h&gt;
int test(int *a,int b[]) {
    a[1]=3;(*a)++;*(b+2)=7;
    printf(&quot;in:a1=%d,b2=%d\n&quot;,*(a+1),b[2]); }
int main()
{   int a[3],b[4],*pa,*pb;
    pa=a,pb=b;test(pa,pb);
    printf(&quot;a1=%d,b2=%d\n&quot;,*(a+1),b[2]);
}</code></pre>
<p><strong>【解答】</strong> </p>
<pre><code>in:a1=3,b2=7
a1=3,b2=7</code></pre>
</dd>
<dt><span>5.</span></dt>
<dd>
<pre><code>#include &lt;stdio.h&gt;
int main()
{   int i,j=0,a=0;
    for(i=0;i&lt;5;i++)
        do{
            if(j%3)break;
            a++; ++j;
        }while(j&lt;10);
    printf(&quot;%d,%d\n&quot;,j,a);
    return 0;
}</code></pre>
<p><strong>【解答】</strong> </p>
<pre><code>1,1</code></pre>
</dd>
</dl>
</div>

## 五、编程应用题（共 40 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>（10 分）编写函数，从键盘接收一个十进制正整数，将其转换成 2 进制的形式输出。</p>
<p><strong>【解答】</strong> 原解答此题仅批注“进制转换不考” EXAMNOTEE</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>（12 分）五个人名存储为 <code>char *name[]={"Peter", "Mike", "String", "Alen", "Refel"};</code> 编程实现按字典序对人名进行排序并输出，功能函数要求如下：</p>
<p>① 编写比较字符串大小的函数 strcompare</p>
<p>② 编写将人名按字典次序从小到大排序的函数 strsort</p>
<p>③ 编写 main 函数，分别调用上述函数②和函数③，完成题目要求的功能<span class="exam-errata">（勘误：疑为“函数①和函数②”）</span></p>
<p><strong>【解答】</strong> <span class="exam-no-ans">（暂无对应参考解答。）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>（18 分）学生记录如下，创建链表存储若干学生记录，直到输入 <code>'#'</code> 结束，之后通过输入一个学号查找某个学生对应的记录并输出该生的全部信息。</p>
<pre><code>struct student
{   char name[16];   //姓名
    char no[10];     //学号
    float score;     //成绩
    struct student *next;
};</code></pre>
<p><strong>【解答】</strong> </p>
<pre><code>int main(){
    struct student *head,*p,*q;  q=(struct student *)malloc(sizeof(struct student));
    while(1){
        struct student *now=(struct student *)malloc(sizeof(struct student));
        scanf(&quot;%s&quot;,now-&gt;name);
        if((now-&gt;name)[0]==&#39;#&#39;) break;
        scanf(&quot;%s&quot;,now-&gt;no);
        scanf(&quot;%f&quot;,now-&gt;score);
        if(head==NULL) head=p=now;
        else p-&gt;next=now;
    }
    scanf(&quot;%s&quot;,q-&gt;no);
    while(strcmp(head-&gt;no,q-&gt;no)) head=head-&gt;next;
    printf(&quot;%s\n%s\n%f\n&quot;,head-&gt;name,head-&gt;no,head-&gt;score);
}</code></pre>
<p><span class="exam-errata">（勘误：原解答中 <code>scanf("%f",now-&gt;score)</code> 漏写 <code>&amp;</code>；<code>head</code> 未初始化为 <code>NULL</code>；<code>else</code> 分支后未执行 <code>p=now</code>，且未置 <code>next</code> 为 <code>NULL</code>）</span></p>
</dd>
</dl>
</div>
