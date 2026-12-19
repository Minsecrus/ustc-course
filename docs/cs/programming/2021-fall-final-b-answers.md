---
title: "2021 年秋季学期计算机程序设计期末试卷（B 卷）参考解答"
---

# 2021 年秋季学期计算机程序设计期末试卷（B 卷）参考解答

<div class="exam-links">

[试题](/cs/programming/2021-fall-final-b) / **答案** / [试题+答案](/cs/programming/2021-fall-final-b-with-answers) · [下载 PDF（87 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2021-fall-final-b-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2021-fall-final-b/2021-fall-final-b.tex)

</div>

<div class="exam-body" v-pre>
<p><span class="exam-note">（注：答案以官方参考答案为准；“另一份学生解答”为另一份学生整理的解答（含说明），与官方答案不一致处并列给出）</span></p>
<h2 class="unnumbered" id="一单选题共-26-分第-1sim20-题每题-1-分第-21sim24-题每题-1.5-分">一、单选题（共 26 分，第 1<span class="tex-math">\sim</span>20 题每题 1 分，第 21<span class="tex-math">\sim</span>24 题每题 1.5 分）</h2>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>B</p>
<p><span>【另一份学生解答】</span>D。main 函数可以被其他函数及其自己调用，也可以添加命令行参数。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>A</p>
<p><span>【另一份学生解答】</span>A。B 不能数字开头，C 保留关键字，D 中 <code>.</code> 在标识符中是非法字符。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>B</p>
<p><span>【另一份学生解答】</span>B。执行 case 10 和 case 11 中的内容。</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>D</p>
<p><span>【另一份学生解答】</span>D（其实空格有问题）。</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>B</p>
<p><span>【另一份学生解答】</span>B。<code>p[1*3+0]</code> 也就是 <code>a[1][0]</code>，也就是第四个元素。</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>B</p>
<p><span>【另一份学生解答】</span>B。表示内容为 <code>r-&gt;id</code>。</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>D</p>
<p><span>【另一份学生解答】</span>D。<code>(*++p)[1]</code> 即 <code>a[1][1]</code>，<code>(*p)[1]</code> 即 <code>p[0][1]</code>。</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>D</p>
<p><span>【另一份学生解答】</span>D。<code>*p2</code> 是 char 类型，参数不对。</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>B</p>
<p><span>【另一份学生解答】</span>B。<code>x</code> 末尾有 <code>'\0'</code>，<code>y</code> 无。</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>B</p>
<p><span>【另一份学生解答】</span>B。A 是数组类型，C 不合法，D 是函数类型。</p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>A</p>
<p><span>【另一份学生解答】</span>A。<code>ps</code> 是指针，在 64 位程序中大小为 8 字节；<code>*ps</code> 是 char 类型；ps 数组有 10+1（<code>'\0'</code>）个元素；buffer 字符串有 5 个元素；数组大小为 6（<code>'\0'</code>）。</p>
</dd>
<dt><span>21.</span></dt>
<dd>
<p>C</p>
<p><span>【另一份学生解答】</span>D。NULL 表示不指向任意内容，具体根据编译器实现，一般为 0x0。</p>
</dd>
<dt><span>22.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>23.</span></dt>
<dd>
<p>C</p>
<p><span>【另一份学生解答】</span>C。<code>++</code> 最后执行。</p>
</dd>
<dt><span>24.</span></dt>
<dd>
<p>D</p>
</dd>
</dl>
</div>

## 二、多选题（共 9 分，每题 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>ACD</p>
<p><span>【另一份学生解答】</span>AD。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>BD</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>ABD</p>
<p><span>【另一份学生解答】</span>ABD。预处理命令可以在其他位置（似乎是任意位置，例如 <code>#ifdef</code>），预处理命令由预处理器处理，不由编译器（核心）处理，不属于 C 语言本身。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>BC</p>
<p><span>【另一份学生解答】</span>BC。D：<code>a</code> 大小是 11，该种初始化方式会添加 <code>'\0'</code>。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>BCD</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>ABCD</p>
<p><span>【另一份学生解答】</span>ABD。C 语言的早期版本只允许在函数开头定义局部变量，因此可以认为 C 正确（现在版本允许在函数内的任意大括号内定义局部变量，只在该大括号内可用）。</p>
</dd>
</dl>
</div>

## 三、填空（共 10 分，每空 1 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(1) 213.82 <span class="exam-errata">（勘误：按 <code>%-4.2f</code> 四舍五入输出应为 213.83）</span></p>
<p><span>【另一份学生解答】</span>213.83。</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>(2) 1</p>
<p><span>【另一份学生解答】</span>1。<code>\X41</code> 表示用 16 进制表示的 ASCII 码。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(3) 11</p>
<p><span>【另一份学生解答】</span>11。10 个字符加 <code>'\0'</code>。</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(4) 0</p>
<p><span>【另一份学生解答】</span>0。<code>*p++</code> 是取 <code>p</code> 指向内容，为 <code>'0'</code>，然后把 <code>p</code> 自增，<code>'0'</code> 值是 48，不是 0。</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(5) 200(6) 100</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>(7)</p>
<pre><code>(x&gt;=&#39;A&#39; &amp;&amp; y&gt;=&#39;A&#39; &amp;&amp; x&lt;=&#39;Z&#39; &amp;&amp; y&lt;=&#39;Z&#39; || x&gt;=&#39;a&#39; &amp;&amp; y&gt;=&#39;a&#39; &amp;&amp; x&lt;=&#39;z&#39; &amp;&amp; y&lt;=&#39;z&#39;)</code></pre>
<p><span>【另一份学生解答】</span></p>
<pre><code>(((x&gt;=&#39;a&#39;)&amp;&amp;(x&lt;=&#39;z&#39;&gt;))&amp;&amp;((y&gt;=&#39;a&#39;)&amp;&amp;y&lt;=&#39;z&#39;))
||(((x&gt;=&#39;A&#39;)&amp;&amp;(x&lt;=&#39;Z&#39;))&amp;&amp;((y&gt;=&#39;A&#39;)&amp;&amp;(y&lt;=&#39;Z&#39;)))</code></pre>
<p><span class="exam-errata">（勘误：学生解答中 <code>(x&lt;=’z’&gt;)</code> 多了一个 <code>&gt;</code>）</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>(8) 0</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>(9) <span class="tex-math">-1</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>(10) 0</p>
<p><span>【另一份学生解答】</span>0。表达式等价于 <code>a[2][0]</code>，未被初始化赋值的部分。</p>
</dd>
</dl>
</div>

## 四、程序填空题（共 30 分，每空 1.5 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>(1) <code>a[i]&amp;j==0</code> <span class="exam-errata">（勘误：疑为 <code>a[i]%j==0</code>）</span>(2) <code>break</code>(3) <code>j==a[i]</code>(4) <code>a</code></p>
<p><span>【另一份学生解答】</span>(1) <code>(a[i]   \item[{2.}]   (5) \lstinline!j=0!\qquad (6) \lstinline!str!\qquad (7) \lstinline</code>str[i]!=’’| 或 <code>i&lt;strlen(str)</code></p>
<p>(8) <code>str[i]&gt;='A'&amp;&amp;str[i]&lt;='Z'||str[i]&gt;='a'&amp;&amp;str[i]&lt;='z'</code></p>
<p><span>【另一份学生解答】</span>(7) <code>str[i]!='\0'</code>；(8) <code>((str[i]&gt;='a')&amp;&amp;(str[i]&lt;='z'))||((str[i]&gt;='A')&amp;&amp;(str[i]&lt;='Z'))</code>；其余同上。</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>(9) <code>N+1</code>(10) <code>m</code>(11) <code>i-1</code>(12) <code>m</code></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>(13) <code>salary/500</code>(14) <code>return salary*0.05;</code>(15) <code>return salary*0.15;</code></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>(16) <code>mid+1</code>(17) <code>mid</code> 或 <code>(mid)</code>(18) <code>mid-1</code>(19) <code>-1</code>(20) <code>a,N,key</code> 或 <code>a,11,key</code></p>
<p><span>【另一份学生解答】</span>(18) <code>mid</code>；(20) 未给出；其余同上。</p>
</dd>
</dl>
</div>

## 五、编程题（共 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><span class="exam-note">（注：官方参考答案未给出编程题解答，以下为另一份学生解答）</span></p>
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
<p><span class="exam-note">（注：以下为另一份学生解答）</span></p>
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
<p><span class="exam-note">（注：以下为另一份学生解答）</span></p>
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
