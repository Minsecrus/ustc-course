---
title: "2018 年秋季学期数据结构及其算法期末试卷（A 卷）参考解答"
---

# 2018 年秋季学期数据结构及其算法期末试卷（A 卷）参考解答

<div class="exam-links">

阅读：[试题](/cs/data-structures/2018-fall-final) / **答案** / [试题+答案](/cs/data-structures/2018-fall-final-with-answers) · [📄 查看 PDF](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/pdf/2018-fall-final-answers.pdf) · [⬇️ 下载 PDF（63 KB）](https://raw.githubusercontent.com/Minsecrus/ustc-course/main/courses/cs/data-structures/pdf/2018-fall-final-answers.pdf) · [🧾 LaTeX 源码](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/latex/2018-fall-final/2018-fall-final.tex) · [🗂️ 原始文件 1](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/raw/2018-fall-final-1.pdf) · [🗂️ 原始文件 2](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/raw/2018-fall-final-2.pdf) · [🗂️ 原合集](https://github.com/Minsecrus/ustc-course/blob/main/courses/cs/data-structures/raw/data-structures-solutions-2017-2018.md)

</div>

## 一、选择题（共 15 分，1–11 每题 1 分，其余 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>C</p>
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
<p>A</p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>D</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p>B</p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>11.</span></dt>
<dd>
<p>C</p>
</dd>
<dt><span>12.</span></dt>
<dd>
<p>A</p>
</dd>
<dt><span>13.</span></dt>
<dd>
<p>A</p>
</dd>
</dl>
</div>

## 二、填空题（共 15 分，1–5 每题 1 分，其余 2 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p><code>S==NULL</code></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p><span class="tex-math">O(d(n+rd))</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p><span class="tex-math">O(n^2)</span></p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p><span class="tex-math">n+1</span>；<span class="tex-math">2</span></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p><span class="tex-math">o(\sqrt{n})</span>（原文如此）</p>
</dd>
<dt><span>6.</span></dt>
<dd>
<p><span class="tex-math">9</span></p>
</dd>
<dt><span>7.</span></dt>
<dd>
<p><span class="tex-math">994</span></p>
</dd>
<dt><span>8.</span></dt>
<dd>
<p><span class="tex-math">81</span></p>
</dd>
<dt><span>9.</span></dt>
<dd>
<p><span class="tex-math">5</span></p>
</dd>
<dt><span>10.</span></dt>
<dd>
<p><span class="tex-math">3</span></p>
</dd>
</dl>
</div>

## 三、应用题（共 50 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<p>1)、2) <span class="tex-math tex-display">\begin{cases}4x+2x+3=\dfrac{180}{V}\\[2mm] 8x+3x+4=\dfrac{324}{V}\end{cases}\Rightarrow\begin{cases}x=7\\ V=4\end{cases}</span></p>
<p>3) <span class="tex-math">1000+(20\times4+5\times3+2)\times V=1388</span></p>
</dd>
<dt><span>2.</span></dt>
<dd>
<p>哈希表：</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">0</th>
<th style="text-align: center;">1</th>
<th style="text-align: center;">2</th>
<th style="text-align: center;">3</th>
<th style="text-align: center;">4</th>
<th style="text-align: center;">5</th>
<th style="text-align: center;">6</th>
<th style="text-align: center;">7</th>
<th style="text-align: center;">8</th>
<th style="text-align: center;">9</th>
<th style="text-align: center;">10</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: center;">33</td>
<td style="text-align: center;">11</td>
<td style="text-align: center;">35</td>
<td style="text-align: center;">13</td>
<td style="text-align: center;">1</td>
<td style="text-align: center;">48</td>
<td style="text-align: center;"></td>
<td style="text-align: center;"></td>
<td style="text-align: center;">19</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">30</td>
</tr>
</tbody>
</table>
</div>
<p>删除 35 后查找成功的平均查找长度：<span class="tex-math">\dfrac{1+2+2+4+2+1+1+3}{8}=2</span></p>
</dd>
<dt><span>3.</span></dt>
<dd>
<p>1) 两条路径如下（箭头由子结点指向父结点，L/R 表示该结点是父结点的左/右孩子），交于 126：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2018-fall-final-answers-fig-01.svg" alt="图 1" loading="lazy" /></span></div>
</div>
<p>2) <code>504,2018,1009,252,126,506,1013,253</code></p>
<p>3) 略</p>
</dd>
<dt><span>4.</span></dt>
<dd>
<p>1) DFS 生成树：</p>
<div class="center">
<div class="tikz-fig-block"><span class="tikz-fig"><img src="/assets/cs/data-structures/2018-fall-final-answers-fig-02.svg" alt="图 2" loading="lazy" /></span></div>
</div>
<p>2)</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"></th>
<th style="text-align: center;">V1</th>
<th style="text-align: center;">V2</th>
<th style="text-align: center;">V3</th>
<th style="text-align: center;">V4</th>
<th style="text-align: center;">V5</th>
<th style="text-align: center;">V6</th>
<th style="text-align: center;">V7</th>
<th style="text-align: center;">V8</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">最早开始时间</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">29</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">20</td>
</tr>
<tr>
<td style="text-align: left;">最晚开始时间</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">29</td>
<td style="text-align: center;">25</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">20</td>
</tr>
</tbody>
</table>
</div>
<p>3)</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: left;"></th>
<th style="text-align: center;"><span class="tex-math">a_1</span></th>
<th style="text-align: center;"><span class="tex-math">a_2</span></th>
<th style="text-align: center;"><span class="tex-math">a_3</span></th>
<th style="text-align: center;"><span class="tex-math">a_4</span></th>
<th style="text-align: center;"><span class="tex-math">a_5</span></th>
<th style="text-align: center;"><span class="tex-math">a_6</span></th>
<th style="text-align: center;"><span class="tex-math">a_7</span></th>
<th style="text-align: center;"><span class="tex-math">a_8</span></th>
<th style="text-align: center;"><span class="tex-math">a_9</span></th>
<th style="text-align: center;"><span class="tex-math">a_{10}</span></th>
<th style="text-align: center;"><span class="tex-math">a_{11}</span></th>
<th style="text-align: center;"><span class="tex-math">a_{12}</span></th>
<th style="text-align: center;"><span class="tex-math">a_{13}</span></th>
<th style="text-align: center;"><span class="tex-math">a_{14}</span></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;">最早开始时间</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">9</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">25</td>
</tr>
<tr>
<td style="text-align: left;">最晚开始时间</td>
<td style="text-align: center;">0</td>
<td style="text-align: center;">5</td>
<td style="text-align: center;">7</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">10</td>
<td style="text-align: center;">13</td>
<td style="text-align: center;">15</td>
<td style="text-align: center;">14</td>
<td style="text-align: center;">6</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">18</td>
<td style="text-align: center;">20</td>
<td style="text-align: center;">25</td>
</tr>
</tbody>
</table>
</div>
<p>4) <code>V1-V2-V7-V8-V6-V5</code>；<code>V1-V2-V7-V6-V5</code>；<code>V1-V2-V3-V7-V8-V6-V5</code>；<code>V1-V2-V3-V7-V6-V5</code></p>
</dd>
<dt><span>5.</span></dt>
<dd>
<p>1)</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">56</th>
<th style="text-align: center;">53</th>
<th style="text-align: center;">40</th>
<th style="text-align: center;">47</th>
<th style="text-align: center;">35</th>
<th style="text-align: center;">38</th>
<th style="text-align: center;">25</th>
<th style="text-align: center;">41</th>
<th style="text-align: center;">23</th>
<th style="text-align: center;">17</th>
<th style="text-align: center;">27</th>
<th style="text-align: center;">31</th>
</tr>
</thead>
<tbody>
</tbody>
</table>
</div>
<p>2)</p>
<div class="center">
<table>
<thead>
<tr>
<th style="text-align: center;">53</th>
<th style="text-align: center;">47</th>
<th style="text-align: center;">40</th>
<th style="text-align: center;">41</th>
<th style="text-align: center;">35</th>
<th style="text-align: center;">38</th>
<th style="text-align: center;">25</th>
<th style="text-align: center;">31</th>
<th style="text-align: center;">23</th>
<th style="text-align: center;">17</th>
<th style="text-align: center;">27</th>
<th style="text-align: center;">56</th>
</tr>
</thead>
<tbody>
</tbody>
</table>
</div>
</dd>
<dt><span>6.</span></dt>
<dd>
<pre><code>1234
1432
3214
3412</code></pre>
</dd>
</dl>
</div>

## 四、算法设计（共 20 分）

<div class="exam-body" v-pre>
<dl class="exam-list">
<dt><span>1.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<pre><code>void GetMinVal(NODE* pHead,int&amp; minx){
    return minx=pHead-&gt;next?min(minx,min(GetMinVal(pHead-&gt;next),pHead-&gt;next-&gt;val)):pHead-&gt;val;
}</code></pre>
<p>（参考答案代码原文如此：<code>void</code> 函数带返回值，递归调用缺少参数。）</p>
</dd>
<dt><span>(2)</span></dt>
<dd>
<pre><code>void SortLinkedList(NODE* pHead){
    for(NODE* i=pHead-&gt;next,k;i;i=i-&gt;next){
        k=i;
        for(NODE* j=i-&gt;next;j;j=j-&gt;next)
            if(j-&gt;val&lt;k-&gt;val)j=k;
        if(i!=k)swap(i-&gt;val,k-&gt;val);
    }
}</code></pre>
<p>（参考答案代码原文如此：<code>k</code> 应声明为 <code>NODE*</code>，<code>j=k</code> 应为 <code>k=j</code>。）</p>
</dd>
</dl>
</dd>
<dt><span>2.</span></dt>
<dd>
<dl class="exam-list">
<dt><span>(1)</span></dt>
<dd>
<pre><code>bool Check(const node* pBTree){
    if(!pBTree)return 1;
    if(pBTree-&gt;lChild&amp;&amp;pBTree-&gt;lChild-&gt;val&gt;pBTree-&gt;val)return 0;
    if(pBTree-&gt;rChild&amp;&amp;pBTree-&gt;rChild-&gt;val&lt;pBTree-&gt;val)return 0;
    return Check(pBTree-&gt;lChild)&amp;&amp;Check(pBTree-&gt;rChild);
}</code></pre>
</dd>
<dt><span>(2)</span></dt>
<dd>
<pre><code>void Calc(const node* p,int&amp; nodeNum,int&amp; sum,int dep=1){
    if(!p)return;
    sum+=dep++;
    nodeNum++;
    Check(p-&gt;lChild,nodeNum,sum,dep);
    Check(p-&gt;rChild,nodeNum,sum,dep);
}
double ASL(const node* p){
    if(!p)return 0;
    int nodeNum=0,sum=0;
    Calc(p,nodeNum,sum);
    return (double)sum/nodeNum;
}</code></pre>
<p>（参考答案代码原文如此：<code>Calc</code> 中的两处递归调用写成了 <code>Check</code>。）</p>
</dd>
</dl>
</dd>
</dl>
</div>
