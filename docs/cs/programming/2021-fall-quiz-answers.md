---
title: "2021 年秋季学期计算机程序设计小测参考解答"
---

# 2021 年秋季学期计算机程序设计小测参考解答

<div class="exam-links">

[试题](/cs/programming/2021-fall-quiz) / **答案** / [试题+答案](/cs/programming/2021-fall-quiz-with-answers) · [下载 PDF（64 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/programming/pdf/2021-fall-quiz-answers.pdf) · [LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/programming/latex/2021-fall-quiz/2021-fall-quiz.tex)

</div>

## 一、选择题（1.5 × 10 + 2 × 10 = 35 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>14.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>15.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>16.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>17.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>18.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>19.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>20.</span></dt>
<dd>
<p>D</p>
</dd>
</dl>
</div>

## 二、单项填空题（2 × 5 = 10 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>2.5</p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><code>360,216</code></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><code>{2,-1,2,1}</code></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><code>100,f</code></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>静态局部变量</p>
</dd>
</dl>
</div>

## 三、程序填空题（第 4 题 4 分，2 × 13 + 4 = 30 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>① <code>x==a[i]</code>② <code>i</code>③ <code>-1</code></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>① <code>if(s[*k] &lt; s[p]) *k = p</code></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>① <code>i&lt;100</code>② <code>i&lt;100</code>③ <code>j&lt;100-i</code>④ <code>a[j]&gt;a[j+1]</code></p>
<p>⑤ <code>a[j]+a[j+1]</code>⑥ <code>a[j]-a[j+1]</code>⑦ <code>a[j]-a[j+1]</code>⑧ <code>i   \item[{4.}]   \cn{1} \lstinline</code>s[j++]=(s[i]==’c’)? ’ ’:s[i];!</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>① <code>*sptr++</code></p>
</dd>
</dl>
</div>

## 四、程序设计题（5 + 10 + 10 = 25 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;math.h&gt;
void main()
{
    int n, sqrt_of_n, i;
    int m=0; //计数器，打印换行用
    for (n=2;n&lt;2021;n=n+1)
    {
        sqrt_of_n=sqrt(n);
        for (i=2; i&lt;=sqrt_of_n; i++)//嵌套循环
            if (n%i==0) break;//不是素数
​
        if (i&lt;sqrt_of_n+1)
        {//是合数
            m++;
            printf(&quot;%d&quot;,n);
            if (m%5==0) printf(&quot;\n&quot;);//每8个换行
        }
    }
}</code></pre>
<p><span class="exam-errata">（勘误：注释“每8个换行”与代码 <code>m%5==0</code> 不一致，按题意应为每 5 个换行）</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<pre><code>void transpose(int a[5][5])
{   int b[5][5];
    for(i=0; i&lt;5; i++)      //矩阵转置
        for(j=0; j&lt;5; j++)
            b[i][j]=a[j][i];
    for(i=0; i&lt;5; i++)      //矩阵复制
        for(j=0; j&lt;5; j++)
            a[i][j]=b[i][j];
    return;
}
​
void multiply(int a[5][5])
{
    int b[5][5];
    for(i=0; i&lt;5; i++)      //矩阵转置
        for(j=0; j&lt;5; j++)
            b[i][j]=a[j][i];
​
    int c[5][5]={0},i,j,k,s; //矩阵相乘
    for(i=0; i&lt;5; i++)  //A 矩阵的行
        for(j=0; j&lt;5; j++) { //B 矩阵的列
            for(k=s=0; k&lt;5; k++) c[i][j]+=a[i][k]*b[k][j];
​
    for(i=0; i&lt;5; i++)      //矩阵复制
        for(j=0; j&lt;5; j++)
            a[i][j]=c[i][j];
    return;
}</code></pre>
<p><span class="exam-note">（注：参考代码照原卷录入：<code>transpose</code> 中 <code>i</code>、<code>j</code> 未声明，<code>multiply</code> 中 <code>i</code>、<code>j</code> 先使用后声明，且“B 矩阵的列”处的 <code>{</code> 未配对闭合）</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<pre><code>#include&lt;stdio.h&gt;
int main(void)
{   int a[1958];
    int *p=a;
    for(int i=1; i&lt;1958; i++)
        scanf(&quot;%d&quot;, p+i);
​
    for(int i=1; i&lt;n; i++)
    {
        int j=0;
        while( (*(p+j)&gt;*(p+i)) &amp;&amp; (j&lt;i))//查询a[i]所插入的位置
            j++;
        if(i != j)  //a[i]可以往前移动到a[j]的位置
        {   int temp = *(p+i); //先暂时保存a[i]的值
            for(int k = i; k &gt; j; k--)
                *(p+k) = *(p+k-1);
            *(p+j) = temp; //将保存的a[i]的值赋值给a[j]
        }
    }
    return 0;
}</code></pre>
<p><span class="exam-note">（注：参考代码照原卷录入：其中 <code>n</code> 未定义（应为 1958），输入从 <code>a[1]</code> 开始读入）</span></p>
</dd>
</dl>
</div>
