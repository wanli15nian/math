# 目录

第1讲 向量的定义与线性运算....1  
第 2 讲 向量的数量积与坐标运算....11  
第 3 讲 向量综合....19  
第 4 讲 复数的概念与四则运算....26  
第 5 讲 复数的三角表示....35  
第6讲 空间几何体的表面积和体积....47  
第 7 讲 平面的性质及异面直线....57  
第8讲 平面证明的综合....67  
第9讲 垂直证明的综合....75  
第 10 讲 空间距离和角度....85  
第 11 讲 统计....94  
第 12 讲 回归直线方程与统计综合....106  
第 13 讲 概率....116  
第 14 讲 古典概型与几何概型....124

# 第 1 讲 向量的定义与线性运算

# 思维导航 把握体系·心明所学

![](images/textbook2/7b34a394cf70ac216c6ba45851e181fe8e8e4a7311a44c75f4b76ac5c116f29d.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["向量的定义与线性运算"] --> B["向量"]
  A --> C["线性运算"]
  B --> D["矢量 VS 数量\n有向线段\n向量\n模、零向量、单位向量\n相等、平行、共线向量"]
  C --> E["平行四边形定则\n加法\n减法\n数乘\n运算律"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook2/a6bc44fefe88438cdb7f51b59b68d927e81c5c5dbf344eafe5d51294613efb5d.jpg)

# 知识点一 向量的基本概念

(1) 向量的定义: 既有\_\_\_\_又有\_\_\_\_的量叫做向量.  
(2) 表示方法: 有向线段的 \_\_\_\_ 表示向量的大小, 用箭头所指的方向表示向量的方向.  
用字母 a, b, ... 或 $\overrightarrow{AB}$ , $\overrightarrow{CD}$ 表示.  
（3）模：向量的\_\_\_\_叫向量的模，记作 $|\vec{a}|$ 或 $|\vec{AB}|$ .  
（4）零向量：长度为\_\_\_\_的向量叫做零向量，记作 $\vec{0}$ ；零向量的方向是\_\_\_\_的.  
(5) 单位向量: 长度为\_\_\_\_的向量叫做单位向量. 单位向量的方向不确定.  
(6) 相等的向量: 长度相等且\_\_\_\_的向量.  
(7) 相反的向量: 长度相等且\_\_\_\_的向量. 零向量的相反向量还是零向量.  
（8）共线向量：方向\_\_\_\_的向量叫共线向量，也称\_\_\_\_向量.

规定:零向量与\_\_\_\_共线.

# 典例精讲 掌握要点·学以致用

![](images/textbook2/93bc71904010ab05e0048172e4049bd5ad817e6d4c0886eda4d4e05753ccd47d.jpg)

# 题型一 向量基本概念的理解

![](images/textbook2/e560a58f3734f5ebab2c17149180b116968cdac502fd86e4759cec9f44bad05d.jpg)

# 例题1

下列命题正确的是\_\_\_\_.

（1）起点不同,但方向相同且模相等的几个向量是相等的向量;  
(2) A、B、C、D 为平面上四点，若 $\overrightarrow{AB}=\overrightarrow{DC}$ ，则 $\overrightarrow{AD}=\overrightarrow{BC}$ .  
(3) 若 $\overrightarrow{a} // \overrightarrow{b}$ ， $\overrightarrow{b} // \overrightarrow{c}$ ，则 $\overrightarrow{a} // \overrightarrow{c}$ .

(4) 若 $\vec{a}$ ， $\vec{b}$ 共线，且 $|\vec{a}| = |\vec{b}|$ ，则 $\vec{a} = \vec{b}$ .  
(5) 若 $\left|\vec{a}\right|=\left|\vec{b}\right|$ ，则 $\vec{a}=\vec{b}$ .  
(6) 若 $\left|\vec{a}\right|>\left|\vec{b}\right|$ 则 $\vec{a}>\vec{b}$ .  
(7) 若 $\vec{a}=\vec{b}$ ，则 $\left|\vec{a}\right|=\left|\vec{b}\right|$ .  
（8）相等向量一定共线，不相等的向量一定不共线.  
(9) A, B, C, D 是不共线的四点，则 $\overrightarrow{AB} = \overrightarrow{DC}$ 等价于 ABCD 是平行四边形.

# 变式1

（1）判断下列命题是否正确.

①向量 $\overrightarrow{AB}$ 与 $\overrightarrow{CD}$ 是共线向量，则A、B、C、D四点必在一直线上；  
②单位向量都相等;  
③任一向量与它的相反向量不相等;  
④共线的向量，若起点不同，则终点一定不同；  
⑤零向量是没有方向的.

(2) 命题 “若 $a \parallel b$ , $b \parallel c$ ，则 $a \parallel c$ ” （）

A. 总成立

B. 当 $a \neq 0$ 时成立

C. 当 $b \neq 0$ 时成立

D. 当 $c \neq 0$ 时成立

# 要点精析 用心理解·牢记新知

![](images/textbook2/ab5020ffd4d4613833008a29a35e42b69730f5786c2af234fa1cf23959d19d6e.jpg)

# 知识点二 向量的加法和减法

# 1. 向量的加法法则

(1)三角形法则

![](images/textbook2/c68db1e0f80b58dc70da6471386b0ba2e8428e8b6220ba74af7630913df879bb.jpg)

如图所示，已知非零向量 $a, b$ ，在平面内任取一点 $A$ ，作 $\overrightarrow{AB} = a, \overrightarrow{BC} = b$ ，则向量\_\_\_\_叫做 $a$ 与 $b$ 的和(或和向量)，记作\_\_\_\_，即 $a + b = \overrightarrow{AB} + \overrightarrow{BC} =$ \_\_\_\_.上述求两个向量和的作图法则，叫做向量求和的三角形法则.

对于零向量与任一向量 a 的和有 $a+0=$ \_\_\_\_ + \_\_\_\_ = \_\_\_\_.

(2)平行四边形法则

![](images/textbook2/5600e49a267a4b0c51cc4d33011dd27563cf314cce1d7727bcb9b44b7b21e861.jpg)

如图所示，已知两个不共线向量 a, b，作 $\overrightarrow{OA}=a$ ， $\overrightarrow{OB}=b$ ，则 O、A、B 三点不共线，以 \_\_\_\_，\_\_\_\_为邻边作 \_\_\_\_，则对角线上的向量 \_\_\_\_=a+b，这个法则叫做两个向量求和的平行四边形法则.

2. 向量加法的运算律

(1)交换律： $a+b=$ \_\_\_\_.  
(2)结合律： $(a+b)+c=$ \_\_\_\_.

3. 向量的减法

(1)定义： $a-b=a+(-b)$ ，即减去一个向量相当于加上这个向量的\_\_\_\_。  
(2)作法：在平面内任取一点 O，作 $\overrightarrow{OA}=a,\quad\overrightarrow{OB}=b$ ，则向量 a-b= \_\_\_\_.如图所示.

![](images/textbook2/ec2ad15f8ca73bb1ac78c51f006b793b9292f4376d6d164f5d66d6329228e9be.jpg)

<details>
<summary>text_image</summary>

B
a-b
b
O
a
A
</details>

(3)几何意义: 如果把两个向量的始点放在一起, 则这两个向量的差是以减向量的终点为 , 被减向量的终点为 的向量.

# 典例精讲 掌握要点·学以致用

![](images/textbook2/90a2a183803311b2ecb48d12093c4ad53330373b33586e72ad73538e345126c9.jpg)

# 题型二 向量的加减法

![](images/textbook2/2a5a4500f0568dce78e6250cdb947f4444808145dd9c88c7f5bc6fb3a0fce3eb.jpg)

# 例题2

设 $E$ 是平行四边形ABCD外一点，如图所示，化简下列各式：

![](images/textbook2/819f3f7bcd46df8ac17ad05ede67a159b9807577fd121aae879cc65b2274f925.jpg)

(1) $\vec{DE}+\vec{EA}=$ \_\_\_\_;  
(2) $\overrightarrow{BE}+\overrightarrow{AB}+\overrightarrow{EA}=$ \_\_\_\_;  
(3) $\overrightarrow{DE}+\overrightarrow{CB}+\overrightarrow{EC}=$ \_\_\_\_;  
(4) $\overrightarrow{BA}+\overrightarrow{DB}+\overrightarrow{EC}+\overrightarrow{AE}=$ \_\_\_\_.

# 变式2

（1）如图，在平行四边形ABCD中，O是对角线的交点，下列结论正确的是( )

![](images/textbook2/0e2bc3f643c42de1efb869703865352bef0542783d82898856845e3708d81873.jpg)

$$
A. \overrightarrow {A B} = \overrightarrow {C D}, \overrightarrow {B C} = \overrightarrow {A D}
$$

$$
B. \overrightarrow {A D} + \overrightarrow {O D} = \overrightarrow {D A}
$$

$$
C \overrightarrow {A O} + \overrightarrow {O D} = \overrightarrow {A C} + \overrightarrow {C D}
$$

$$
D. \overrightarrow {A B} + \overrightarrow {B C} + \overrightarrow {C D} = \overrightarrow {D A}
$$

(2) 如图所示，在梯形 ABCD 中， $AD \parallel BC$ ，AC 与 BD 交于 O 点，则 $\overrightarrow{BA} - \overrightarrow{BC} - \overrightarrow{OA} + \overrightarrow{OD} + \overrightarrow{DA} =$ \_\_\_\_ .

![](images/textbook2/cda11835a0d512d14c152e8ccbce8fcfaf96f3b940aed6a886fbe379dedeab4a.jpg)

(3) 如图所示, 已知 $O$ 到平行四边形的三个顶点 $A 、 B 、 C$ 的向量分别为 $a, b, c$ , 则 $\overrightarrow{OD} =$ \_\_\_\_ (用 $a, b, c$ 表示).

![](images/textbook2/36939afd7afe21a4275f358b9953716120e4b953a106607a9f6c729cef972ac3.jpg)

# 要点精析 用心理解·牢记新知

![](images/textbook2/ceead19c12c17cc309677b2c493dcc4cb395341f673ad9dd4ae27ab8fbd0a11e.jpg)

# 知识点三 向量的数乘

1. 向量数乘运算

实数 $\lambda$ 与向量 a 的积是一个 \_\_\_\_ ，这种运算叫做向量的 \_\_\_\_ ，记作 \_\_\_\_ 。

其中：

(1) $|\lambda a|=$ \_\_\_\_.

(2) $\lambda a(a\neq0)$ 的方向 $\left\{\begin{aligned}& 当$_ & 时，与a方向相同\\ & 当$_ & 时，与a方向相反\end{aligned}\right.$ ;

特别地，当 $\lambda=0$ 或 a=0 时，0a= \_\_\_\_ 或 $\lambda0=$ \_\_\_\_ .

2. 向量数乘的运算律

(1) $\lambda(\mu a)=$ \_\_\_\_.

(2) $(\lambda+\mu)a=$ \_\_\_\_.

(3) $\lambda(a+b)=$ \_\_\_\_.

特别地，有 $(- \lambda) a = \_\_\_\_\_\_ = \_\_\_\_\_\_\; \lambda (a - b) = \_\_\_\_\_\_.$

3. 共线向量定理

向量 $a (a \neq 0)$ 与 $b$ 共线，当且仅当有唯一一个实数 $\lambda$ ，使

4. 平面向量基本定理

(1)定理：如果 $e_1, e_2$ 是同一平面内的两个\_\_\_\_向量，那么对于这一平面内的\_\_\_\_向量 $a$ ，\_\_\_\_实数 $\lambda_1, \lambda_2$ ，使 $a =$ \_\_\_\_.  
(2)基底：把\_\_\_\_的向量 $e_{1}$ ， $e_{2}$ 叫做表示这一平面内\_\_\_\_向量的一组基底.

# 典例精讲 掌握要点·学以致用

![](images/textbook2/435951b656590d711c1bdfe654d0fb6a8049dd093f4ec10aef3eb090f1fcb596.jpg)

# 题型二 向量的线性运算

# 例题3

（1）设 $e_1$ ， $e_2$ 是两个不共线的向量，若向量 $m = -e_{1} + ke_{2}(k\in R)$ 与向量 $n = e_2 - 2e_1$ 共线，则( )

A. $k = 0$

B. k=1

C. k=2

D. $k = \frac{1}{2}$

（2）若 $2\left(y - \frac{1}{3} a\right) - \frac{1}{2} (c + b - 3y) + b = 0$ ，其中 $a, b, c$ 为已知向量，则向量 $y =$ \_\_\_\_.

# 变式3

（1）已知向量 $\overrightarrow{a}$ 、 $\overrightarrow{b}$ ，且 $\overrightarrow{AB} = \overrightarrow{a} + 2\overrightarrow{b}$ ， $\overrightarrow{BC} = -5\overrightarrow{a} + 6\overrightarrow{b}$ ， $\overrightarrow{CD} = 7\overrightarrow{a} - 2\overrightarrow{b}$ ，则一定共线的三点是（

A. B、C、D

B. A、B、C

C. A、B、D

D. A、C、D

（2）在 $\triangle ABC$ 中，点 $D$ 在线段 $CB$ 的延长线上，且 $\overrightarrow{CD} = 4\overrightarrow{BD} = r\overrightarrow{AB} + s\overrightarrow{AC}$ ，则 $r - s$ 等于（

A. 0

$B.\frac{4}{5}$

$C.\frac{8}{3}$

D. 3

# 例题4

已知向量 $\overline{e_{1}}, \overline{e_{2}}$ 是平面向量的一组基底，则下列各组向量中，能作为基底的是\_\_\_\_。

① $2\overrightarrow{e_1} -\overrightarrow{e_2}$ 与 $2\overrightarrow{e_1} +\overrightarrow{e_2}$

② $\overrightarrow{e_{1}}-\overrightarrow{e_{2}}$ 与 $2\overrightarrow{e_{1}}+\overrightarrow{e_{2}}$

③ $\overrightarrow{e_{1}}-2\overrightarrow{e_{2}}$ 与 $2\overrightarrow{e_{1}}-4\overrightarrow{e_{2}}$

④-2 $\overrightarrow{e_{1}}-\overrightarrow{e_{2}}$ 与 $\overrightarrow{e_{1}}+3\overrightarrow{e_{2}}$

# 例题5

两个非零向量 a、b 不共线.

（1）若 $A\overrightarrow{B} = a + b$ ， $B\overrightarrow{C} = 2a + 8b$ ， $C\overrightarrow{D} = 3(a - b)$ ，求证： $A$ 、 $B$ 、 $D$ 三点共线；  
(2) 求实数 k 使 $ka + b$ 与 $2a + kb$ 共线.

# 变式5

（1）设 $a, b$ 是不共线的两个向量，已知 $\overrightarrow{AB} = 2\overrightarrow{a} + k\overrightarrow{b}$ ， $\overrightarrow{BC} = \overrightarrow{a} + \overrightarrow{b}$ ， $\overrightarrow{CD} = \overrightarrow{a} - 2\overrightarrow{b}$ ，若 $A, B, D$ 三点共线，求实数 $k$ 的值.

（2）设两个非零向量 $\overrightarrow{e_1}$ 、 $\overrightarrow{e_2}$ 不共线，如果 $\overrightarrow{AB} = 2\overrightarrow{e_1} + 3\overrightarrow{e_2},\overrightarrow{BC} = 6\overrightarrow{e_1} + 23\overrightarrow{e_2},\overrightarrow{CD} = 4\overrightarrow{e_1} -8\overrightarrow{e_2}$ 求证： $A,B,D$ 三点共线.

# 例题6

设 $P$ 是正六边形 $OABCDE$ 的中心，若 $\overrightarrow{OA} = \vec{a}$ ， $\overrightarrow{OE} = \vec{b}$ ，试用向量 $\vec{a}$ ， $\vec{b}$ 表示 $\overrightarrow{OB}$ 、 $\overrightarrow{OC}$ 、 $\overrightarrow{OD}$ .

![](images/textbook2/94fb39a669bc130daae4fff269862c5a0a82d495e9112d5a7fd3fad55c0134aa.jpg)

<details>
<summary>text_image</summary>

A
B
P
O
C
E
D
</details>

# 变式6

（1）如图所示，E、F 是四边形 ABCD 的对角线 AC、BD 的中点，已知 $\overrightarrow{AB} = \vec{a}, \overrightarrow{CD} = \vec{c}$ ，求向量 $\overrightarrow{EF}$ .

![](images/textbook2/f5f19aaf1d831f02dfca0af0e9df74fde023f803c365311018ccc43716b96040.jpg)

<details>
<summary>text_image</summary>

Geometric diagram of a tetrahedron with labeled vertices A, B, C, D and internal points E, F, showing directional arrows.
</details>

(2) 如图, $O$ 为线段 $A_{0}A_{201}$ 外一点, 若 $A_{0}, A_{1}, A_{2}, A_{3}, \ldots, A_{201}$ 中任意相邻两点的距离相等, $\overrightarrow{OA_0} = \overrightarrow{a}$ , $\overrightarrow{OA_{201}} = \overrightarrow{b}$ , 用 $\overrightarrow{a}$ , $\overrightarrow{b}$ 表示 $\overrightarrow{OA_0} + \overrightarrow{OA_1} + \overrightarrow{OA_2} + \cdots + \overrightarrow{OA_{201}}$ , 其结果为 ( )

![](images/textbook2/7da9aaf0cdb6c6884ebb09344d9788de1d2d961e21788b55346db6ef23d8a3a5.jpg)

<details>
<summary>text_image</summary>

A_{201}
A_2
A_1
O
A_0
</details>

A. $100(\vec{a} +\vec{b})$

B. $101(\vec{a} +\vec{b})$

C. $201(\vec{a} + \vec{b})$

D. $202(\vec{a} + \vec{b})$

# 例题7

O、A、B、C 为平面上不同四点，记 $\overrightarrow{OA}=\vec{a},\overrightarrow{OB}=\vec{b},\overrightarrow{OC}=\vec{c}$ ，且 A、B、C 三点共线，证明: 存在两实数 $\alpha,\beta$ ，满足 $\alpha+\beta=1$ ，使 $\vec{c}=\alpha\vec{a}+\beta\vec{b}$ .

# 变式7

如图所示，已知 $\triangle AOB$ 中，点 $C$ 是以 $A$ 为中点的点 $B$ 的对称点， $\overrightarrow{OD} = 2\overrightarrow{DB}$ ， $DC$ 和 $OA$ 交于点 $E$ ，设 $\overrightarrow{OA} = a$ ， $\overrightarrow{OB} = b$ .

(1)用 a 和 b 表示向量 $\overrightarrow{OC}$ 、 $\overrightarrow{DC}$ ;  
(2)若 $\overrightarrow{OE}=\lambda\overrightarrow{OA}$ ，求实数 $\lambda$ 的值.

![](images/textbook2/52c700bf16f308ad069407184e00b355316702c4f33ef808eb57688dc6c5dd75.jpg)

<details>
<summary>text_image</summary>

B
D
A
E
O
C
</details>

# 例题8

如图所示，在 $\triangle ABC$ 中，点M是BC的中点，设 $\overrightarrow{AB}=\overrightarrow{a}$ ， $\overrightarrow{AC}=\overrightarrow{b}$ ，点N在AC上，且AN=2NC，AM与BN相交于点P， $AP=\lambda AM$ ，求：(1) $\lambda$ 的值 (2)用 $\overrightarrow{a}$ ， $\overrightarrow{b}$ 表示 $\overrightarrow{CP}$ .

![](images/textbook2/0dc3e7a70704f7eb52a324f858258250aced51ae30810bea1049d0811d1491ab.jpg)

<details>
<summary>text_image</summary>

A
P
N
B
M
C
</details>

# 变式8

（1）如图，在 $\triangle ABC$ 中， $\overrightarrow{AN} = \frac{1}{3}\overrightarrow{NC}$ ， $P$ 是 $BN$ 上的一点，若 $\overrightarrow{AP} = m\overrightarrow{AB} + \frac{2}{9}\overrightarrow{AC}$ ，则实数 $m$ 的值为（ ）

![](images/textbook2/5730e54aafd8f55f71159ac50347bc226f54f5e1a73b90dd1daa9f70ff8e5960.jpg)

<details>
<summary>text_image</summary>

Geometric diagram of triangle ABC with internal points P and N, showing segments and intersections
</details>

A. 1

B. $\frac{1}{3}$

C. $\frac{1}{9}$

D. 3

（2）已知非零向量 $\overrightarrow{OA},\overrightarrow{OB}$ 不共线，且 $2\overrightarrow{OP} = x\overrightarrow{OA} +y\overrightarrow{OB}$ ，若 $\overrightarrow{PA} = \lambda \overrightarrow{AB}\big(\lambda \in R\big)$ ，则 $x,y$ 满足的关系是（）

A. $x + y - 2 = 0$

B. $2x + y - 1 = 0$

C. $x + 2y - 2 = 0$

D. $2x + y - 2 = 0$

# 课后巩固 勤看笔记·独立完成

1. 把平面上所有的单位向量平移到相同的起点上，那么它们的终点所构成的图形是（）

A. 一条线段

B. 一段圆弧

C. 两个孤立点

D. 一个圆

2. 设 $a$ 是非零向量, $\lambda$ 是非零实数, 下列结论中正确的是 ( )

A. $a$ 与 $\lambda a$ 的方向相反

B. $\pmb{a}$ 与 $\lambda^2\pmb{a}$ 的方向相同

C. $| - \lambda a|\geq |a|$

D. $| - \lambda a|\geq |\lambda |\cdot a$

3. 在 $\triangle ABC$ 中， $\overrightarrow{AD} = 2\overrightarrow{DC}$ ， $\overrightarrow{BA} = a$ ， $\overrightarrow{BD} = b$ ， $\overrightarrow{BC} = c$ ，则下列等式成立的是（）

A. c=2b-a

B. c=2a-b

C. $c=\frac{3a}{2}-\frac{b}{2}$

D. $c=\frac{3b}{2}-\frac{a}{2}$

4. 在 $\triangle ABC$ 中， $M$ 为边 $BC$ 上任意一点， $N$ 为 $AM$ 的中点， $\overrightarrow{AN} = \lambda \overrightarrow{AB} + \mu \overrightarrow{AC}$ ，则 $\lambda + \mu$ 的值为（）

A. $\frac{1}{2}$

B. $\frac{1}{3}$

C. $\frac{1}{4}$

D. 1

5. 已知点 $O, A, B$ 不在同一条直线上，点 $P$ 为该平面上一点，且 $2\overrightarrow{OP} = 2\overrightarrow{OA} + \overrightarrow{BA}$ ，则（）

A. 点 P 在线段 AB 上

B. 点 $P$ 在线段 $AB$ 的反向延长线上

C. 点 P 在线段 AB 的延长线上

D. 点 P 不在直线 AB 上

6. 向量 $e_1, e_2$ 不共线， $\overrightarrow{AB} = 3(e_1 + e_2)$ ， $\overrightarrow{CB} = e_2 - e_1$ ， $\overrightarrow{CD} = 2e_1 + e_2$ ，给出下列结论：① $A, B, C$ 共线；② $A, B, D$ 共线；③ $B, C, D$ 共线；④ $A, C, D$ 共线，其中所有正确结论的序号为 \_\_\_\_.

7. 在 $\square ABCD$ 中， $\overrightarrow{AB} = a$ ， $\overrightarrow{AD} = b$ ， $\overrightarrow{AN} = 3\overrightarrow{NC}$ ， $M$ 为 $BC$ 的中点，则 $\overrightarrow{MN} =$ \_\_\_\_（用 $a, b$ 表示）.

8. 设 $a, b$ 是两个不共线向量， $\overrightarrow{AB} = 2a + pb$ ， $\overrightarrow{BC} = a + b$ ， $\overrightarrow{CD} = a - 2b$ ，若 $A, B, D$ 三点共线，则实数 $p$ 的值为 \_\_\_\_.

9. 若点 $O$ 是 $\triangle ABC$ 所在平面内的一点，且满足 $|\overrightarrow{OB} -\overrightarrow{OC}| = |\overrightarrow{OB} +\overrightarrow{OC} -2\overrightarrow{OA}|$ ，则 $\triangle ABC$ 的形状\_\_\_\_。

10. 在 $\triangle ABC$ 中， $E$ ， $F$ 分别为 $AC$ ， $AB$ 的中点， $BE$ 与 $CF$ 相交于 $G$ 点，设 $\overrightarrow{AB} = a$ ， $\overrightarrow{AC} = b$ ，试用 $a$ ， $b$ 表示 $\overrightarrow{AG}$ .

![](images/textbook2/7b7891f315a71f19c0736e40a2fbccb576d11b179b4feaadb30c0b27b0e6beff.jpg)

<details>
<summary>text_image</summary>

Geometric diagram of triangle ABC with internal points E, F, G and line segments connecting vertices
</details>

# 第 2 讲 向量的数量积与坐标运算

# 思维导航 把握体系·心明所学

![](images/textbook2/6150c0590c9f9d711b81cc85a1551675dc9a075e57f87d4aaf7e2a0a069aad6b.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["向量的数量积与坐标运算"] --> B["平面向量的基本定理"]
  A --> C["平面向量的坐标运算"]
  A --> D["向量的数量积"]
  A --> E["三角形的四心与平面向量"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook2/c02484524b94d82cde990e6ea995d18f0e031d2e783ea9d66b9b0a463a8a276e.jpg)

# 知识点一 平面向量的坐标运算

# 1. 平面向量基本定理

(1)定理：如果 $e_1, e_2$ 是同一平面内的两个\_\_\_\_向量，那么对于这一平面内的\_\_\_\_向量 $a$ ，\_\_\_\_实数 $\lambda_1, \lambda_2$ ，使 $a =$ \_\_\_\_.  
(2)基底：把\_\_\_\_的向量 $e_{1}$ ， $e_{2}$ 叫做表示这一平面内\_\_\_\_向量的一组基底.

# 2. 平面向量的坐标运算

向量坐标的求法：若 $A(x, y)$ ，则 $\overrightarrow{OA} =$ \_\_\_\_ ，若 $A(x_{1}, y_{1})$ ， $B(x_{2}, y_{2})$ ，则 $\overrightarrow{AB} =$ \_\_\_\_ 。

(1)若 $a=(x_{1}, y_{1})$ , $b=(x_{2}, y_{2})$ ，则 $a+b=$ \_\_\_\_ ;  
(2)若 $a=(x_{1}, y_{1})$ , $b=(x_{2}, y_{2})$ ，则 a-b= \_\_\_\_ ;  
(3)若 $a = (x, y)$ , $\lambda \in R$ , 则 $\lambda a =$ \_\_\_\_.

# 4. 两向量共线的坐标表示

设 $a = (x_{1},y_{1}),b = (x_{2},y_{2}).$

(1)当 $a \parallel b$ 时，有\_\_\_\_。  
(2)当 $a \parallel b$ 且 $x_{2}y_{2} \neq 0$ 时，有 \_\_\_\_。即两向量的相应坐标成比例。

# 5. 若 $\overrightarrow{P_{1}P}=\lambda\overrightarrow{PP_{2}}$ ，则P与 $P_{1}$ 、 $P_{2}$ 三点共线.

当 $\lambda \in$ \_\_\_\_时， $P$ 位于线段 $P_{1}P_{2}$ 的内部，特别地 $\lambda = 1$ 时， $P$ 为线段 $P_{1}P_{2}$ 的中点；  
当 $\lambda \in$ \_\_\_\_时， $P$ 位于线段 $P_{1}P_{2}$ 的延长线上；  
当 $\lambda \in$ \_\_\_\_时， $P$ 位于线段 $P_{1}P_{2}$ 的反向延长线上.

# 典例精讲 掌握要点·学以致用

# 例题1

（1）平行四边形ABCD的三个顶点的坐标分别为 $(-2,1),(-1,3),(3,4)$ ，则顶点 $D$ 的坐标为（）

A. (2,2)

B. (6,0)

C. (0,5)

D. (2,0)

(2) 已知 $A(2,3)$ , $B(-4,5)$ , 则与 $\overrightarrow{AB}$ 共线的单位向量是（）

A. $\vec{e}=(-\frac{3\sqrt{10}}{10},\frac{\sqrt{10}}{10})$

$B\cdot \vec{e} = (-\frac{3\sqrt{10}}{10},\frac{\sqrt{10}}{10})$ 或 $\vec{e} = (\frac{3\sqrt{10}}{10}, - \frac{\sqrt{10}}{10})$

C. $\vec{e}=(-6,2)$

$D\cdot \vec{e} = (-6,2)$ 或 $\vec{e} = (6, - 2)$

（3）若向量 $\vec{a}$ ， $\vec{b}$ 不共线，实数 $x, y$ 满足 $3x\vec{a} + (10 - y)\vec{b} = 2x\vec{b} + (4y + 4)\vec{a}$ ，则 $x =$ \_\_\_\_， $y =$ \_\_\_\_.  
（4）已知 $\vec{a}=(5,4),\vec{b}=(3,2)$ ，则与 $2\vec{a}-3\vec{b}$ 平行的单位向量的坐标为\_\_\_\_。  
（5）已知向量 $\overrightarrow{OA} = (k,12),\overrightarrow{OB} = (4,5),\overrightarrow{OC} = (-k,10)$ ，且 $A$ 、 $B$ 、 $C$ 三点共线，则 $k =$ \_\_\_\_.

# 变式1

（1）如果 $e_1$ 、 $e_2$ 是平面 $\alpha$ 内两个不共线的向量，那么在下列各命题中不正确的有( )

① $\lambda e_{1}+\mu e_{2}(\lambda,\mu\in\boldsymbol{R})$ 可以表示平面 $\alpha$ 内的所有向量；  
②对于平面 $\alpha$ 中的任一向量 a，使 $a=\lambda e_{1}+\mu e_{2}$ 的实数 $\lambda$ 、 $\mu$ 有无数多对；  
③若向量 $\lambda_{1}e_{1}+\mu_{1}e_{2}$ 与 $\lambda_{2}e_{1}+\mu_{2}e_{2}$ 共线，则有且只有一个实数 $\lambda$ ，使 $\lambda_{1}e_{1}+\mu_{1}e_{2}=\lambda(\lambda_{2}e_{1}+\mu_{2}e_{2})$ ;  
④若实数 $\lambda$ 、 $\mu$ 使 $\lambda e_{1} + \mu e_{2} = 0$ ，则 $\lambda = \mu = 0$ .

A. ①②

B. ②③

C. ③④

D. ②

(2) 已知 $\vec{a}=(1,-2)$ ， $\vec{b}=(-3,1)$ ， $\vec{c}=(11,-7)$ ，且 $\vec{c}=x\vec{a}+y\vec{b}$ ，求 x= \_\_\_\_， $y=$ \_\_\_\_ .  
（3）已知向量 $\vec{a} = (2,3),\vec{b} = (-1,2)$ ，若 $m\vec{a} +\vec{b}$ 与 $\vec{a} -2\vec{b}$ 平行，则实数 $m =$  
（4）已知 $A(-1, -2), B(4, 8), C(5, x)$ ，且 $A, B, C$ 三点共线，则 $x =$ \_\_\_\_.

# 例题2

已知向量 $\vec{a} = (-3,2),\vec{b} = (2,1),\vec{c} = (3, - 1),t\in R.$

(1) 求 $\left|\vec{a} + t\vec{b}\right|$ 的最小值及相应的 t 值;  
(2) 若 $\vec{a}-t\vec{b}$ 与 $\vec{c}$ 共线, 求实数 t.

# 要点精析 用心理解·牢记新知

![](images/textbook2/0af757b1daeb8c223ff43bed0cf371645b8baf51c12aaef76b90813fedf3ede6.jpg)

# 知识点二 向量的数量积

1. 平面向量数量积

(1)定义：已知两个非零向量 $a$ 与 $b$ ，我们把数量\_\_\_\_叫做 $a$ 与 $b$ 的数量积(或内积)，记作 $a \cdot b$ ，即 $a \cdot b = |a||b|\cos \theta$ ，其中 $\theta$ 是 $a$ 与 $b$ 的夹角.  
(2)规定：零向量与任一向量的数量积为\_\_\_\_.  
(3)投影：设两个非零向量 $a$ 、 $b$ 的夹角为 $\theta$ ，则向量 $a$ 在 $b$ 方向的投影是 \_\_\_\_，向量 $b$ 在 $a$ 方向上的投影是 \_\_\_\_.

2. 数量积的几何意义

$a \cdot b$ 的几何意义是数量积 $a \cdot b$ 等于 $a$ 的长度 $|a|$ 与 $b$ 在 $a$ 的方向上的投影\_\_\_\_的乘积.

3. 向量数量积的运算律

(1) $a\cdot b=$ \_\_\_\_ (交换律);  
(2) $(\lambda a)\cdot b=$ \_\_\_\_ = \_\_\_\_ (结合律);  
(3) $(a+b)\cdot c=$ \_\_\_\_ (分配律).

4. 平面向量数量积的坐标表示

若 $a = (x_{1}, y_{1})$ ， $b = (x_{2}, y_{2})$ ，则 $a \cdot b =$ \_\_\_\_.

即两个向量的数量积等于\_\_\_\_.

5. 两个向量垂直的坐标表示

设两个非零向量 $a = (x_{1}, y_{1})$ ， $b = (x_{2}, y_{2})$ ，则 $a \perp b \Leftrightarrow$ \_\_\_\_.

6. 平面向量的模

(1)向量模公式：设 $a=(x_{1},y_{1})$ ，则 $|a|=$ \_\_\_\_.  
(2)两点间距离公式：若 $A(x_{1},y_{1})$ ， $B(x_{2},y_{2})$ ，则 $\vert \overrightarrow{AB}\vert =$

7. 向量的夹角公式

设两非零向量 $a = (x_{1},y_{1})$ ， $b = (x_2,y_2)$ ， $a$ 与 $\pmb{b}$ 的夹角为 $\theta$ ，则 $\cos \theta =$ \_\_\_\_ = \_\_\_\_.

# 例题3

已知 $\left|\vec{a}\right|=2,\quad\left|\vec{b}\right|=3,\quad\left|\vec{a}\right|$ 与 $\left|\vec{b}\right|$ 的夹角为 $120^{\circ}$ ，求：

(1) $\vec{a}\cdot\vec{b}$ ;  
(2) $\vec{a}^2 -\vec{b}^2$  
(3) $\left(2\vec{a} -\vec{b}\right)\left(\vec{a} +3\vec{b}\right);$  
(4) $\left|\vec{a}+\vec{b}\right|$

# 变式3

（1）已知 $\left|\vec{a}\right|=7,\quad\left|\vec{b}\right|=2,\quad\vec{a}$ 与 $\vec{b}$ 的夹角为 $60^{\circ}$ ，则 $(\vec{a}-3\vec{b})(\vec{a}+5\vec{b})$ 的值为\_\_\_\_.  
（2）已知向量 $\vec{a}$ 与 $\vec{b}$ 的夹角为 $120^{\circ}$ ，且 $\left|\vec{a}\right| = \left|\vec{b}\right| = 4$ ，那么 $\vec{b} \cdot (2\vec{a} + \vec{b})$ 的值为 \_\_\_\_；  
(3) 已知 $\left|\vec{a}\right|=4$ ， $\left|\vec{b}\right|=3$ ，且 $\vec{a}\cdot\vec{b}=6$ 。

①求 $\left\langle\vec{a},\vec{b}\right\rangle$ 的值;

②求 $\left|\vec{a}+\vec{b}\right|$ 的值.

# 例题4

（1）已知向量 $\vec{a} = (1, n), \vec{b} = (-1, n)$ ，若 $2\vec{a} - \vec{b}$ 与 $\vec{b}$ 垂直，则 $\left|\vec{a}\right| = \underline{\hspace{2cm}}$ 。

（2）设非零向量 $\vec{a} = (x, 2x)$ ， $\vec{b} = (-3x, 2)$ ，且 $\vec{a}$ ， $\vec{b}$ 的夹角为钝角，求 $x$ 的取值范围

（3）已知向量 $\vec{a} = (2,1)$ ， $\vec{a}\cdot \vec{b} = 10$ ， $|\vec{a} +\vec{b}| = 5\sqrt{2}$ ，则 $|\vec{b}| =$ （

A. $\sqrt{5}$

B. $\sqrt{10}$

C. 5

D. 25

（4）设 $\vec{a},\vec{b},\vec{c}$ 是单位向量，且 $\vec{a}\cdot \vec{b} = 0$ ，则 $(\vec{a} -\vec{c})\cdot (\vec{b} -\vec{c})$ 的最小值为（

A.-2

B. $2\sqrt{2} - 2$

C.-1

D. $1 - \sqrt{2}$

# 变式4

(1) $\left|\vec{a}\right|=1,\left|\vec{b}\right|=2,\vec{c}=\vec{a}+\vec{b}$ ，且 $\vec{c}\perp\vec{a}$ ，则向量 $\vec{a}$ 与 $\vec{b}$ 的夹角为（）

A. $30^{\circ}$

B. $60^{\circ}$

C. $120^{\circ}$

D. $150^{\circ}$

(2) 已知 $\vec{a}=(\lambda,2\lambda)$ ， $\vec{b}=(3\lambda,2)$ ，如果 $\vec{a}$ 与 $\vec{b}$ 的夹角为锐角，则 $\lambda$ 的取值范围 \_\_\_\_。

（3）已知 $\left|\vec{a}\right|=2,\left|\vec{b}\right|=1,\vec{a}$ 与 $\vec{b}$ 的夹角为 $\frac{\pi}{3}$ ，那么 $\left|\vec{a}-4\vec{b}\right|$ 等于（）

A. 2

B. $2\sqrt{3}$

C. 6

D. 12

(4) 已知 $\vec{a}$ , $\vec{b}$ 是平面内两个互相垂直的单位向量, 若向量 $\vec{c}$ 满足 $(\vec{a} - \vec{c})(\vec{b} - \vec{c}) = 0$ , 则 $\left|\vec{c}\right|$ 的最大值是 ( )

A. 1

B. 2

C. $\sqrt{2}$

D. $\frac{\sqrt{2}}{2}$

# 例题5

（1）在 $\Delta ABC$ 中，AB=5,AC=7.若O为 $\Delta ABC$ 的外接圆的圆心，则 $\overrightarrow{AO}\cdot\overrightarrow{BC}=$ \_\_\_\_.  
(2)如图，已知 $\Delta ABC$ 中，点M在线段AC上，点P在线段BM上，且满足 $\frac{AM}{MC}=\frac{MP}{PB}=2$ ，若 $|AB|=2,|AC|=3$ ， $\angle BAC=120^{\circ}$ ，则 $\overrightarrow{AP}\cdot\overrightarrow{BC}$ 的值为\_\_\_\_.

![](images/textbook2/e7ffe0c64c8e4f41d10f04d343e9129e2dd5c52b6534cf40e571cb1840781f87.jpg)

<details>
<summary>text_image</summary>

A
P
M
B
C
</details>

# 变式5

如图，在平行四边形 ABCD 中， $\angle BAD=\frac{\pi}{3}$ ，AB=2，AD=1，若 M、N 分别是边 AD、CD 上的点，
且满足 $\frac{MD}{AD}=\frac{NC}{DC}=\lambda$ ，其中 $\lambda\in[0,1]$ ，则 $\overrightarrow{AN}\cdot\overrightarrow{BM}$ 的取值范围是（）

![](images/textbook2/38ceaacdb79034b9a5531f1c993acea3a830474b1fac01ef6aa43fdac469db35.jpg)

<details>
<summary>text_image</summary>

D
M
N
C
A
B
</details>

A. $[-3, -1]$

B. $[-3,1]$

C. $[-1, 1]$

D. $[1, 3]$

# 课后巩固 勤看笔记·独立完成

1. 已知 $a, b$ 为单位向量，其夹角为 $60^{\circ}$ ，则 $(2a - b) \cdot b = (\quad)$

A.-1

B. 0

C. 1

D. 2

2. 已知 $a = (1, \sin^2 x)$ , $b = (2, \sin 2x)$ , 其中 $x \in (0, \pi)$ . 若 $|a \cdot b| = |a||b|$ , 则 $\tan x$ 的值等于（）

A. 1

B. -1

C. $\sqrt{3}$

D. $\frac{\sqrt{2}}{2}$

3. 如图，在矩形 $ABCD$ 中， $AB = \sqrt{2}$ ， $BC = 2$ ，点 $E$ 为 $BC$ 的中点，点 $F$ 在 $CD$ 上，若 $\overrightarrow{AB} \cdot \overrightarrow{AF} = \sqrt{2}$ ，则 $\overrightarrow{AE} \cdot \overrightarrow{BF}$ 的值是（）

![](images/textbook2/344f89df433a484fd05e74cc2f23c157d931003ff9d2c80ff6fb9f63028058df.jpg)

<details>
<summary>text_image</summary>

D
F
C
E
A
B
</details>

A. $\sqrt{2}$

B. 2

C. 0

D. 1

4. 在 $\triangle ABC$ 中， $AB = AC = 2$ ， $BC = 2\sqrt{3}$ ，则 $\overrightarrow{AB} \cdot \overrightarrow{AC} =$ （）

A. $2\sqrt{3}$

B. 2

C. $-2\sqrt{3}$

D.-2

5. 已知 $|a| = 2|b|$ ， $|b| \neq 0$ ，且关于 $x$ 的方程 $x^2 + |a|x - a \cdot b = 0$ 有两相等实根，则向量 $a$ 与 $b$ 的夹角是（）

A. $-\frac{\pi}{6}$

B. $-\frac{\pi}{3}$

C. $\frac{\pi}{3}$

$D.\frac{2\pi}{3}$

6. 向量 $a = (3, 4)$ 在向量 $b = (1, -1)$ 方向上的投影为 \_\_\_\_.

7. 已知平面向量 $a$ 与 $b$ 的夹角等于 $\frac{\pi}{3}$ ，若 $|a| = 2$ ， $|b| = 3$ ，则 $|2a - 3b| =$ \_\_\_\_.

# 第 3 讲 向量综合

# 要点精析

# 用心理解·牢记新知

![](images/textbook2/b039a8a9993452debb608db9399ce05e1f197356bd6437020d48a44ed94e86ae.jpg)

# 知识点一 平面向量与三角形的四心

1. 重心: $\overrightarrow{PA} + \overrightarrow{PB} + \overrightarrow{PC} = \vec{0} \Leftrightarrow P$ 为 $\Delta ABC$ 的重心.  
2.垂心： $\overrightarrow{PA}\cdot \overrightarrow{PB} = \overrightarrow{PB}\cdot \overrightarrow{PC} = \overrightarrow{PC}\cdot \overrightarrow{PA}\Leftrightarrow P$ 为 $\Delta ABC$ 的垂心  
3. 外心： $\left|\overrightarrow{PA}\right|=\left|\overrightarrow{PB}\right|=\left|\overrightarrow{PC}\right|\Leftrightarrow P$ 为 $\Delta ABC$ 的外心；  
4. 内心： $|\overrightarrow{AB}| \overrightarrow{PC} + |\overrightarrow{BC}| \overrightarrow{PA} + |\overrightarrow{CA}| \overrightarrow{PB} = \vec{0} \Leftrightarrow P$ 为 $\Delta ABC$ 的内心；

# 典例精讲

# 掌握要点·学以致用

# 例题1

（1）已知 $A, B, C$ 三点不共线， $O$ 是 $\Delta ABC$ 内的一点，若 $\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} = 0$ ，则 $O$ 是 $\Delta ABC$ 的（）

A. 重心

B. 垂心

C. 外心

D. 内心

（2） $\Delta ABC$ 的外接圆的圆心为O，若 $\overrightarrow{OH} = \overrightarrow{OA} +\overrightarrow{OB} +\overrightarrow{OC}$ ，则 $H$ 是 $\Delta ABC$ 的（ ）

A. 重心

B. 垂心

C. 外心

D. 内心

# 变式1

（1）已知 $A, B, C$ 三点不在同一条直线上， $O$ 是平面 $ABC$ 内一定点， $P$ 是 $\triangle ABC$ 内的一动点，若 $\overrightarrow{OP} - \overrightarrow{OA} = \lambda (\overrightarrow{AB} + \frac{1}{2}\overrightarrow{BC}), \lambda \in [0, +\infty)$ ，则直线 $AP$ 一定过 $\triangle ABC$ 的（）

A. 重心

B. 垂心

C. 外心

D. 内心

(2) 设 O 是平面上一定点，A、B、C 是平面上不共线的三点，动点 P 满足

$\overrightarrow{\mathrm{OP}} = \overrightarrow{\mathrm{OA}} + \lambda (\frac{\overrightarrow{AB}}{\left|\overrightarrow{AB}\right|\cos B} + \frac{\overrightarrow{AC}}{\left|\overrightarrow{AC}\right|\cos C}), \lambda \in (0, +\infty)$ ，则动点P的轨迹一定通过△ABC的（ ）

A. 重心

B. 垂心

C. 外心

D. 内心

（3）O 是平面上一定点，A、B、C 是平面上不共线的三个点，点 P 满足 $\overrightarrow{OP} = \overrightarrow{OA} + \lambda \left( \frac{\overrightarrow{AB}}{\left|\overrightarrow{AB}\right|} + \frac{\overrightarrow{AC}}{\left|\overrightarrow{AC}\right|} \right)$ ， $\lambda\in(0,+\infty)$ ，则P的轨迹一定通过 $\triangle ABC$ 的().

A. 重心

B. 垂心

C. 外心

D. 内心

# 例题2

（1）已知点 O 是 $\Delta ABC$ 内部一点，并且满足 $2\overrightarrow{OA} + 3\overrightarrow{OB} + 5\overrightarrow{OC} = \vec{0}$ ， $\Delta OAC$ 的面积为 $S_{1}$ ， $\Delta ABC$ 的面积为 $S_{2}$ ；则 $\frac{S_{1}}{S_{2}} = (\quad)$

A. $\frac{3}{10}$

B. $\frac{3}{8}$

C. $\frac{2}{5}$

D. $\frac{4}{21}$

# 变式2

（1）已知P为 $\Delta ABC$ 内一点，且 $3\overrightarrow{\mathrm{PA}} +2\overrightarrow{\mathrm{PB}} +\overrightarrow{\mathrm{PC}} = \overrightarrow{0}$ ，则 $S_{\Delta PAB}:S_{\Delta ABC}$ 为（

A. 1:2

B. 1:3

C. 1:5

D. 1:6

（2）设 $O$ 为 $\Delta ABC$ 内一点，已知 $\overrightarrow{OA} + 2\overrightarrow{OB} + 3\overrightarrow{OC} = 3\overrightarrow{AB} + 2\overrightarrow{BC} + \overrightarrow{CA}$ ，则 $S_{\Delta AOB}: S_{\Delta BOC}: S_{\Delta COA} = (\quad)$

A. 1:2:3

B. 2:3:1

C. 3:1:2

D. 3:2:1

# 例题3

（1）在 $\triangle ABC$ 中，已知 $D$ 是 $BC$ 线段上一点，且 $CD = 2BD$ ，设 $\overrightarrow{AB} = \vec{a}$ ， $\overrightarrow{AC} = \vec{b}$ ，用 $\vec{a}$ ， $\vec{b}$ 表示 $\overrightarrow{AD} =$ （ ）

A. $\frac{2}{3}\vec{a} +\frac{1}{3}\vec{b}$

B. $\frac{1}{2}\vec{a} +\frac{1}{2}\vec{b}$

C. $\vec{a} -\frac{1}{3}\vec{b}$

D. $\frac{2}{3}\vec{b} +\frac{1}{3}\vec{a}$

（2）如图，向量 $\overrightarrow{OA}$ 、 $\overrightarrow{OB}$ 、 $\overrightarrow{OC}$ 的终点在一条直线上，且 $\overrightarrow{AC} = -3\overrightarrow{CB}$ 。设 $\overrightarrow{OA} = p$ ， $\overrightarrow{OB} = q$ ， $\overrightarrow{OC} = r$ 则以下等式中成立的是（）

![](images/textbook2/fe26ebdf897fa2f826c5d55254f2a394aaf3f11aabec73bbe912b663e0c7eec9.jpg)

<details>
<summary>text_image</summary>

C
B
r
q
A
p
O
</details>

A. $r = -\frac{1}{2} p + \frac{3}{2} q$

B. $r = -p + 2q$

C. $r = \frac{3}{2} p - \frac{1}{2} q$

D. $r = -q + 2p$

# 变式3

（1）如图，半圆的直径 $AB = 6$ ， $O$ 为圆心， $C$ 为半圆上不同于 $A$ ， $B$ 的任意一点，若 $P$ 为半径 $OC$ 上的动点，则 $(\overrightarrow{PA} +\overrightarrow{PB})\cdot \overrightarrow{PC}$ 的最小值为（）

![](images/textbook2/b49adb5753dff284eb8c72a821c02a318df45969b5de574be0ce039f1b59f3db.jpg)

<details>
<summary>text_image</summary>

Geometric diagram showing a semicircle with inscribed triangle ABC and point P, labeled with vertices A, B, C, O, and P.
</details>

A. $\frac{9}{2}$

B. 9

C. $-\frac{9}{2}$

D. -9

（2）已知 $\vec{a}$ $\vec{b}$ 为单位向量，则 $|\vec{a} +\vec{b}| + |\vec{a} -\vec{b} |$ 的最大值为（

A. $2\sqrt{3}$

B. $\sqrt{3} + 1$

C. 3

D. $2\sqrt{2}$

（3）在 $\Delta ABC$ 中，D是BC的中点，H是AD的中点，过点H作一直线MN分别与边AB，AC交于M，N，若 $\overrightarrow{AM}=x\cdot\overrightarrow{AB}$ ， $\overrightarrow{AN}=y\cdot\overrightarrow{AC}$ ，则 $x+4y$ 的最小值是\_\_\_\_。

（4）在 $Rt\Delta ABC$ 中， $CA = 4$ ， $CB = 3$ ， $M$ ， $N$ 是斜边 $AB$ 上的两个动点，且 $MN = 2$ ，则 $\overrightarrow{CM} \cdot \overrightarrow{CN}$ 的取值范围为（）

A. $\left[2,\frac{5}{2}\right]$

B. $[4,6]$

C. $\left[\frac{119}{25}, \frac{48}{5}\right]$

D. $\left[\frac{144}{25}, \frac{53}{5}\right]$

(5)求证: 已知点 G 是 $\Delta ABC$ 的重心, 过 G 作直线与 AB、AC 两边分别交于 M、N 两点, 且设 $\overrightarrow{AM} = x\overrightarrow{AB}$ , $\overrightarrow{AN} = y\overrightarrow{AC}$ , 则 $\frac{1}{x} + \frac{1}{y} = 3$ .

![](images/textbook2/9e75903f1c389de498b84e733e3e8238117262829b708aa00a180c20715be40c.jpg)

<details>
<summary>text_image</summary>

A
M
G
N
B
C
</details>

# 例题4

1. 已知向量 $a = (\cos \frac{3}{2} x, \sin \frac{3}{2} x), b = (-\sin \frac{x}{2}, -\cos \frac{x}{2})$ ，其中 $x \in [\frac{\pi}{2}, \pi]$ .

(1) 若 $\left|a+b\right|=\sqrt{3}$ ，求 x 的值；  
（2）函数 $f(x) = a \cdot b + |a + b|^2$ ，若 $c > f(x)$ 恒成立，求实数 $c$ 的取值范围。

# 变式4

1. 已知向量 $a = \left(\cos \frac{3x}{2}, \sin \frac{3x}{2}\right)$ , $b = \left(\cos \frac{x}{2}, -\sin \frac{x}{2}\right)$ , 且 $x \in \left[0, \frac{\pi}{2}\right]$

(1)求 $a \cdot b$ 及 $|a + b|$ ;  
(2)若 $f(x) = a\cdot b - 2\lambda |a + b|$ 的最小值是 $-\frac{3}{2}$ ，求 $\lambda$ 的值。

2. 设向量 $\vec{a} = (\lambda + 2, \lambda^2 - \sqrt{3}\cos 2\alpha)$ ， $\vec{b} = (m, \frac{m}{2} + \sin \alpha\cos \alpha)$ ，其中 $\lambda$ ， $m$ ， $\alpha$ 为实数.

（1）若 $\alpha=\frac{\pi}{12}$ ，求 $|\vec{b}|$ 的最小值；  
(2) 若 $\vec{a}=2\vec{b}$ ，求 $\frac{\lambda}{m}$ 的取值范围.

# 课后巩固 勤看笔记·独立完成

1. 在 $\triangle ABC$ 中，设 $\overrightarrow{AC^{2}-AB^{2}}=2\overrightarrow{AM}\cdot\overrightarrow{BC}$ ，那么动点M的轨迹必通过 $\triangle ABC$ 的（）

A. 垂心

B. 内心

C. 外心

D. 重心

2. 已知向量 $a = (\cos \theta, \sin \theta)$ ，向量 $b = (\sqrt{3}, -1)$ ，则 $|2a - b|$ 的最大值与最小值的和为 \_\_\_\_.

3. 已知向量 $\vec{m} = (\sin x, 1)$ , $\vec{n} = (\sqrt{3} A\cos x, \frac{A}{2}\cos 2x) (A > 0)$ , 函数 $f(x) = \vec{m} \cdot \vec{n}$ 的最大值为 1.

(1) 求 A 的值;

（2）设 $\alpha, \beta \in [0, \frac{\pi}{2}]$ ， $f\left(\frac{\alpha}{2} + \frac{\pi}{6}\right) = \frac{3}{5}$ ， $f\left(\frac{\beta}{2} + \frac{5\pi}{12}\right) = -\frac{5}{13}$ ，求 $\cos (\alpha + \beta)$ 的值；

（3）将函数 $y=f(x)$ 的图像向左平移 $\frac{\pi}{12}$ 个单位，再将所得图像上各点的横坐标缩短为原来的 $\frac{1}{2}$ 倍，纵坐标不变，得到函数 $y=g(x)$ 的图像，求 $g(x)$ 在 $[0, \frac{5\pi}{24}]$ 上的值域.

# 第 4 讲 复数的概念与四则运算

# 思维导航 把握体系·心明所学

![](images/textbook2/f22d7062de5c3ea78b0d769176f52187e6a9b13662af233604b676a989d76eaa.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["虚数与纯虚数\n实部、虚部\n模\n共轭复数"] --> B["复数的概念"]
  B --> C["复数"]
  C --> D["复数的几何意义"]
  C --> E["复数的运算"]
  D --> F["复数与复平面内的点或有序数对一一对应\n复数模的几何意义（向量）"]
  E --> G["加减法\n乘除法与乘方\n常见的运算规律"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook2/73a66b222ec68f2590bfae4be7c538773948719cef8a63fc38c4250f7e04eb60.jpg)

# 知识点一 复数的概念

1. i 称为虚数单位, 规定 $i^{2} = -1$ ;  
2. 形如 $a + bi (a, b \in R)$ 的数叫复数，其中 $a, b$ 分别是它的实部和虚部。若 $b = 0$ ，则 $a + bi$ 为实数；若 $b \neq 0$ ，则 $a + bi$ 为虚数；若 $a = 0$ 且 $b \neq 0$ ，则 $a + bi$ 为纯虚数。  
3. 复数的相等：设复数 $z_{1} = a_{1} + b_{1}i$ ， $z_{2} = a_{2} + b_{2}i$ （ $a_{1}$ ， $b_{1}$ ， $a_{2}$ ， $b_{2} \in R$ ），那么 $z_{1} = z_{2}$ 的充要条件是： $a_{1} = a_{2}$ 且 $b_{1} = b_{2}$ 。特别 $z = a + bi = 0 \equiv a = b = 0$ .  
4. 复平面: 建立直角坐标系来表示复数的平面, 叫做复平面 $x$ 轴叫做实轴, $y$ 轴除去原点叫做虚轴. 实轴上的点都表示实数; 除原点外, 虚轴上的点都表示纯虚数; 各象限内的点都表示虚数.  
复数的几何表示：复数 $z = a + bi$ （ $a, b \in R$ ）可用平面直角坐标系内点 $Z(a, b)$ 来表示。这时称此平面为复平面，这样，全体复数集 $C$ 与复平面上全体点集是一一对应的。  
5. 复数的模：向量 $\overrightarrow{OZ}$ 的模 $r$ 叫做复数 $z = a + bi$ （ $a, b \in R$ ）的模，记作 $|z|$ 或 $|a + bi|$ ，即 $|z| = |a + bi| = \sqrt{a^2 + b^2}$ .

![](images/textbook2/f99d9c9a4e9765ea839d95784c61195c8087d8b189efe870e258467d19c9640b.jpg)

# 知识点二 复数的运算

1. 复数的加、减、乘、除运算法则

设 $z_{1} = a + bi$ ， $z_{2} = c + di$ （ $a, b, c, d \in R$ ），则

①加法： $z_{1}+z_{2}=(a+bi)+(c+di)=(a+c)+(b+d)i;$  
②减法： $z_{1}-z_{2}=(a+bi)-(c+di)=(a-c)+(b-d)i;$  
③乘法： $z_{1}z_{2}=(a+bi)\quad(c+di)=(ac-bd)+(ad+bc)i;$  
④除法： $\frac{z_{1}}{z_{2}}=\frac{a+bi}{c+di}=\frac{ac+bd}{c^{2}+d^{2}}+\frac{bc-ad}{c^{2}+d^{2}}i\ (z_{2}\neq0)$

2. 共轭复数：复数 $a - bi$ 称为复数 $z = a + bi$ 的共轭复数，记为 $\overline{z}$ ，那么 $z$ 与 $\overline{z}$ 对应复平面上的点关于实轴

对称，且 $z + \bar{z} = 2a$ ， $z - \bar{z} = 2bi$ ， $z\bar{z} = |z|^2 = a^2 +b^2$ ， $z = \bar{z}\equiv z\in R$

$a + bi$ 与 $c + di$ 共轭 $\Leftrightarrow a = c, b = -d (a, b, c, d \in R)$ .

# 3. 复数加法的运算定律

复数的加法满足交换律、结合律，即对任何 $z_{1}, z_{2}, z_{3} \in C$ ，有 $z_{1} + z_{2} = z_{2} + z_{1}$ ， $(z_{1} + z_{2}) + z_{3} = z_{1} + (z_{2} + z_{3})$ ：

4. 复数的乘法不仅满足交换律与结合律，实数集 $R$ 中整数指数幂的运算律，在复数集 $C$ 中仍然成立，即对任何 $z_{1}, z_{2}, z_{3} \in C$ 及 $m, n \in N$ ，有： $z^{m} \cdot z^{n} = z^{m + n}, (z^{m})^{n} = z^{m \cdot n}, (z_{1} \cdot z_{2})^{n} = z_{1}^{n} \cdot z_{2}^{n}$ ;

![](images/textbook2/9e6948855554bcf04597281a60ab7538253fc05874783034845909b9e52b42ba.jpg)

# 知识点三 复数的几何意义

# 1. 复数的几何意义

（1）复数 $z=a+bi$ ——对应 复平面内的点 $Z(a, b)$ （ $a, b \in R$ ）.  
(2) 复数 $z = a + bi \quad (a, b \in R) \xrightarrow{\text{一一对应}} \overrightarrow{OZ} = (a, b)$ .

2. 复平面内复数 z 对应的点的几个基本轨迹:

(1) $|z-z_{0}|=r$ (r 是正常数) $\leftrightarrow$ 轨迹是一个圆.  
(2) $|z-z_{1}|=|z-z_{2}|$ ( $z_{1}$ 、 $z_{2}$ 是复常数) $\leftrightarrow$ 轨迹是一条直线.  
（3） $|z - z_{1}| = |z - z_{2}| = 2a$ （ $z_{1}$ 、 $z_{2}$ 是复常数， $a$ 是正常数） $\Leftrightarrow$ 轨迹有三种可能情形： $a$ ）当 $2a > |z_{1} - z_{2}|$ 时，轨迹为椭圆； $b$ ）当 $2a = |z_{1} - z_{2}|$ 时，轨迹为一条线段； $c$ ）当 $2a < |z_{1} - z_{2}|$ 时，轨迹不存在.  
(4) $\left|\left|z-z_{1}\right|-\left|z-z_{2}\right|\right|=2a$ (a 是正常数) $\leftrightarrow$ 轨迹有三种可能情形：a) 当 $2a<\left|z_{1}-z_{2}\right|$ 时，轨迹为双曲线；b) 当 $2a=\left|z_{1}-z_{2}\right|$ 时，轨迹为两条射线；c) 当 $2a>\left|z_{1}-z_{2}\right|$ 时，轨迹不存在.

3. 复数集内的三角形不等式是: $\left|\left|z_{1}\right|-\left|z_{2}\right|\right|\leqslant\left|z_{1}\pm z_{2}\right|\leqslant\left|z_{1}\right|+\left|z_{2}\right|$ , 其中左边在复数 $z_{1}$ , $z_{2}$ 对应的向量共线且反向（同向）时取等号，右边在复数 $z_{1}$ , $z_{2}$ 对应的向量共线且同向（反向）时取等号.

# 典例精讲 掌握要点·学以致用

![](images/textbook2/c63056c6ec217e1af034b1f5597d508e1506052b4b2051fce2a87162b6ed4882.jpg)

# 题型一 复数的概念

# 例题1 ★

已知复数 $z = m(m - 1) + (m^2 + 2m - 3)i (m \in R)$ .

(1) 若 z 是实数，求 m 的值；  
(2) 若 z 是纯虚数，求 m 的值；  
（3）若在复平面 C 内，z 所对应的点在第四象限，求 m 的取值范围.

# 变式1 ★

若 $z=m^{2}-1+(m^{2}+m)i(m\in R)$ 是纯虚数，则 z 的虚部为 \_\_\_\_.

# 例题2 ★★

复数 $z_{1}=m+\left(4-m^{2}\right)i\left(m\in R\right)$ ， $z_{2}=2\cos\theta+\left(\lambda+3\sin\theta\right)i\left(\lambda,\theta\in R\right)$ ，并且 $z_{1}=z_{2}$ ，求 $\lambda$ 的取值范围.

# 变式2 ★★

使不等式 $\lambda^{2}-\left(\lambda^{2}-3\lambda\right)i<\left(\lambda^{2}-4\lambda+3\right)i+10$ 成立的实数 $\lambda$ 的取值是\_\_\_\_.

![](images/textbook2/41594805591551412efe81a6695c34af0dd727049a028b1bf471d6fbc1484cbd.jpg)

# 题型二 复数的几何意义

# 例题3 ★★

复数 $z_{1} = 1 + 2i$ ， $z_{2} = -2 + i$ ， $z_{3} = -1 - 2i$ ，它们在复平面上的对应点是一个正方形的三个顶点，求这个正方形的第四个顶点对应的复数.

# 变式3 ★★

已知复平面内平行四边形ABCD，A点对应的复数为 $2+i$ ，向量 $\overrightarrow{BA}$ 对应的复数为 $1+2i$ ，向量 $\overrightarrow{BC}$ 对应的复数为3-i，求：（Ⅰ）点C，D对应的复数；（Ⅱ）平行四边形ABCD的面积.

![](images/textbook2/01727f72acb6e9a9c0c032d81d89e0d8211893806ca8abb789d4520097a48893.jpg)

# 题型三 复数的运算

# 例题4 ★★

（1）复数 $z = \frac{(2i - 3)(i - 2)}{i}$ 的实部与虚部之和为（ ）

A. -3

B. 4

C. 3

D.-11

（2）已知复数 $z$ 满足 $(\frac{1}{2} +\frac{\sqrt{3}}{2} i)\cdot z = 1 + i$ （其中 $i$ 为虚数单位），则 $|z|$ 为（

A. 2

B. $\sqrt{2}$

C. $2(\sqrt{3}+1)$

D. $2(\sqrt{3}-1)$

（3）已知 $a$ 为实数，若复数 $z = (a^2 - 9) + (a + 3)i$ 为纯虚数，则 $\frac{a + i^{19}}{1 + i}$ 的值为（ ）

A. -1-2i

B. $-1+2i$

C. $1+2i$

D. $1 - 2i$

（4）复数 $\left(\frac{1-i}{1+i}\right)^{10}$ 的值是（）

A. 1

B. -1

C. 32

D. -32

# 变式4 ★★

（1）复数 $\frac{1}{-2+i}+\frac{1}{1-2i}$ 的虚部是（）

A. $\frac{1}{5}i$

B. $\frac{1}{5}$

C. $-\frac{1}{5}i$

D. $-\frac{1}{5}$

（2）已知 $i$ 是虚数单位，若 $\frac{\sqrt{3} + i}{\sqrt{3} - i} = a + bi (a, b \in R)$ ，则复数 $(-a + bi)^3 = (\quad)$

A. -2

B. -1

C. 1

D. $\frac{1}{2}$

（3）若 $(a-2i)\ i^{2013}=b-i$ ，其中 $a, b\in R$ ，i是虚数单位，则 $a^{2}+b^{2}=$ \_\_\_\_.

（4）当 $z = \frac{1 + i}{\sqrt{2}}$ 时， $z^{100} + z^{50} + 1$ 的值是（ ）

A. 1

B. -1

C. $i$

D. -i

# 例题5 ★★

（1）已知复数 $z = \frac{\sqrt{3} + i}{(1 - \sqrt{3}i)^2}$ ， $\overline{z}$ 是 $z$ 的共轭复数，则 $z \cdot \overline{z} = (\quad)$

A. $\frac{1}{4}$

B. $\frac{1}{2}$

C. 1

D. 2

（2）设 $z$ 的共轭复数是 $\overline{z}$ ，且 $z + \overline{z} = 4, z \cdot \overline{z} = 8$ ，则 $\frac{\overline{z}}{z}$ 等于（ ）

A. 1

B. -i

C. ±1

D. ±i

# 变式5 ★★

（1）已知复数 $z$ 满足 $(1 + i)z = (1 - i)^2$ ，则 $z$ 的共轭复数的虚部为（ ）

A. 2

B.-2

C.-1

D. 1

（2）若复数 z 同时满足 $z - \bar{z} = 2i$ ， $\bar{z} = iz$ （i 为虚数单位），则 z = \_\_\_\_.

![](images/textbook2/83091f004f00dbfb8c155bec42a84cf419a6efa8826c381495b833eed984d6f9.jpg)

# 题型 四 复数的模长的几何意义及应用

# 例题6 ★★★

（1）复数 $Z$ 与点 $Z$ 对应， $Z_{1}$ ， $Z_{2}$ 为两个给定的复数， $Z_{1} \neq Z_{2}$ ，且 $|Z - Z_{1}| = |Z - Z_{2}|$ ，则 $Z$ 的轨迹是（ ）

A. 过 $Z_{1}, Z_{2}$ 的直线

B. 线段 $Z_{1}Z_{2}$ 的中垂线

C. 双曲线的一支

D. 以 $Z_{1}$ , $Z_{2}$ 为端点的圆

（2）若复数 z 满足 $|z|=2$ ，则 $|z+1-i|$ 的最大值为 \_\_\_\_.

# 变式6 ★★★

（1）已知复数 $z_{1} = 3 - i$ ， $\left|z_2\right| = 2$ ，则 $\left|z_{1} + z_{2}\right|$ 的最大值为（

A. $\sqrt{10}-2$

B. 5

C. $2 + \sqrt{10}$

D. $2 + 2\sqrt{2}$

(2) 若 $z \in C$ 且 $|z + 2 - 2i| = 1$ ，则 $|z - 2 - 2i|$ 的最小值是（）

A. 2

B. 3

C. 4

D. 5

# 课后巩固 勤看笔记·独立完成

1. ★若纯虚数 $z$ 满足 $(1 - i)z = 1 + ai$ ，则实数 $a$ 等于（）

A. 0

B. -1 或 1

C.-1

D. 1

2. ★若复数 $z = (\cos \theta - \frac{4}{5}) + (\sin \theta - \frac{3}{5})i$ 是纯虚数（ $i$ 为虚数单位），则 $\tan (\theta - \frac{\pi}{4})$ 的值为（ ）

A. -7

B. $-\frac{1}{7}$

C. 7

D. -7 或 $-\frac{1}{7}$

3. $\star$ 复数 $\frac{2}{1 + i}$ 在复平面内所对应的点位于（ ）

A. 第一象限

B. 第二象限

C. 第三象限

D. 第四象限

4. ★★设复数 $z_{1}$ ， $z_{2}$ 在复平面内的对应点关于实轴对称， $z_{i} = 1 + i$ ，则 $z_{1}z_{2} =$ （）

A. -2

B. 2

C. 1-i

D. $1+i$

5. ★设复数 $z_{1}$ ， $z_{2}$ 在复平面内对应的点关于虚轴对称，且 $z_{1} = 2 - i$ ，则 $z_{1} \cdot \overline{z_{2}} = (\quad)$

A. $-4+3i$

B. 4-3i

C. -3-4i

D. $-3+4i$

6. ★★已知 $a$ 为实数，若复数 $z = (a^2 - 1) + (a + 1)i$ 为纯虚数，则 $\frac{a + i^{2015}}{1 + i}$ 的值为（）

A. 1

B. -1

C. i

D. -i

7. ★★已知复数 z 的模为 2，则 $\left|z-i\right|$ 的最大值为（）

A. 1

B. 2

C. $\sqrt{5}$

D. 3

8. ★★已知 $\overline{z}$ 是复数 $z$ 的共轭复数， $z + \overline{z} + z \cdot \overline{z} = 0$ ，则复数 $z$ 在复平面内对应的点的轨迹是（）

A. 圆

B. 椭圆

C. 双曲线

D. 抛物线

9. ★★已知复数 $z_{1} = \sqrt{3} + \mathrm{i}, z_{2} = -\frac{1}{2} + \frac{\sqrt{3}}{2}\mathrm{i}$ .

（1）求 $|z_{1}|$ 及 $|z_{2}|$ 并比较大小；  
（2）设 $z \in \mathbb{C}$ ，满足条件 $|z_2| \leqslant |z| \leqslant |z_1|$ 的点 $Z$ 的轨迹是什么图形？

# 第 6 讲 空间几何体的表面积和体积

# 思维导航 把握体系·心明所学

![](images/textbook2/31a7d5f993b8aec1584178bad83b90559d66ac724016b894198c82e7792a026d.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["空间几何体的表面积和体积"] --> B["几何体的结构特征"]
  A --> C["计算"]
  A --> D["画法"]
  B --> E["柱体\n椎体\n台体\n球体"]
  C --> F["侧面积\n表面积\n体积"]
  D --> G["三视图 • 原则：长对正，高平齐，宽相等\n斜二测法\n直观图"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook2/e0b053bf04c90e87a96180f068afa9e86dd518a35fd6ef3b66ea71c14d186576.jpg)

# 知识点一 常见的多面体和旋转体

# 1. 常见多面体:

(1)一般地,有两个面互相平行,其余各面都是四边形,并且每相邻两个四边形的公共边都\_\_\_\_\_,由这些面所围成的多面体叫做棱柱.

![](images/textbook2/511df3b1b675ffbed5e7976bb6345fd6d63c9d587370d283376ed45bcb215467.jpg)

<details>
<summary>text_image</summary>

E'
D'
A'
B'
C'
底面
侧面
侧棱
E
D
A
B
顶点
C
</details>

![](images/textbook2/3e013e762eaf7208e0019246f929039fafe64b1f374656ce8e39d75f9af437a3.jpg)  
图①

![](images/textbook2/1cf69f3b539e3107417477cfb20ce5f55974ab83a464b7d71d4bf0f3abffdedc.jpg)  
图②

棱柱的分类：三棱柱、四棱柱、五棱柱……

特殊的棱柱：直棱柱、正棱柱

(2) 一般地, 有一个面是多边形, 其余各面都是\_\_\_\_, 由这些面所围成的多面体叫做棱锥.

![](images/textbook2/451146fa93a8b7371df710bac556499191736c0129976a2ac49b56356e963b5b.jpg)

<details>
<summary>text_image</summary>

顶点
侧面
侧棱
C
底面
D
A
B
</details>

![](images/textbook2/2a2b48df3aa3a63f5d3218bcb66e1004ef01620ceb7c534b49c795e6a92622b1.jpg)

<details>
<summary>text_image</summary>

S
E D
A C
B
</details>

图①

![](images/textbook2/c062ef5a4e105484b8f1cdd961fdc4a5582028b87541035d7a248de4d764210c.jpg)

<details>
<summary>text_image</summary>

S
E
A
C
B
</details>

图②

棱锥的分类：三棱锥、四棱锥、五棱锥……

特殊的棱锥：正棱锥

(3) 用一个\_\_\_\_的平面去截棱锥，底面与截面之间的部分叫做棱台.

![](images/textbook2/01eeba8db213e8e8af45d92982cda617b3676f84b70e0a3c017edb991fb54a37.jpg)

<details>
<summary>text_image</summary>

S
D'
C'
上底面
侧面
A'
B'
D
C
下底面
顶点
A
B
</details>

![](images/textbook2/f4fac686a21ad8fc49b6cf60ebbc670834da673092574568b8e5c4416a1b6417.jpg)

<details>
<summary>text_image</summary>

D₁
C₁
A₁
B₁
D
C
A
B
</details>

图①

![](images/textbook2/45d3587858c91479cbd5729823607599f01149fc113a220d45cb37a3e4c1d470.jpg)

<details>
<summary>text_image</summary>

D₁
C₁
A₁
B₁
D
C
A
B
</details>

图②

棱台的分类：三棱台、四棱台、五棱台……

特殊的棱台：正棱台

2. 常见旋转体:

(1) 以矩形的一边所在直线为旋转轴, 其余三边旋转形成的面所围成的旋转体叫 \_\_\_\_.  
（2）以直角三角形的一条\_\_\_\_所在直线为旋转轴，其余两边旋转形成的面围成的旋转体叫做圆锥.  
(3) 用一个\_\_\_\_于圆锥底面的平面去截圆锥, 底面和截面之间的部分叫做圆台.

![](images/textbook2/6cfef5406be43e5012e82b8dee2d42f0ae7a8558cd236ef19bae3b2667bff746.jpg)

（4）以半圆的\_\_\_\_所在直线为旋转轴，半圆面旋转一周形成的几何体叫做球体，简称球.

![](images/textbook2/01382e64b805b7e0d97351ce6682a3c4456ea781e9977c3745b8664dcf88d1c6.jpg)

<details>
<summary>text_image</summary>

轴
半径
球心
直径
A
C
O
B
</details>

棱柱、棱锥、棱台的结构特征：

<table><tr><td>结构特征</td><td>棱柱</td><td>棱锥</td><td>棱台</td></tr><tr><td>底面</td><td>两个底面是全等的多边形</td><td>多边形</td><td>两个底面是相似的多边形</td></tr><tr><td>侧面</td><td></td><td></td><td></td></tr><tr><td>侧棱</td><td></td><td></td><td></td></tr><tr><td>过不相邻两侧棱的截面</td><td></td><td></td><td></td></tr></table>

圆柱、圆锥、圆台的结构特征：

<table><tr><td>结构特征</td><td>圆柱</td><td>圆锥</td><td>圆台</td><td>球</td></tr><tr><td>底面形状</td><td>是平行且半径相等的圆</td><td>圆</td><td>是平行但半径不相等的圆</td><td>无</td></tr><tr><td>侧面展开图</td><td></td><td></td><td></td><td></td></tr><tr><td>母线</td><td></td><td></td><td></td><td></td></tr><tr><td>轴截面形状</td><td></td><td></td><td></td><td></td></tr></table>

# 典例精讲 掌握要点·学以致用

![](images/textbook2/5c75eacb7c49c9c04ea5f2429da76d2217c027b56373e55c16351290ad199387.jpg)

# 题型一 空间几何体的结构特征

![](images/textbook2/3449f2eaac3b22e262e6ac7f88c3b057f42973b1a05f955f9769b56b075d3a3e.jpg)

# 例题1

(1) 下列命题中正确的是（）

A. 用一个平面去截棱锥, 棱锥底面和截面之间的部分是棱台  
B. 两个底面平行且相似, 其余各面都是梯形的多面体是棱台  
C. 棱台的底面是两个相似的正方形  
D. 棱台的侧棱延长后必交于一点

(2) 用一个平面去截四棱锥, 不可能得到 ( )

A. 棱锥

B. 棱柱

C. 棱台

D. 四面体

![](images/textbook2/a2a9e79a701e1fde3a2c999c954a6c2fac4c062feca45ab331d48da9a48c184a.jpg)

# 变式1

（1）下列关于母线的叙述正确的是（）

①在圆柱上、下底面的圆周上各取一点，则这两点的连线是圆柱的母线；  
②圆锥顶点与底面圆周上任意一点的连线是圆锥的母线；  
③在圆台上、下底面的圆周上各取一点，则这两点的连线是圆台的母线；  
④圆柱的任意两条母线所在的直线是互相平行的.

A. ①②

B. ②③

C. ①③

D. ②④

(2) 有下列三组定义:

①有两个面平行,其余各面都是四边形,并且每相邻两个四边形的公共边都互相平行的几何体叫棱柱;  
②用一个平面去截棱锥，底面与截面之间的部分组成的几何体叫棱台；  
③有一个面是多边形，其余各面都是三角形的几何体是棱锥.

其中正确定义的个数为（）

A. 0

B. 1

C. 2

D. 3

![](images/textbook2/a6463b834cf7d7b60f93ea3cae54638150416c615fe2ecd3a91ce2ef7dff0ab2.jpg)

# 题型二 空间几何体中的最短路径问题

# 例题2

如图，M 是棱长为 2cm 的正方体 $ABCD-A_{1}B_{1}C_{1}D_{1}$ 的棱 $CC_{1}$ 的中点，沿正方体表面从点 A 到点 M 的最短路程是 \_\_\_\_ cm.

![](images/textbook2/cdb00c22e78091f32270ca8faa96f2f5d495ce5b3aeb2b1e262ef1830920ff0f.jpg)

<details>
<summary>text_image</summary>

D₁
A₁
B₁
C₁
M
D
C
A
B
</details>

# 变式2

（1）如图，在直三棱柱 $ABC-A_{1}B_{1}C_{1}$ 中， $AB=BC=\sqrt{2}$ ， $BB_{1}=2$ ， $\angle ABC=90^{\circ}$ ，E、F 分别为 $AA_{1}$ 、 $C_{1}B_{1}$ 的中点，沿棱柱的表面从 E 到 F 两点的最短路径的长度为 \_\_\_\_。

![](images/textbook2/47e13bbc3fdb27563464992f04bf7381936c0bcf3b1c95a4169c937493049039.jpg)

<details>
<summary>text_image</summary>

A₁
E
A
B
C
B₁
F
C₁
</details>

(2)长方体三条棱长分别是 $AA^{\prime} = 1,AB = 2,AD = 4$ ，则从 $A$ 点出发，沿长方体的表面到 $C^\prime$ 的最短距离是（）

A. 5

B. 7

C. $\sqrt{29}$

D. $\sqrt{37}$

# 要点精析 用心理解·牢记新知

![](images/textbook2/31ee4b31c7a6cacbd7dae7bb2a6b892a7d0544739cc8149b3924f97028248f6e.jpg)

# 知识点二 空间几何体的表面积与体积

1. 多面体的表面积

(1) 棱柱：侧面展开图是\_\_\_\_，一边是棱柱的侧棱，另一边等于棱柱的\_\_\_\_；  
(2)棱锥: 侧面展开图是由若干个\_\_\_\_拼成的, 则侧面积为各个三角形面积的\_\_\_\_;  
(3)棱台：侧面展开图是由若干个\_\_\_\_拼接而成的，则侧面积为各个梯形面积的\_\_\_\_；

2. 旋转体的表面积:

<table><tr><td>名称</td><td>图形</td><td>公式</td></tr><tr><td>圆柱</td><td><img src="images/textbook2/83b9b4db0c2748fa9a7ffb19b0086f22e35a6e6476876da2df1afdec971fbeef.jpg"/></td><td>底面积: $S_{\text{底}} =$ ____侧面积: $S_{\text{侧}} =$ ____表面积: $S = 2\pi r(r + l)$ </td></tr><tr><td>圆锥</td><td><img src="images/textbook2/9c25ab4015e47e8004a71d97c0aef7e29ea41ae08c5a3a7bbcc121ac9da61005.jpg"/></td><td>底面积: $S_{\text{底}} =$ ____侧面积: $S_{\text{侧}} =$ ____表面积: $S =$ ____</td></tr><tr><td>圆台</td><td><img src="images/textbook2/f787933d72df63b2166d04d6f45398167276eacd42379e1aded22894b1a94f46.jpg"/></td><td>上底面面积: $S_{\text{上底}} =$ ____下底面面积: $S_{\text{下底}} =$ ____侧面积: $S_{\text{侧}} =$ ____表面积: $S =$ ____</td></tr><tr><td>球体</td><td>无侧面展开图</td><td>表面积: $S =$ ____</td></tr></table>

2. 体积公式

(1)柱体：柱体的底面面积为 S，高为 h，则 V= \_\_\_\_.  
(2)锥体：锥体的底面面积为 S，高为 h，则 V= \_\_\_\_.  
(3) 台体：台体的上、下底面面积分别为 $S'$ 、 $S$ ，高为 $h$ ，则 $V = \frac{1}{3}(S' + \sqrt{S'S} + S)h$ .

柱体、锥体、台体的体积之间的内在关系:

$$
V _ {\text {柱体}} = S h \xrightarrow {S ^ {\prime} = S} V _ {\text {台体}} = \frac {1}{3} h (S + \sqrt {S S ^ {\prime}} + S ^ {\prime}) \xrightarrow {S ^ {\prime} = 0} V _ {\text {锥体}} = \frac {1}{3} S h.
$$

(4)球体：V=\_\_\_\_。

# 典例精讲 掌握要点·学以致用

![](images/textbook2/2da83c782377625a89a528dcfbb366e64b6b122b6f3f3c8c16291c647e539e48.jpg)

# 题型三 求空间几何体的表面积体积

# 例题3

（1）一个正四棱台，其上、下底面均为正方形，边长分别为 $8cm$ 和 $18cm$ ，侧棱长为 $13cm$ ，则其表面积为\_\_\_\_.  
(2)一个圆柱和一个圆锥的轴截面分别是边长为a的正方形和正三角形,则它们的表面积之比为\_\_\_\_.

# 变式3

一圆柱的侧面展开图是一个正方形，这个圆柱的全面积和侧面积的比是（）

A. $\frac{1 + 2\pi}{2\pi}$

B. $\frac{1+4\pi}{4\pi}$

C. $\frac{1 + 2\pi}{\pi}$

D. $\frac{1+4\pi}{2\pi}$

# 例题4

设圆台的高为3，如图，在轴截面中，母线 $AA_{1}$ 与底面圆直径 $AB$ 的夹角为 $60^{\circ}$ ，轴截面中的对角线 $A_{1}B \perp AA_{1}$ ，求圆台的体积.

![](images/textbook2/b581ee22a71db88ad678e2f205ff9779eed77444c7fc5bd8ea7c261ef0c85d59.jpg)

<details>
<summary>text_image</summary>

A₁
B₁
A
B
</details>

# 变式4

(1)如图所示,在多面体 $ABCDEF$ 中,已知面ABCD是边长为3的正方形, $EF\parallel AB,EF=\frac{2}{3}AB,EF$ 与面ABCD的距离为2,求该多面体的体积.

![](images/textbook2/e6bbbe0fdc6c90729d28c9ece81ea4697f073a6707930727161957f1307cb1cd.jpg)

<details>
<summary>text_image</summary>

E
F
D
A
B
C
</details>

（2）一个圆锥的底面半径为 2cm，高为 4cm，其中有一个高为 xcm 的内接圆柱：

![](images/textbook2/6fad78fc04fae0be959e2bb4e5449c401aff5f8d2aab0eafeff1d5e1418d8162.jpg)

<details>
<summary>text_image</summary>

x
</details>

轴截面图

（1）求圆锥的侧面积；  
(2) 当 x 为何值时，圆柱侧面积最大？并求出最大值.

![](images/textbook2/d1062cac76ee4ce8b8fa60e6909599cd120fb9133f079a5cfca94a52794d6d4d.jpg)

# 题型 四 球截面问题

![](images/textbook2/80f22c9838199b73115e3dfd03924178e7bc654ee0207e64162d0b3fc3f2fe27.jpg)

# 例题5

已知 H 是球 O 的直径 AB 上一点， $AH:HB=1:2,AB\perp$ 平面 $\alpha,H$ 为垂足， $\alpha$ 截球 O 所得截面的面积为 $\pi$ ，则球 O 的表面积为 \_\_\_\_.

![](images/textbook2/4a9f29ffd95e602de64f4bd0c5e68f7da29696f9388701104a557f4e9e2ff225.jpg)

# 变式5

平面 $\alpha$ 截球 $O$ 的球面所得圆的半径为1，球心 $O$ 到平面 $\alpha$ 的距离为 $\sqrt{2}$ ，则此球的体积为（ ）

A. $\sqrt{6}\pi$

B. $4 \sqrt{3} \pi$

C. $4\sqrt{6}\pi$

D. $6\sqrt{3}\pi$

# 要点精析 用心理解·牢记新知

![](images/textbook2/0148d6a525970a6bed2e7ea9a99f3f75225e6e8e39124a2df2a7be048a3afca0.jpg)

# 知识点二 球的内切外接问题

# 1. 长方体的外接球

长方体的8个顶点都在球面上， $r=\frac{1}{2}\sqrt{a^{2}+b^{2}+c^{2}}$ ，如图①所示.

![](images/textbook2/6c0791997a85d3a2f4619128bb817f50d59b93049178bafe0aee0f9fe268a462.jpg)

<details>
<summary>text_image</summary>

r=\frac{1}{2}\sqrt{a^2+b^2+c^2}
b c
a
</details>

①

![](images/textbook2/b443178f6e9bbda50dc7cab99da9856bb3c77eea1317d04e5fad969a80d2fe3b.jpg)

<details>
<summary>text_image</summary>

r=a/2
a
a
</details>

②

![](images/textbook2/246b0b5098a0dada585edb54fdc410c9b907a08e8ee63b25a5af53fc89969345.jpg)

<details>
<summary>text_image</summary>

r=\frac{\sqrt{2}}{2}a
\sqrt{2}a
</details>

③

# 2. 正方体的外接球

正方体棱长 $a$ 与外接球半径 $r_1$ 的关系为 $r_1 = \frac{\sqrt{3} a}{2}$ .

# 3. 正方体的内切球

球与正方体的6个面都相切，此时球的半径为 $r_2 = \frac{a}{2}$ ，过在一个平面上的4个切点作截面，如图②所示.

# 4. 球与正方体的各条棱相切

球与正方体的各条棱相切于各棱的中点，过球心作正方体的对角面有 $r_{3}=\frac{\sqrt{2}a}{2}$ ，如图③所示.

# 5. 正四面体的外接球

正四面体的棱长 $a$ 与外接球半径 $R$ 的关系为： $R = \frac{\sqrt{6}}{4} a.$

正四面体的棱长 a 与内切球半径 r 的关系为： $r=\frac{\sqrt{6}}{12}a$ .

# 典例精讲 掌握要点·学以致用

![](images/textbook2/ff5dca29eb43198d153c8108685396f44d3477b748694263d2eb1115d24d6b81.jpg)

# 题型五 球的内切外接问题

![](images/textbook2/b07c15a98e66252e71dc1bd5deb183758b77e677b87dabf553959913edda5b9d.jpg)

# 例题6

(1) 若棱长为 2 的正方体的各个顶点均在同一球面上, 此球的体积为 \_\_\_\_.  
（2）球的内接正四面体问题：若棱长为 $a$ 的正四面体的各个顶点都在半径为 $R$ 的球面上，此球的表面积为\_\_\_\_。  
（3）已知正三棱柱底面边长是2，外接球的表面积是 $16\pi$ ，则该三棱柱的侧棱长为（ ）

A. $\frac{2\sqrt{6}}{3}$

B. $\sqrt{6}$

C. $\frac{4\sqrt{6}}{3}$

D. $\frac{2\sqrt{3}}{3}$

![](images/textbook2/3646119b8c0aab05e6a9d3e89245b0d3abe524780033088ba91cf05cc66c737a.jpg)

# 变式6

(1) 长方体的长、宽、高分别为 4,2,2，其顶点都在一个球面上，则该球的表面积为（）

A. $12\pi$

B. $24\pi$

C. $48\pi$

D. $96\pi$

(2) 将棱长为 2 的正方体木块削成一个体积最大的球, 则该球的体积为 ( )

A. $\frac{4\pi}{3}$

B. $\frac{\sqrt{2}\pi}{3}$

C. $\frac{\sqrt{3}\pi}{2}$

D. $\frac{\pi}{6}$

(3) 有正四面体 $A-BCD$ 中, 棱长为 $2a$ , 则内切球的表面积为 \_\_\_\_.  
（4）球的内接圆锥问题：球的一个内接圆锥满足：球心到该圆锥底面的距离是球半径的一半，则该圆锥的体积和此球体积的比值为\_\_\_\_。  
（5）球的内接直棱柱问题：设三棱柱的侧棱垂直于底面，所有棱的长都为 $a$ ，顶点都在一个球面上，则该球的表面积为（）

A. $\pi a^{2}$

B. $\frac{7}{3}\pi a^2$

C. $\frac{11}{3}\pi a^2$

D. $5\pi a^{2}$

# 课后巩固 勤看笔记·独立完成

1. 设有四个命题，其中真命题的个数是（）

①有两个平面互相平行，其余各面都是四边形的多面体一定是棱柱；  
②有一个面是多边形，其余各面都是三角形的多面体一定是棱锥；  
③用一个面去截棱锥，底面与截面之间的部分叫棱台；  
④侧面都是长方形的棱柱叫长方体.

A. 0 个

B. 1 个

C. 2 个

D. 3 个

2. 正方体的内切球与其外接球的体积之比为（）

A. $1:\sqrt{3}$

B. 1:3

C. $1:3\sqrt{3}$

D. 1:9

3. 半径为 2 的半圆卷成一个圆锥, 则它的体积为 \_\_\_\_.

4 一个圆柱的轴截面为正方形，其表面积为 $6\pi$ ，则其内接正四棱柱的体积为 \_\_\_\_。

5. 一个圆锥的底面半径为 $4\sqrt{2}$ ，高为 4，求这个圆锥的内接正方体的体积为 \_\_\_\_.

6. 已知各顶点都在一个球面上的正四棱柱高为 4，体积为 16，则这个球的表面积是 \_\_\_\_。

# 拓展阅读 开阔视野·博学多见

# 海伦公式

海伦公式又译作希伦公式、海龙公式、希罗公式、海伦—秦九韶公式，传说是古代的叙拉古国王希伦（Heron, 也称海龙）二世发现的公式，利它是利用三角形的三条边的边长直接

求三角形面积的公式。表达式为： $S = \sqrt{p(p - a)(p - b)(p - c)}$ ， $p = \frac{1}{2}(a + b + c)$ ，它的特点是形式漂亮，便于记忆。相传这个公式最早是由古希腊数学家阿基米德得出的，而因为这个公式最早出现在海伦的著作《测地术》中，所以被称为海伦公式。中国秦九韶也得出了类似的公式，称三斜求积

![](images/textbook2/3e3e696b30220ecf1829a4bfd20d29bfb76b00d104a6bcbb37f44ffe9cc35018.jpg)

<details>
<summary>text_image</summary>

A
α
R
r
I
Q
B
β
P
C
</details>

术。但根据 Morris Kline 在 1908 年出版的著作考证，这条公式其实是阿基米德所发现，以托希伦二世的名发表。

# 三斜求积术

我国著名的数学家秦九韶在《数书九章》提出了“三斜求积术”。秦九韶他把三角形的三条边分别称为小斜、中斜和大斜。“术”即方法。三斜求积术就是用小斜平方加上大斜平方，送到斜平方，取相减后余数的一半，自乘而得一个数小斜平方乘以大斜平方，送到上面得到的那个。相减后余数被4除冯所得的数作为“实”，作1作为“隅”，开平方后即得面积.

![](images/textbook2/499de7579ba759af84b61f904765af9183e679827a12c874969475afc2ab55b0.jpg)

<details>
<summary>text_image</summary>

○三斜求值
問沙田一段有三斜其小斜一十三里中斜一十四里大
斜一十五里法三百步欲知爲田幾何
大斜二十五里
石巖十十一川
雲寺
百萬十
吾曰田積三百一十五頃
衝日以少廣來之以小針鑑併大針鑑減中針鑑餘半之
自乘於止以小針縷乘大針縷減上餘四約之爲實
</details>

三斜求积术：

$$
S = \sqrt {\frac {1}{4} \left[ c ^ {2} a ^ {2} - \left(\frac {c ^ {2} + a ^ {2} - b ^ {2}}{2}\right) ^ {2} \right]}
$$

以下是秦九韶的《数书九章》(Mathematical Treatise in Nine Sections): 三斜求积术

问沙田一段，有三斜，其小斜一十三里，中斜一十四里，大斜一十五里，里法三百步，欲知为田几何？答曰：“三百一十五顷”

以小斜幂，并大斜幂，减中斜幂，余半之，自乘于上；以小斜幂乘大斜幂，减上，余四约之，为实；一为从隅，开平方得积。

中国宋代的数学家秦九韶在1247年独立提出了“三斜求积术”，虽然它与海伦公式形式上有所不同，但它完全与古希腊数学家的海伦公式等价，它填补了中国数学史中的一个空白，从中可以看出中国古代已经具有很高的数学水平，是我国数学史上的一颗明珠。

# 第 7 讲 平面的性质及异面直线

# 思维导航 把握体系·心明所学

![](images/textbook2/c21d21b69a28244c2a5df13cd669fe9b9deb6f1b24a515c92cdb357162c7d255.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["平面的性质及异面直线"] --> B["平面的基本概念"]
  A --> C["平面的性质"]
  A --> D["异面直线"]
  B --> E["平面的概念\n平面的表示方法\n点、线、面的基本位置关系"]
  C --> F["三大公理\n三大推论"]
  D --> G["空间两直线的位置关系\n公理4、等角定理\n异面直线判定定理\n异面直线所成的角"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook2/71b0c84fe12de6a83f409cfde1451da3ae8b76333bd4815833ab528b059708d0.jpg)

# 知识点一 平面的基本概念

1. 平面：几何里所说的“平面”是从生活中的一些物体抽象出来的，是无限延伸的.  
2. 点、线、面的位置关系的表示:

<table><tr><td>文字语言</td><td>符号语言</td><td>图形语言</td></tr><tr><td>A在l上</td><td></td><td> $\underline{\underline{A}}\quad l$ </td></tr><tr><td>A在l外</td><td></td><td> $\underline{\underline{\cdot A}}\quad l$ </td></tr><tr><td>A在α内</td><td></td><td> $\underline{\underline{\alpha \cdot A}}$ </td></tr><tr><td>A在α外</td><td></td><td> $\underline{\underline{\alpha}}\quad$ </td></tr><tr><td>l在α内</td><td></td><td></td></tr><tr><td>l在α外</td><td></td><td></td></tr><tr><td>l,m相交于A</td><td></td><td></td></tr><tr><td>l,α相交于A</td><td></td><td></td></tr><tr><td>α,β相交于l</td><td></td><td></td></tr></table>

# 典例精讲 掌握要点·学以致用

![](images/textbook2/dbcedb34f1e1f91363b21b7f2ab41ed92558d46bd97dd28dbbe2d1ba620fa2d1.jpg)

# 题型一 平面基本概念的理解

![](images/textbook2/05c99a61c1d0bdc6a26b7d7f7b61c14f8654c5c46b2fe5dae0c86c5ce8751026.jpg)

# 例题1

(1) 下列命题:

①书桌面是平面；  
②8个平面重叠起来，要比6个平面重叠起来厚；  
③有一个平面的长是50m，宽是20m；  
④平面是绝对的平、无厚度，可以无限延展的抽象数学概念．其中正确命题的个数为（）

A. 1

B. 2

C. 3

D. 4

（2）已知 $\alpha\cap\beta=m,\quad a\subset\alpha,\quad b\subset\beta,\quad a\cap b=A$ ，则直线 m 与 A 的位置关系用集合符号表示为 \_\_\_\_.

# 要点精析 用心理解·牢记新知

![](images/textbook2/9f2bc026bee1e7e9d2ae9358f2592ca0489388df23301f44cf513e58261b309b.jpg)

# 知识点二 三大公理和三大推论

公理 1：如果一条直线上的\_\_\_\_在一个平面内，那么\_\_\_\_在此平面内.

符号：\_\_\_\_.

公理 2：过 \_\_\_\_ 的三点， \_\_\_\_ 一个平面.

符号：\_\_\_\_.

公理 3：如果两个不重合的平面有\_\_\_\_公共点，那么它们有且只有\_\_\_\_过该点的公共直线.

符号：\_\_\_\_.

推论 1：经过一条直线和 \_\_\_\_ 的一点，有且只有一个平面.

推论 2：经过两条\_\_\_\_直线，有且只有一个平面.

推论 3：经过两条\_\_\_\_直线，有且只有一个平面.

# 典例精讲 掌握要点·学以致用

![](images/textbook2/a5dcc25fb99115d30a0082606aca9be78aab3ab615ce4a67a7c8146421321d67.jpg)

# 题型二 三大公理和推论的理解

![](images/textbook2/bb0c94ed7a1818ba6c810c31bd1907c12fd939fa43822ee006c91133b0d4c949.jpg)

# 例题2

空间中可以确定一个平面的条件是（）

A. 两条直线

B. 一点和一直线

C. 一个三角形

D. 三个点

# 变式2

(1) 空间有四个点, 如果其中任意三个点不共线, 则经过其中三个点的平面有 ( )

A. 2个或3个

B. 4个或3个

C. 1个或3个

D. 1个或4个

(2) 下列四个命题:

①两个相交平面有不在同一直线上的三个公共点；  
②经过空间任意三点有且只有一个平面；  
③过两平行直线有且只有一个平面;  
④在空间两两相交的三条直线必共面.

其中正确命题的序号是\_\_\_\_.

(3)已知 $\alpha$ 、 $\beta$ 为平面，A、B、M、N 为点，a 为直线，下列推理错误的是（）

A. $A\in a$ $A\in \beta ,B\in a,B\in \beta \Rightarrow a\subset \beta$  
B. $M \in \alpha, M \in \beta, N \in \alpha, N \in \beta \Rightarrow \alpha \cap \beta = MN$  
C. $A \in \alpha, A \in \beta \Rightarrow \alpha \cap \beta = A$

D. $A 、 B 、 M \in \alpha , A 、 B 、 M \in \beta$ ，且 $A 、 B 、 M$ 不共线 $\Rightarrow \alpha 、 \beta$ 重合

![](images/textbook2/316072d4948e7b4a322a63e3632c89643d112b2659121a89240f2c34e417ab7e.jpg)

# 题型三 三大公理和推论的运用

# 例题3

如图，直角梯形 $ABDC$ 中， $AB \parallel CD$ ， $AB > CD$ ， $S$ 是直角梯形 $ABDC$ 所在平面外一点，画出平面 $SBD$ 和平面 $SAC$ 的交线，并说明理由.

![](images/textbook2/dfdbb2d7b9e52784c210dbe83d201670bf36bfca16b65fc3db2477488370d572.jpg)

<details>
<summary>text_image</summary>

S
A
B
C
D
</details>

# 变式3

求作经过棱长为1的正方体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 的棱 $AB$ 和 $BC$ 的中点 $E,F$ 及点 $D_{1}$ 的截面.

# 例题4

如右图，在正方体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 中，设线段 $A_{1}C\cap$ 平面 $ABC_{1}D_{1} = Q,$ 求证： $B,Q,D_{1}$ 共线.

![](images/textbook2/5d63fc0a57b1189bcd5cfa4ea9366b50a489acd1cdaf179def0b1e11c4d13baa.jpg)

<details>
<summary>text_image</summary>

D₁
C₁
A₁
B₁
Q
D
C
A
B
</details>

# 变式4

（1）如图所示，四边形ABCD中，已知 $AB / / CD$ ， $AB$ ， $BC$ ， $DC$ ，AD(或延长线)分别与平面 $\alpha$ 相交于 $E$ ， $F$ ， $G$ ， $H$ ，求证： $E$ ， $F$ ， $G$ ， $H$ 必在同一直线上.

![](images/textbook2/fed23ede756a885e6c0adaa7ddaf104833ef78a6607bc248ba75f8ecee0329fb.jpg)

<details>
<summary>text_image</summary>

A
B
C
D
H
α E G F
</details>

（2）如图，在正方体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 中，对角线 $A_{1}C$ 与平面 $BDC_{1}$ 交于点 $O$ ， $AC$ 、 $BD$ 交于点 $M$ ， $E$ 为 $AB$ 的中点， $F$ 为 $AA_{1}$ 的中点.

求证：(1) $C_{1}$ 、O、M三点共线；

(2) E、C、 $D_{1}$ 、F 四点共面；  
(3)CE、 $D_{1}F$ 、DA三线共点.

![](images/textbook2/842b99e924de4d4c5e74e6fc4e58e3cb9707e5f1a9da93ef1b27fab7a3cd5ca9.jpg)

<details>
<summary>text_image</summary>

D₁
A₁
B₁
C₁
F
O
D
C
A
E
M
B
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook2/e28096122ff9b8f2b534a9c4150651f4ddbaa6c407f9c0657028fcc067e9c763.jpg)

# 知识点三 异面直线及所成角

1. 空间两直线的位置关系概述

<table><tr><td>位置关系</td><td>共面情况</td><td>公共点个数</td></tr><tr><td>相交直线</td><td>在同一平面内</td><td></td></tr><tr><td>平行直线</td><td>在同一平面内</td><td></td></tr><tr><td>异面直线</td><td></td><td></td></tr></table>

2. 平行直线:

（1）公理4：\_\_\_\_的两条直线互相平行．推理模式： $a//b, b//c \Rightarrow a//c$  
(2) 等角定理: 如果一个角的两边和另一个角的两边分别\_\_\_\_, 那么这两个角\_\_\_\_.  
(3) 等角定理的推论: 如果两条相交直线和另两条相交直线分别平行, 那么这两条直线所成的锐角 (或直角) 相等.

3. 异面直线:

（1）定义：不同在任何一个平面内的两条直线.  
(2) 异面直线的画法  
画异面直线时，为了充分显示不共面的特点，常常需要以辅助平面为衬托，以加强直观性.

![](images/textbook2/a0725dde26db66c7f2f7d6e370394034e18b3a3bfb8c12dc260336d89a81361c.jpg)

<details>
<summary>text_image</summary>

b
α a
</details>

![](images/textbook2/35d656693eab41fb7117d56509a128c0b55adb08232e5aa569356693ecf65933.jpg)

<details>
<summary>text_image</summary>

β b
α a
</details>

![](images/textbook2/ef14148baf2c3584ed71f418dcb1bcacbf96731c70201ed81988e95061936759.jpg)

<details>
<summary>text_image</summary>

b
α / a
</details>

(3) 异面直线判定定理: 过平面内一点与 \_\_\_\_ 的直线, 和这个平面内不经过该点的直线是异面直线.  
(4) 异面直线所成的角: 已知 $a, b$ 是两条异面直线, 经过空间任意一点 $O$ 作直线 $a' \parallel a, b' \parallel b$ , 我们把直线 $a'$ 和 $b'$ 所成的\_\_\_\_叫做异面直线 $a, b$ 所成的角.

# 典例精讲 掌握要点·学以致用

![](images/textbook2/b8a8af424ad0ce786afdc0072881fdfb6dac18d66d4f0f3e80eca6dbc3843318.jpg)

# 题型三 异面直线的判定

![](images/textbook2/f3c96e7bcaee2791145662fae4e2ec0300ef51f97f40a1b27891db9869aa973d.jpg)

# 例题5

（1）如图, 点 P, Q, R, S 分别在正方体的四条棱上, 并且是所在棱的中点, 则直线 PQ 与 RS 是异面直线的一个图是（）

![](images/textbook2/382ca97579bed4949c0e1b192e21abb37ad0fa378e6e4f9ed91fa9809e604c70.jpg)

<details>
<summary>text_image</summary>

P
Q
R
S
A
P
Q
R
S
C
P
Q
R
S
D
P
Q
</details>

(2) $l_{1},l_{2},l_{3}$ 是空间三条不同的直线,则下列命题正确的是（）

A. $l_{1} \perp l_{2}, l_{2} \perp l_{3} \Rightarrow l_{1} // l_{3}$

B. $l_{1} \perp l_{2}, l_{2} // l_{3} \Rightarrow l_{1} \perp l_{3}$

C. $l_{1} \parallel l_{2} \parallel l_{3} \Rightarrow l_{1}, l_{2}, l_{3}$ 共面

D. $l_{1}, l_{2}, l_{3}$ 共点 $\Rightarrow l_{1}, l_{2}, l_{3}$ 共面

![](images/textbook2/12cc1a5859f6f5a76ee191315215cbdf5445587bf1d61fba8913875b2f42e6df.jpg)

# 变式5

（1）如图,在正方体 $ABCD-A_{1}B_{1}C_{1}D_{1}$ 中,所在直线与 $BD_{1}$ 异面的棱有（）条.

![](images/textbook2/53e222589413300d2f57d2b6262ceec08db12c737ce473eb3f3129aaa47f6d95.jpg)

<details>
<summary>text_image</summary>

D₁
A₁
B₁
C₁
D
C
A
B
</details>

A. 5

B. 6

C. 7

D. 8

(2) 分别在两个平面内的两条直线的位置关系是（）

A. 异面

B. 平行

C. 相交

D. 以上都有可能

(3) 分别和两条异面直线都相交的两条直线的位置关系是（）

A. 相交

B. 异面

C. 异面或相交

D. 平行

![](images/textbook2/b4518f742e57a3e4b5bd17aed292e0f3832ca5104a07e3552c84ff34f169a63b.jpg)

# 题型 四 异面直线所成的角

# 例题6

如图，在正方体 $ABCD-A_{1}B_{1}C_{1}D_{1}$ 中，则：

(1) $AA_{1}$ 与 $C_{1}D_{1}$ 所成的角的度数为\_\_\_\_.  
(2) $AA_{1}$ 与 $B_{1}C$ 所成的角的度数为\_\_\_\_.  
(3) $A_{1}B$ 与 $B_{1}C$ 所成的角的度数为\_\_\_\_.

![](images/textbook2/008486bcf6e372626cfb80536ff579b5098f0f7ec46c5ff88107be08ba05e9d9.jpg)

<details>
<summary>text_image</summary>

D₁
A₁
B₁
C₁
D
C
A
B
</details>

# 变式6

如图, 在正方体 $ABCD-A_{1}B_{1}C_{1}D_{1}$ 中, E, F, G, H 分别为 $AA_{1}, AB, BB_{1}, B_{1}C_{1}$ 的中点, 则异面直线 EF 与 GH 所成的角等于 \_\_\_\_.

![](images/textbook2/929184050260cf3574deaf4b6d1149f5699a4de00cf41c0c9eee1d56343c1ef2.jpg)

<details>
<summary>text_image</summary>

D₁
A₁
E
D
B₁
G
H
C₁
C
A
F
B
</details>

# 例题7

如图，已知不共面的直线 $a, b, c$ 相交于点 $O, M, P$ 是直线上 $a$ 两点， $N, Q$ 分别是 $b, c$ 上两点．求证： $MN$ 和 $PQ$ 是异面直线.

![](images/textbook2/9e9c9377dba5a9a3bc19210a5812db68dc44be56a94d0565497141942d96d7e9.jpg)

<details>
<summary>text_image</summary>

a
M
P
O
N
b
c
Q
</details>

# 变式7

（1）A 是 $\triangle BCD$ 平面外的一点，E、F 分别是 BC、AD 的中点，

①求证：直线 EF 与 BD 是异面直线；  
②若 $AC \perp BD$ ，AC = BD，求 EF 与 BD 所成的角.

![](images/textbook2/03049a299ac0bbf53aa317a823e641701e72628e265293674bf1cd4ff5a9447e.jpg)

<details>
<summary>text_image</summary>

A
F
B
E
C
D
</details>

（2）如图，在直三棱柱 $ABC - A_{1}B_{1}C_{1}$ 中， $\angle ABC = 90^{\circ}$ ，点 $D,F$ 分别是 $A_{1}C_{1}$ ， $B_{1}C_{1}$ 的中点，若 $AB = BC = CC_{1}$ 求 $AD$ 与 $CF$ 所成角的余弦值.

![](images/textbook2/1e553814783b626a419fbcab184ac2f3508b49f03c3da0aeddc8d3989c810496.jpg)

<details>
<summary>text_image</summary>

A₁
D
C₁
B₁
F
A
C
B
</details>

# 课后巩固 勤看笔记·独立完成

1.三条直线两两相交，经过这3条直线的平面有（）

A. 0 个

B. 1 个

C. 0或1个

D. 3 个

2. 在空间中，下列命题正确的是（）

A. 一个角的两边分别平行于另一个角的两边，则这两个角必相等  
B. 平行于同一条直线的两条直线平行  
C. 垂直于同一条直线的两条直线平行  
D. 和同一条直线所成的角相等的两条直线平行

3. 对于任意的直线 $l$ 与平面 $\alpha$ ，在平面 $\alpha$ 内必有直线 $m$ ，使 $m$ 与 $l$ （

A. 平行

B. 相交

C. 垂直

D. 互为异面直线

4. 若 $a, b$ 是异面直线，则只需具备的条件是（）

A. $a \subset$ 平面 $\alpha, b \not\subset$ 平面 $\alpha, a$ 与 b 不平行  
B. $a \subset$ 平面 $\alpha, b \subset$ 平面 $\beta, \alpha \cap \beta = l, a$ 与 b 无公共点  
C. $a \parallel c, b \cap c = A, b$ 与 a 不相交  
D. $a \perp$ 平面 $\alpha$ ，b 是 $\alpha$ 的一条斜线

5. 直线 $a$ 、 $b$ 相交于点 $O$ 且 $a$ 、 $b$ 成 $60^{\circ}$ 角，过点 $O$ 与 $a$ 、 $b$ 都成 $60^{\circ}$ 角的直线有（）

A. 1 条

B. 2 条

C. 3 条

D. 4 条

6. 如下图，四面体 $ABCD$ 中， $E$ 、 $F$ 分别是 $AC$ 、 $BD$ 的中点，若 $CD = 2$ ， $AB = 1$ ， $EF \perp AB$ ，求 $EF$ 与 $CD$ 所成的角.

![](images/textbook2/3872fc8cd5fb71da8ab63cb01e030ae8a5dcf91d26ce992937d2d63fad4091d5.jpg)

<details>
<summary>text_image</summary>

C
E
D
F
B
A
</details>

# 第8讲 平面证明的综合

# 思维导航 把握体系·心明所学

![](images/textbook2/cb7a03001aa23fb56f20dfcdb00513a646a069baf845af01d573a0a32218c918.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["平行证明综合"] --> B["直线与直线平行"]
  A --> C["直线与平面平行"]
  A --> D["平面与平面平行"]

  B --> E["平行公理\n等角定理\n线线平行的基本性质\n空间四边形的有关概念"]
  C --> F["线与平面的空间位置关系\n线面平行的判定\n线面平行的性质"]
  D --> G["层面平行的定义\n层面平行的判定定理以及推论\n层面平行的性质"]

  B -.-> E
  C -.-> F
  D -.-> G
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook2/66cd17a6820a9641201713229dc78fb295f2a6e8647a8288fd56f0cf01520969.jpg)

# 知识点一 平行的判定与性质

# 1. 直线与平面、平面与平面平行的判定定理与性质定理

(1) 直线与平面平行

<table><tr><td></td><td>文字语言</td><td>图形语言</td><td>符号语言</td></tr><tr><td>判定定理</td><td>如果____的一条直线与____的一条直线平行,那么这条直线与这个平面平行.</td><td></td><td></td></tr><tr><td>性质定理</td><td>如果一条直线与一个平面平行,经过这条直线的平面与已知平面相交,那么这条直线与____平行.</td><td></td><td></td></tr></table>

(2) 平面和平面平行

<table><tr><td></td><td>文字语言</td><td>图形语言</td><td>符号语言</td></tr><tr><td>判定定理</td><td>如果一个平面的____都平行与另一个平面,那么这两个平面平行.</td><td></td><td></td></tr><tr><td>性质定理</td><td>如果两个平行平面同时和第三个平面相交,那么所得的____平行.</td><td></td><td></td></tr></table>

# 2. 空间中平行的证明

（1）线线平行的证明：

①平行公理： $a \parallel b, b \parallel c \Rightarrow a \parallel c$  
②利用平面几何的知识，构造中位线和平行四边形  
③利用线面平行的性质： $a / /\alpha ,a\subset \beta ,\alpha \cap \beta = b,\Rightarrow a / / b$  
④利用面面平行的性质： $\alpha //\beta ,\alpha \cap \gamma = a,\beta \cap \gamma = b\Rightarrow a//b$

(2) 线面平行的证明:

①线面平行的判定定理： $a \nsubseteq \alpha, b \subset \alpha, a // b \Rightarrow a // \alpha$ （注意： $a$ 不在 $\alpha$ 内别忽略）  
②面面平行的性质： $\alpha //\beta,a\subset\alpha\Rightarrow a//\beta$

(3) 面面平行的证明:

① 面面平行的判定定理： $a \subset \alpha, b \subset \alpha, a \cap b = A$ ， $a // \beta, b // \beta \Rightarrow \alpha // \beta$  
②垂直于同一条直线的两平面平行  
③平行于同一个平面的两平面平行

# 典例精讲 掌握要点·学以致用

![](images/textbook2/ec34eb61ca5c6cf857ad2aab90697c27d5d374f07f5cc5048d21497d50831550.jpg)

# 题型 — 有关线面、面面平行的命题真假判断

![](images/textbook2/e1c14759c730cd496c752ee95c6969d190b4b679b716fe9279bf1f72de433ed5.jpg)

# 例题1

设 $m$ ， $n$ 表示不同直线， $\alpha$ ， $\beta$ 表示不同平面，则下列结论中正确的是（）

A. 若 $m / / \alpha, m / / n$ ，则 $n / / \alpha$ .  
B. 若 $m \subset \alpha, n \subset \beta, m // \beta, n // \alpha$ , 则 $\alpha // \beta$ .  
C. 若 $\alpha // \beta, m // \alpha, m // n,$ 则 $n // \beta$ .  
D. 若 $\alpha // \beta, m // \alpha, n // m, n \notin \beta$ 则 $n // \beta$ .

![](images/textbook2/211609b4f6764bba3dd8e645609105643bb7cd53d1bf3549f0f71cd3ff762f85.jpg)

# 变式1

(1)若直线 $a \perp b$ ，且直线 $a //$ 平面 $\alpha$ ，则直线 $b$ 与平面 $\alpha$ 的位置关系是（）

A. $b \subset \alpha$

B. $b / / \alpha$

C. $b \subset \alpha$ 或 $b // \alpha$

D. $b$ 与 $\alpha$ 相交或 $b\subset \alpha$ 或 $b / / \alpha$

(2)给出下列关于互不相同的直线 $l, m, n$ 和平面 $\alpha, \beta, \gamma$ 的三个命题：

①若 l 与 m 为异面直线， $l \subset \alpha, m \subset \beta$ ，则 $\alpha // \beta$ ；  
②若 $\alpha // \beta, l \subset \alpha, m \subset \beta,$ 则 $l // m;$  
③若 $\alpha\cap\beta=l,\beta\cap\gamma=m,\gamma\cap\alpha=n,l//\gamma,$ 则 m//n.

其中真命题的个数为（）

A. 3

B. 2

C. 1

D. 0

![](images/textbook2/d69979feb8b3d5ce1cfceb3f1e744932f61a1e8e7577c773cb5b4a8b27edb6b1.jpg)

# 题型二 直线与平面平行的判定与性质

# 例题2

（1）如图，在四棱锥 $P - ABCD$ 中，底面 $ABCD$ 是平行四边形， $E$ 是 $PC$ 的中点.

求证： $PA \parallel$ 平面 BDE。

![](images/textbook2/0329dbfe2266990eacbe5636ba27853445841396945efe4097bbb4e0a39289b6.jpg)

<details>
<summary>text_image</summary>

P
E
C
D
A
B
</details>

（2）正方体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 中， $E$ 、 $G$ 分别是 $BC$ 、 $C_{1}D_{1}$ 的中点，如下图．求证： $EG//$ 平面 $BB_{1}D_{1}D$ ．

![](images/textbook2/2c2c97c6af28901f60ad9cf566da254c875681f127de5e4017c91f11a8505d48.jpg)

<details>
<summary>text_image</summary>

D₁ G C₁
A₁ B₁
D C
A B E
</details>

# 变式2

（1）如图，在正方体 $ABCD - A_1B_1C_1D_1$ 中， $E$ 为 $DD_{1}$ 的中点．求证： $B_{1}D$ //面 $A_{1}C_{1}E$

![](images/textbook2/a89d4854fe02adbf73a900a87214290647eb90feb6bfee146be92d02bf4d1193.jpg)

<details>
<summary>text_image</summary>

D₁
A₁
E
B₁
C₁
D
A
B
C
</details>

（2）如图，在直三棱柱 $ABC - A_{1}B_{1}C_{1}$ 中， $D$ 是棱 $CC_{1}$ 上的一点， $P$ 是 $AD$ 的延长线与 $A_{1}C_{1}$ 的延长线的交点，且 $PB_{1} //$ 平面 $BDA_{1}$ . 求证： $CD = C_{1}D$ .

![](images/textbook2/bbd8134dd461bef5f905f34c663ffbb5d5c9b4f3cbe2798439a575edda0bcd2b.jpg)

<details>
<summary>text_image</summary>

A
B
C
D
A₁
C₁
B₁
P
</details>

![](images/textbook2/2451c94681c60eed7ac2f0e2d0e445b07abb11a8af7b116b2e2dfdf0ba092993.jpg)

# 题型三 平面与平面平行的判定与性质

![](images/textbook2/0144138c491e3ca65ee66b63e74320d9b036cfdf1187ed47a8a714c69e87aef9.jpg)

# 例题3

（1）已知正方体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ ，求证：平面 $AB_{1}D_{1} //$ 平面 $C_{1}BD$ 。

![](images/textbook2/38b1c46789708017fe87f65eef70ddab514fcabc359115c936a62d35dc2140ab.jpg)

<details>
<summary>text_image</summary>

D₁
C₁
A₁
B₁
D
C
A
B
</details>

（2）如图，几何体 $E - ABCD$ 是四棱锥， $\triangle ABD$ 为正三角形， $CB = CD$ ， $EC \perp BD$ 。若 $\angle BCD = 120^{\circ}$ ， $M$ 为线段 $AE$ 的中点，求证： $DM //$ 平面 $BEC$ 。

![](images/textbook2/51c9e2c5140e0742e9fbe315d946cc3f934feca554bd3a010a034331c4bd4649.jpg)

<details>
<summary>text_image</summary>

E
D
C
A
B
</details>

# 变式3

（1）已知：平面 $\alpha //$ 平面 $\beta$ ， $A\in \alpha ,C\in \alpha ;B\in \beta ,D\in \beta$ ．直线 $AC$ 和 $BD$ 异面， $M,N$ 分别为线段 $AB$ 和 $CD$ 的中点，求证： $\mathrm{MN} / / \beta$ ：

![](images/textbook2/25aa0af8a2f239b5775cbeb27236b1beb9197e3f74ef478959d6dd39577b9438.jpg)

<details>
<summary>text_image</summary>

A
α
C
M
E
N
D
β
B
</details>

（2）如图，直三棱柱 $ABC-A'B'C'$ ， $\angle BAC=90^{\circ}$ ， $AB=AC=\sqrt{2}$ ， $AA'=1$ ，点 M，N 分别为 $A'B$ 和 $B'C'$ 的中点．①证明： $MN \parallel$ 平面 $A'ACC'$ ；②求三棱锥 $A'-MNC$ 的体积.

![](images/textbook2/d48875313108f2c344829bf2661c1d9d25dc55b60f9e96572b1ae27e7850ec37.jpg)

<details>
<summary>text_image</summary>

A'
B'
M
N
A
C
B
</details>

![](images/textbook2/86071676aba3db90429193398a44adb0ebd811a477dbfc1a905588adf041f6e0.jpg)

# 题型 四 平行关系中的探索性问题

# 例题4

在如图所示的多面体中，四边形 $ABB_{1}A_{1}$ 和 $ACC_{1}A_{1}$ 都为矩形．设 $D$ ， $E$ 分别是线段 $BC$ ， $CC_{1}$ 的中点，在线段 $AB$ 上是否存在一点 $M$ ，使直线 $DE / / \text{平面} A_1MC$ ？请证明你的结论.

![](images/textbook2/d1900469cfe1b707b0df5e0347ff465b89684528141ed0803ea1796fecaab499.jpg)

<details>
<summary>text_image</summary>

A₁
C₁
B₁
E
A
C
D
B
</details>

# 变式4

（1）如图，在四棱锥 $P - ABCD$ 中， $PD \perp$ 平面 $ABCD$ ，底面 $ABCD$ 为矩形， $PD = DC = 4$ ， $AD = 2$ ， $E$ 为 $PC$ 的中点． $AC$ 边上是否存在一点 $M$ ，使得 $PA \parallel$ 平面 $EDM$ ？若存在，求出 $AM$ 的长；若不存在，请说明理由.

![](images/textbook2/937488ed1916f835d3cfcef52569f4b17f2fc327aad8869862afb8b838f417b7.jpg)

<details>
<summary>text_image</summary>

P
E
D
C
A
B
</details>

（2）如图所示：三棱柱 $ABC - A_{1}B_{1}C_{1}$ 中，平面 $ABC \parallel$ 平面 $A_{1}B_{1}C_{1}$ ，若 $D$ 是棱 $CC_{1}$ 的中点，在棱 $AB$ 上是否存在一点 $E$ ，使 $DE \parallel$ 平面 $AB_{1}C_{1}$ ？证明你的结论.

![](images/textbook2/9646597f799c6b113845beec995e8e3ffde4f371b2567e4689cf97fb3cd0cbe1.jpg)

<details>
<summary>text_image</summary>

A
A₁
C
D
C₁
B
B₁
</details>

# 课后巩固 勤看笔记·独立完成

1. 如果两直线 $a / / b$ , 且 $a / / a$ , 则 $b$ 与 $\alpha$ 的位置关系是（）

A. 相交

B. $b / / \alpha$

C. $b \subset \alpha$

D. $b / / a$ 或 $b \subset a$

2. 过平面外一直线作该平面的平行平面（）

A. 只可以作一个

B. 至少可以作一个

C. 不能作

D. 至多作一个

3. 下列说法正确的是（）

A．平行于同一条直线的两个平面平行

B．平行于同一个平面的两个平面平行

C．一个平面内有三个不共线的点到另一个平面的距离相等，则这两个平面平行

D．若三直线 a，b，c 两两平行，则在过直线 a 的平面中，有且只有一个平面与 b，c 均平行

4. 如图所示, 已知 $P$ 是平行四边形 $ABCD$ 所在平面外一点, $M, N$ 分别是 $AB, PC$ 的中点,

平面 $PAD \cap$ 平面 PBC = l. 求证：（1） $l \parallel BC$ . （2）MN // 平面 PAD.

![](images/textbook2/c86aeec2574346cc4010573ac157950cfddedcda72578a66a0fe0a628cfd3afc.jpg)

<details>
<summary>text_image</summary>

P
l
N
D
C
A
M
B
</details>

# 第 9 讲 垂直证明的综合

# 思维导航 把握体系·心明所学

![](images/textbook2/13288471035e6b9e85b428a91c234775e79e4c15fc2fe6d85a8c40e8c2927a25.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["垂直证明综合"] --> B["直线与直线垂直"]
  A --> C["直线与平面垂直"]
  A --> D["平面与平面垂直"]
  C --> E["线面垂直的定义\n线面垂直的判定定理及推论\n线面垂直的性质定理"]
  D --> F["层面垂直的定义\n层面垂直的判定定理\n层面垂直的性质定理"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook2/c61ce8107e9f2d21cd4ba8f3998b9f631ab30a52845cd5e7a9b632c986693ef2.jpg)

# 知识点一 平行的判定与性质

(1) 直线与平面垂直

<table><tr><td></td><td>文字语言</td><td>图形语言</td><td>符号语言</td></tr><tr><td>判定定理</td><td>如果一条直线与一个平面内的____垂直,则该直线与此平面垂直</td><td></td><td></td></tr><tr><td>性质定理</td><td>如果两条直线____同一个平面,那么这两条直线平行</td><td></td><td></td></tr></table>

(2) 平面与平面垂直

<table><tr><td></td><td>文字语言</td><td>图形语言</td><td>符号语言</td></tr><tr><td>判定定理</td><td>如果一个平面经过另一个平面的____,则这两个平面互相垂直</td><td></td><td></td></tr><tr><td>性质定理</td><td>如果两个平面互相垂直,则在一个平面内垂直于____的直线垂直于另一个平面</td><td></td><td></td></tr></table>

![](images/textbook2/cc0f240327a7015a10cfeed5f1b95626c8934e52b10e7b5fb4dd9893c33f0c0d.jpg)

# 知识点二 空间中垂直证明的方法

(1) 线线垂直的证明:

①相交垂直常用初中平面几何的知识来证明（勾股定理、三线合一等）  
②异面垂直证明： $a\bot \alpha ,b\subset \alpha \Rightarrow a\bot b$  
③ $a \perp \alpha, b \parallel \alpha \Rightarrow a \perp b$

(2) 线面垂直的证明:

①线面垂直的判定定理： $a\subset \alpha ,b\subset \alpha ,a\cap b = p,l\perp a,l\perp b\Rightarrow l\perp \alpha$  
②利用面面垂直的性质： $\alpha \perp \beta ,\alpha \cap \beta = l,a\subset \alpha$ 且 $a\bot l\Rightarrow a\bot \beta$  
③两个平面同时垂直第三个平面，则这两平面的交线垂直于第三个平面

(3) 面面垂直的证明:

①做出二面角，证明二面角的平面角为直角  
②面面垂直的判定定理： $a \perp \beta, a \subset \alpha \Rightarrow \alpha \perp \beta$

# 典例精讲 掌握要点·学以致用

![](images/textbook2/95422102e40fd873dd857a3c20c70bc01d755a3522a0b7d94800dda5267a808a.jpg)

# 题型 — 有关线面、面面平行的命题真假判断

![](images/textbook2/ba0fca7e67c46bd988c4f76dd6ace121bd85fd5a98638050e06674498cb749fc.jpg)

# 例题1

(1) 设 $m, n$ 是两条不同的直线, $\alpha, \beta$ 是两个不同的平面, 下列命题中正确的是 ( )

A. 若 $\alpha \perp \beta, m \subset \alpha, n \subset \beta,$ 则 $m \perp n$ .

B. 若 $\alpha // \beta, m \subset \alpha, n \subset \beta,$ 则 $m // n$ .

C. 若 $m \perp n, m \subset \alpha, n \subset \beta$ , 则 $\alpha \perp \beta$

D. 若 $m \perp \alpha, m // n, n // \beta$ , 则 $\alpha \perp \beta$

（2）已知平面 $\alpha \perp$ 平面 $\beta$ ， $\alpha \cap \beta = l$ ，点 $A \in \alpha$ ， $A \notin l$ ，直线 $AB \parallel l$ ，直线 $AC \perp l$ ，直线 $m \parallel \alpha$ ， $m \parallel \beta$ ，则下列四种位置关系中，不一定成立的是（ ）

A. $AB \parallel m$

B. $AC \perp m$

C. $AB \parallel \beta$

D. $AC \perp \beta$

# 变式1

（1）设 $l$ 为直线， $\alpha, \beta$ 是两个不同的平面．下列命题中正确的是（）

A. 若 $l//\alpha, l//\beta$ , 则 $\alpha//\beta$

B. 若 $l \perp \alpha, l \perp \beta$ , 则 $\alpha // \beta$

C. 若 $l \perp \alpha, l // \beta$ , 则 $\alpha // \beta$

D. 若 $\alpha \perp \beta, l // \alpha$ , 则 $l \perp \beta$

（2）m，n 是空间两条不同直线， $\alpha$ ， $\beta$ 是空间两条不同平面，下面有四个命题：

① $m \perp \alpha, n \parallel \beta, \alpha \parallel \beta \Rightarrow m \perp n;$  
② $m \perp n, \alpha \parallel \beta, m \perp \alpha \Rightarrow n \parallel \beta;$  
③ $m \perp n, \alpha \parallel \beta, m \parallel \alpha \Rightarrow n \perp \beta;$  
④ $m \perp \alpha, m \parallel n, \alpha \parallel \beta \Rightarrow n \perp \beta;$

其中真命题的编号是\_\_\_\_

![](images/textbook2/60f1cbbb91ed9db4553430a5c907ece6e52f64bcd05546913e14084948dafca9.jpg)

# 题型二 直线与平面垂直的判定与性质

![](images/textbook2/56726db24409323a1e57ed0e7856655fd79f020e54f7226e237a77d16c22136b.jpg)

# 例题2

（1）如图所示，在正方体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 中．求证： $① AC \perp$ 平面 $BDD_{1}$ ； $② BD_{1}\bot$ 面 $AB_{1}C$

![](images/textbook2/85ab8cbd6593cc6780ac90a4fe8c6aab7bf7efa440d47010eb3900cab87014d1.jpg)

<details>
<summary>text_image</summary>

D₁
A₁
B₁
C₁
D
A
B
C
</details>

（2）已知在三棱锥 A-BCD 中 AC=AD，BD=BC，求证： $AB \perp CD$ .

![](images/textbook2/7bc48edc318158124ac194728eb5fcfc835492c728ffd6aae1e10b467c491a41.jpg)

<details>
<summary>natural_image</summary>

Geometric diagram of a tetrahedron with vertices labeled A, B, C, D (no text or symbols beyond labels)
</details>

# 变式2

（1）如图，四面体 $P - ABC$ ， $PA\perp$ 面 $ABC$ ， $AB\perp BC$ ，过 $A$ 作 $AE\perp PB$ 交 $PB$ 于 $E$ ，过 $A$ 作 $AF\perp PC$ 交 $PC$ 于 $F$ ：求证： $PC\perp EF$

![](images/textbook2/cc626fbf60c0cca5e090150a5d546d6c0acf1294e0b61952f86612c42c38445c.jpg)

<details>
<summary>text_image</summary>

P
F
E
C
A
B
</details>

（2）如图，在四棱锥 $P - ABCD$ 中， $PA \perp$ 底面 $ABCD$ ， $AB \perp AD$ ， $AC \perp CD$ ， $\angle ABC = 60^\circ$ ， $PA = AB = BC$ ， $E$ 是 $PC$ 的中点．证明：(1) $CD \perp AE$ ；(2) $PD \perp$ 平面 $ABE$ ．

![](images/textbook2/5c383597de5726ce1eed7660bd24f98e892add96e9ae0320a5a898ea85a31d32.jpg)

<details>
<summary>text_image</summary>

P
A
E
D
B
C
</details>

![](images/textbook2/f7f8d049fb46414023d643f3ed202dce94cad33539510aff7533e4039972364d.jpg)

# 题型三 平面与平面垂直的判定与性质

# 例题3

如图，在四棱锥 $P - ABCD$ 中， $AB \perp AC$ ， $AB \perp PA$ ， $AB \parallel CD$ ， $AB = 2CD$ ， $E$ ， $F$ ， $G$ ， $M$ ， $N$ 分别为 $PB$ ， $AB$ ， $BC$ ， $PD$ ， $PC$ 的中点.

求证：(1) $CE \parallel$ 平面 PAD； (2)平面 $EFG \perp$ 平面 EMN.

![](images/textbook2/d5e43ff65872a78a461a042da68621303dd3431d09f99c822682ae64e61b2b03.jpg)

<details>
<summary>text_image</summary>

Geometric diagram of a triangular pyramid with labeled vertices and internal points, used for spatial geometry problems.
</details>

# 变式3

如图，在三棱锥 P-ABC 中，D, E, F 分别为棱 PC, AC, AB 的中点．已知 $PA \perp AC$ , PA = 6, BC = 8, DF = 5．求证：(1) 直线 $PA \parallel$ 平面 DEF；(2) 平面 $BDE \perp$ 平面 ABC.

![](images/textbook2/b9199d15c2099b377c2f4d1902cf76dd61659953dc3884b10961296db24ae874.jpg)

<details>
<summary>text_image</summary>

P
D
A
E
C
F
B
</details>

![](images/textbook2/009c5643fd8a7fd1cb8ac8805a80b0251dd6dbfad0b229d9635b6612120cb285.jpg)

# 题型 四 垂直关系中的探索性问题

# 例题4

（1）如图， $A$ 、 $B$ 、 $C$ 、 $D$ 是空间四点，在 $\triangle ABC$ 中， $AB = 2$ ， $AC = BC = \sqrt{2}$ ，等边 $\triangle ADB$ 所在的平面以 $AB$ 为轴可转动．当 $\triangle ADB$ 转动过程中，是否总有 $AB\perp CD$ ？请证明你的结论

![](images/textbook2/4c465144f2c27da46f71e0a9159a6443b52aac9fd0bd7ae8dcea9846bc493b20.jpg)

<details>
<summary>text_image</summary>

A
O
C
B
D
</details>

（2）如图，直三棱柱 $ABC - A_{1}B_{1}C_{1}$ 中， $AC = BC = 1$ ， $\angle ACB = 90^{\circ}$ ， $AA_{1} = \sqrt{2}$ ， $D$ 是 $A_{1}B_{1}$ 的中点.

①求证 $C_{1}D \perp$ 平面 $A_{1}B$ ;  
②当点 F 在 $BB_{1}$ 上什么位置时，会使得 $AB_{1} \perp$ 平面 $C_{1}DF$ ？并证明你的结论.

![](images/textbook2/7dce199727dd8276f3fc058d663edb6c2a7e0a2e224fd55ce63c9870a78726c3.jpg)

<details>
<summary>text_image</summary>

A
C
B
F
E
A₁
D
C₁
B₁
</details>

# 变式4

（1）如图，在四棱锥 $S - ABCD$ 中，底面 $ABCD$ 是正方形，其他四个侧面都是等边三角形， $AC$ 与 $BD$ 的交点为 $O$ 。

①求证： $SO \perp$ 平面 ABCD；  
②已知 E 为侧棱 SC 上一个动点．试问对于 SC 上任意一点 E，平面 BDE 与平面 SAC 是否垂直？若垂直，请加以证明；若不垂直，请说明理由.

![](images/textbook2/e4b1b4d94710dce2292fd6912f05a720340ecfb3368e43ec93666889c195178d.jpg)

<details>
<summary>text_image</summary>

Geometric diagram of a pyramid with labeled vertices and internal points, used in spatial geometry problems.
</details>

（2）如图已知平行六面体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 的底面 $ABCD$ 是菱形，且 $\angle C_{1}CB = \angle C_{1}CD = \angle BCD$

①证明 $C_{1}C \perp BD$ ;  
②当 $\frac{CD}{CC_{1}}$ 的值为多少时，能使 $A_{1}C\perp$ 平面 $C_{1}BD$ ？请给出证明.

![](images/textbook2/794a47db94484861498f6444f7bc33d0e97a276c34cc72fe4b0f4877aec0202c.jpg)

<details>
<summary>text_image</summary>

B₁
C₁
D₁
A₁
B
C
D
A
</details>

![](images/textbook2/85c6fc3685a4e9aa7fb968e162adef31335fa15692c7ba6fe751e72ba0fd3506.jpg)

# 题型五 垂直证明的综合

# 例题5

如图，棱长为1的正方体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 中，

(1) 求证: $AC \perp$ 平面 $B_{1}D_{1}DB;$  
(2) 求证: $BD_{1} \perp$ 平面 $ACB_{1}$  
(3) 求三棱锥 $B-ACB_{1}$ 体积.

![](images/textbook2/869c0beeed65bb1de2fc00852ac8f8fe77e1541fcdecbc98b8f523816d483f17.jpg)

<details>
<summary>text_image</summary>

D
A
B
C
D₁
A
B₁
C₁
</details>

# 变式5

如图，已知直三棱柱 $ABC-A_{1}B_{1}C_{1}$ ， $\angle ACB=90^{\circ}$ ，AC=BC=2， $AA_{1}=4$ 。

E、F 分别是棱 $CC_{1}$ 、AB 中点.

(1)求证： $CF \perp BB_{1}$ ;  
(2)求四棱锥 $A-ECBB_{1}$ 的体积;  
(3)判断直线CF和平面 $AEB_{1}$ 的位置关系，并加以证明.

![](images/textbook2/579f9981ac2f07c778ce1ce6aca3c9190c5feb9740594daad454816e8636dfbe.jpg)

<details>
<summary>text_image</summary>

C₁
A₁
E
B₁
C
A
F
B
</details>

# 课后巩固 勤看笔记·独立完成

1. 已知 $m, n$ 是两条直线， $\alpha, \beta$ 是两个平面，下列命题是真命题的是 \_\_\_\_.

(1) 若 $m \subset \alpha, n \parallel \alpha$ ，则 $m \parallel n$  
(2) 若 $m \parallel \alpha, m \parallel \beta$ ，则 $\alpha \parallel \beta$  
(3) 若 $\alpha \cap \beta = n, m // n$ ，则 $m // \alpha, m // \beta$  
(4) 若 $m \parallel \alpha, n \parallel \alpha$ ，则 $m \parallel n$  
(5) 若 $m \perp \alpha, \alpha \parallel \beta$ ，则 $m \perp \beta$  
(6) 若 $m \perp \alpha, n \parallel \alpha$ ，则 $m \perp n$

2. 已知 $m, l$ 是直线， $\alpha, \beta$ 是平面，下列命题中正确的是 \_\_\_\_.

（1）若 l 垂直 $\alpha$ 内两条相交直线，则 $l \perp \alpha$  
(2) 若 $l \parallel \alpha$ ，则 l 平行 $\alpha$ 内所有直线  
(3) 若 $m \subset \alpha, l \subset \beta, l \perp m$ ，则 $\alpha \perp \beta$  
(4) 若 $l \subset \alpha, l \perp \beta$ ，则 $\alpha \perp \beta$  
(5) 若 $m \subset \alpha, l \subset \beta, l \parallel m$ ，则 $\alpha \parallel \beta$  
(6) 若 $m \subset \alpha, l \subset \beta, \alpha \parallel \beta$ ，则 $l \parallel m$  
(7) 若 $l \perp \alpha, m // l, m \subset \beta$ ，则 $\alpha \perp \beta$  
(8) 若 $m \subset \alpha, l \subset \beta, \alpha \perp \beta$ ，则 $l \perp m$

3. 如图，矩形 $ABCD$ 中， $AB = 6, BC = 2\sqrt{3}$ ，沿对角线 $BD$ 将 $\Delta ABD$ 向上折起，使点 $A$ 移至 $P$ 点位置，且点 $P$ 在平面 $BCD$ 上的射影 $O$ 在 $CD$ 上，证明：平面 $PBD \perp$ 平面 $PBC$ .

![](images/textbook2/2cb34ef95d8cb5989ae64dddd7c004f7776b1c0f1f2c29a34cb6ff1108c89d07.jpg)

<details>
<summary>text_image</summary>

P
D
O
C
A
B
</details>

# 第 10 讲 空间距离和角度

# 思维导航 把握体系·心明所学

![](images/textbook2/ee4eb0c0b5dc6e042b262b7101ff6eeaf245678c708bffdc466fb1637eb759f3.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["空间距离和角度"] --> B["点到线的距离问题\n点到面的距离问题"]
  A --> C["空间的角度"]
  C --> D["直线与平面所成的角问题\n平面与平面所成的角问题"]
  A --> E["空间距离和角度综合"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook2/78f79ffba453fa88ec89905db928b872a9df18788d17486b09f75c021bf5c002.jpg)

# 知识点一点到面的距离

# 点到面的距离方法总结:

(1) 直接法;  
(2) 利用平行线转化;  
(3) 利用中点转化;  
（4）利用三棱锥体积等积转化

# 典例精讲 掌握要点·学以致用

![](images/textbook2/c302286b8eed31b85812d9a52aedfc69032af2e47a9370c2714d353804abb24c.jpg)

# 题型 — 点到线的距离、点到面的距离求法

![](images/textbook2/d96f55a9358c00af002f12d73dd833984c9a731cbd44a13a7f8147b4b0fcd0b0.jpg)

# 例题1

如图，已知 $P$ 为矩形ABCD所在平面外一点，且 $PA \perp$ 平面ABCD， $Q$ 为 $PA$ 中点， $AB = 3$ ， $BC = 4$ ， $PA = 2$ ，求：（1） $Q$ 到直线 $BD$ 的距离；（2）点 $P$ 到平面BQD的距离.

![](images/textbook2/a2cd8e29a07108c90090a627d15593604f3b2abca244725b492d69c979eac88d.jpg)

<details>
<summary>text_image</summary>

D
Q
A
R
D
C
</details>

# 变式1

如图，四棱锥 P-ABCD 的底面是边长为 1 的菱形， $\angle ABC=60^{\circ}$ ， $PC\perp$ 平面 ABCD，PC=1，E 是 PA 的中点，求点 E 到平面 PBC 的距离.

![](images/textbook2/0744bc6d635ead6d481120d5976d70afb4be4aae7f75ab9d5c27997c1c051ad0.jpg)

<details>
<summary>text_image</summary>

Geometric diagram of a tetrahedron with labeled vertices and internal points, used for spatial geometry problems.
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook2/22a41d44e491e436257c1b2a47b13fd6b7ee94802a86db7f6775affac15205db.jpg)

# 知识点二 直线与平面所成的角

直线与平面所成角:

(1) 定义: 平面的一条斜线和它在平面上的\_\_\_\_所成的\_\_\_\_, 叫做这条直线和这个平面所成的角. 如图所示, \_\_\_\_就是斜线 $AP$ 与平面 $\alpha$ 所成的角.

![](images/textbook2/322f246862c56beef5341aee693e3a2cca1256777b52e3fef7d62035b89f5ae6.jpg)

<details>
<summary>text_image</summary>

P
A
α
O
</details>

(2) 当直线 $AP$ 与平面垂直时, 它们所成的角的度数是 $90^{\circ}$ ; 当直线与平面平行或在平面内时, 它们所成的角的度数是\_\_\_\_; 线面角 $\theta$ 的范围: \_\_\_\_.

# 典例精讲 掌握要点·学以致用

![](images/textbook2/a53f80d89f328f524beff9bc9a0cc02a0a849a9b9787d8a42ee0a863d99f4c70.jpg)

# 题型二 直线与平面所成的角

# 例题2

（1）如图，在棱长为1的正方体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 中，①求 $BC_{1}$ 与平面 $ACC_{1}A_{1}$ 所成的角；②求 $A_{1}B_{1}$ 与平面 $A_{1}C_{1}B$ 所成的角的余弦值.

![](images/textbook2/3d503d1fc542dcb89174767d08f4f71b2e642d4dd8b68f0cbe371685becd52ca.jpg)

<details>
<summary>text_image</summary>

D₁
A₁
B₁
C₁
D
A
B
C
</details>

（2）如图，在三棱台 $ABC - DEF$ 中，平面 $BCFE \perp$ 平面 $ABC$ ， $\angle ACB = 90^{\circ}$ ， $BE = EF = FC = 1$ ， $BC = 2$ ， $AC = 3$ .

①求证： $BF \perp$ 平面ACFD；  
②求直线 BD 与平面 ACFD 所成角的余弦值.

![](images/textbook2/b10e213e3b19c5b69dce6aa0c922c224a7635daeed5bae2f8941c84763f66578.jpg)

<details>
<summary>natural_image</summary>

Geometric diagram of a polyhedron with labeled vertices A, B, C, D, E, F (no text or symbols beyond labels)
</details>

# 变式2

如图，四边形 ABCD 是矩形， $AB=1, AD=\sqrt{2}$ ，E 是 AD 的中点，BE 与 AC 交于点 F， $GF \perp$ 平面 ABCD.

①求证： $AF \perp$ 面 BEG；  
②若 AF=FG，求直线 EG 与平面 ABG 所成角的正弦值.

![](images/textbook2/e664ef9499c51263743b578b2d12f28d3e39fb801ab2e4ff67891624bb90eb87.jpg)

<details>
<summary>text_image</summary>

G
B
C
F
A
E
D
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook2/ee2d52aeb9cbd8894d8a382567a45404575b4f756ee76ec1d9c17e34bdb9f261.jpg)

# 知识点二平面与平面所成的角

平面与平面所成的角:

（1）定义：从一条直线出发的\_\_\_\_所组成的图形叫做二面角.

\_\_\_\_叫做二面角的棱．\_\_\_\_叫做二面角的面.

(2) 二面角的平面角

![](images/textbook2/b346acd7869845846eec1341d3843ba3092696e2ede0678493a882927f0fd738.jpg)

如图：在二面角 $\alpha-l-\beta$ 的棱 l 上任取一点 O，以点 O 为 \_\_\_\_，在半平面 $\alpha$ 和 $\beta$ 内分别作垂直于棱 l 的射线 OA 和 OB，则射线 OA 和 OB 构成的 \_\_\_\_ 叫做二面角的平面角.

# 典例精讲 掌握要点·学以致用

![](images/textbook2/e91202abedaf9bc1f7e254bc36f2f8f750415b4d67ce99f8bca5ee59b61b45e8.jpg)

# 题型三 二面角的求解

![](images/textbook2/f8f703f245ac2ceff3d84e86200ccdc3ffd522581ba69c4b43424e2ac3da09f0.jpg)

# 例题3

（1）正方体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 中，作截面 $BDC_{1}$ ，求二面角 $B - DC_{1} - C$ 的正切值的大小.

![](images/textbook2/766f9dde4887b1ce9b1a671baccf04716a2ba60aabca1a71b30ba7d20cb15c62.jpg)

<details>
<summary>text_image</summary>

D₁
A₁
B₁
C₁
D
A
B
C
</details>

（2）如图所示，四棱锥 $P - ABCD$ 的底面 $ABCD$ 是边长为1的菱形， $\angle BCD = 60^{\circ}$ ， $E$ 是 $CD$ 的中点， $PA$ 上底面 $ABCD$ ， $PA = \sqrt{3}$

①证明：平面 $PBE \perp$ 平面 PAB;  
②求二面角 A—BE—P 的大小.

![](images/textbook2/8908ba9ab12086c04a5795f533519da4546f643873f37ed9382c17fb90300c7d.jpg)

<details>
<summary>text_image</summary>

P
D
E
C
A
B
</details>

# 变式3

（1）如图，正方体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 中．求平面 $A_{1}BD$ 和平面 $C_1BD$ 相交所组成的二面角 $A_{1} - BD - C_{1}$ 的余弦值.

![](images/textbook2/d318da3104433a2cdabe1627cc52145f397dea1ef06dda412eae9702af842faa.jpg)

<details>
<summary>text_image</summary>

D₁
A₁
B₁
C₁
D
O
A
B
C
</details>

（2）在四棱锥 $P - ABCD$ 中， $ABCD$ 是矩形， $PA \perp$ 平面 $ABCD$ ， $M$ 、 $N$ 分别是 $AB$ 、 $PC$ 的中点， $PA = AD$

①求证：MN//平面PAD;  
②求二面角 P-CD-B 的大小

![](images/textbook2/26d006e92715271dfaefa696b417ced61d312285fe6827a3c7495ab3cdf41665.jpg)

<details>
<summary>text_image</summary>

P
N
D
C
A
M
B
</details>

![](images/textbook2/7554689ba81a891ecee1f498bca33c48db9c1ba5aead768482d87fce9287d9a2.jpg)

# 题型 四 直线与平面、平面与平面所成角的综合

# 例题4

（1）设 $A$ 在平面 $BCD$ 内的射影是直角三角形 $BCD$ 的斜边 $BD$ 的中点 $O, BC = CD = 1, AC = \sqrt{2}$ ,

求：①AC 与平面 BCD 所成角的大小；

②二面角 A-BC-D 正切值的大小;

![](images/textbook2/11be3dce979fe7e97057ea08e69f45b3f9b0ba5d12dd24ffc737aa0444b5a793.jpg)

<details>
<summary>text_image</summary>

A
B
O
C
D
</details>

（2）如图所示，在直三棱柱 $ABC - A_{1}B_{1}C_{1}$ 中，平面 $A_{1}BC\perp$ 侧面 $A_{1}B_{1}BA$ ，且 $AA_{1} = AB = 2$

①求证： $AB \perp BC$ ；  
②若直线 $AC$ 与平面 $A_{1}BC$ 所成角的正弦值为 $\frac{1}{2}$ ，求锐二面角 $A - A_{1}C - B$ 的大小.

![](images/textbook2/75f997a792288b61fb952e7527b93442a2434bda40d9af2b6851f5ba8aa7718a.jpg)

<details>
<summary>text_image</summary>

A₁
C₁
B₁
A
C
B
</details>

# 变式4

(1)如图，在直四棱柱 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 中，底面 $ABCD$ 为等腰梯形， $AB//CD, AB = 4, AB = CD = 2, AA_{1} = 2, E, E_{1}, F$ 分别是棱 $AD, AA_{1}, AB$ 的中点.

①证明：直线 $EE_{1}$ //平面 $FCC_{1}$ ;  
②求二面角 $B-FC_{1}-C$ 的余弦值.

![](images/textbook2/aae172a624543222e680d9debb212d0c3683668dae5ea8302215de2b3e812f4d.jpg)

<details>
<summary>text_image</summary>

D₁
C₁
A₁
B₁
E₁
D
C
E
A
F
B
</details>

（2）如图，在三棱锥 $P - ABC$ 中， $PA \perp$ 底面 $ABC$ ， $PA = AB$ ， $\angle ABC = 60^\circ$ ， $\angle BCA = 90^\circ$ ，点 $D$ 、 $E$ 分别在棱 $PB$ 、 $PC$ 上，且 $DE \parallel BC$ 。

①求证： $BC \perp$ 平面 PAC .  
②是否存在点 E 使得二面角 A—DE—P 为直二面角？并说明理由。

![](images/textbook2/64c05bfae36cd8fa548ea9e2790b98df682a65546acdfa405ae0991eb017f2a1.jpg)

<details>
<summary>text_image</summary>

Geometric diagram of a polyhedron with labeled vertices A, B, C, D, E, F and dashed lines indicating hidden edges
</details>

# 课后巩固 勤看笔记·独立完成

1. 如图，直三棱柱 $ABC-A_{1}B_{1}C_{1}$ 中， $\angle BAC=90^{\circ}$ ，AB=AC=2， $AA_{1}=\sqrt{6}$ ，则 $AA_{1}$ 与平面 $AB_{1}C_{1}$ 所成的角为（）

![](images/textbook2/e955b71906a9646cc11627887a6ba80ce5058b7ed49a39c950b24a0701c369ab.jpg)

<details>
<summary>text_image</summary>

B₁
A₁ C₁
B
A C
</details>

A. $\frac{\pi}{6}$

B. $\frac{\pi}{4}$

C. $\frac{\pi}{3}$

D. $\frac{\pi}{2}$

2. 已知在正方体 $ABCD-A_{1}B_{1}C_{1}D_{1}$ 中，点 E 是棱 $A_{1}B_{1}$ 的中点，则直线 AE 与平面 $BDD_{1}B_{1}$ 所成角的正弦值是 \_\_\_\_.  
3.如图，四面体ABCD中， $O,E$ 分别BD,BC的中点， $CA = CB = CD = BD = 2$ ； $AB = AD = \sqrt{2}$

（1）求证： $AO\perp$ 平面BCD；（2）求点 $E$ 到平面ACD的距离.

![](images/textbook2/e5ee71bd3d56936be71396b166ef14682c3038fd3fd4fb0634ef4a7d28e36674.jpg)

<details>
<summary>text_image</summary>

Geometric diagram of a tetrahedron with labeled vertices A, B, C, D, and E, showing solid and dashed edges.
</details>

4. 如图，在四棱锥 $P - ABCD$ 中，平面 $PAD \perp$ 平面 $ABCD, AB \parallel DC, \triangle PAD$ 是等边三角形，已知 $BD = 2AD = 8, AB = 2DC = 4\sqrt{5}$ .

（1）设 M 是 PC 上的一点，证明：平面 $MBD \perp$ 平面 PAD;  
(2) 求四棱锥 P-ABCD 的体积.

![](images/textbook2/0c8243a1f789ea622cd8c695662851b4f0b4749a7478cc457daa3f9e51c7dce3.jpg)

<details>
<summary>text_image</summary>

Geometric diagram of a tetrahedron with labeled vertices and internal points, used for spatial geometry problems.
</details>

# 第13讲概率

# 思维导航 把握体系·心明所学

![](images/textbook2/18a3b1001d8d9c0d15baf3febe671d237026830461e1603b2ebe1431a1d191b7.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["随机事件"] --> B{"概率"}
  C["互斥事件概率"] --> B
  D["随机事件：0 ≤ P(A) ≤ 1\n必然事件：P(Ω) = 1\n不可能事件：P(Φ) = 0"]
  E["独立事件的概率"] --> F["P(AB) = P(A)P(B)"]
  G["古典概型"] --> H["P(A) = m/n"]
  I["几何概型"] --> J["长度或角度型：一维、单变量\n面积型：二维、双变量\n体积型：三维、三变量"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook2/e7c9553e38bdd1e6c1a56ca33dc770a7cb090beb98e5cc3e5468960cef73735a.jpg)

# 知识点一 随机事件的概率

# 1. 事件的分类

<table><tr><td rowspan="2">确定事件</td><td>必然事件</td><td>在条件S下,一定会发生的事件叫做相对于条件S的必然事件</td></tr><tr><td>不可能事件</td><td>在条件S下,一定不会发生的事件叫做相对于条件S的不可能事件</td></tr><tr><td>随机事件</td><td colspan="2">在条件S下,可能发生也可能不发生的事件叫做相对于条件S的随机事件</td></tr></table>

# 2. 频率与概率

（1）频率：在相同的条件 $S$ 下重复 $n$ 次试验，观察某一事件 $A$ 是否出现，称 $n$ 次试验中事件 $A$ 出现的次数 $n_A$ 为事件 $A$ 出现的频数，称事件 $A$ 出现的比例 $f_n(A) = \frac{n_A}{n}$ 为事件 $A$ 出现的频率.  
（2）概率：对于给定的随机事件 $A$ ，如果随着试验次数的增加，事件 $A$ 发生的频率 $f_{h}(A)$ 稳定在某个常数上，把这个常数记作 $P(A)$ ，称为事件 $A$ 的概率，简称为 $A$ 的概率.

# 3. 事件的关系与运算

<table><tr><td></td><td>定义</td><td>符号表示</td></tr><tr><td>包含关系</td><td>如果事件A发生,则事件B一定发生,这时称事件B包含事件A(或称事件A包含于事件B)</td><td> $B \supseteq A$ (或 $A \subseteq B$ )</td></tr><tr><td>相等关系</td><td>若 $B \supseteq A$ 且 $A \supseteq B$ .</td><td> $A = B$ </td></tr><tr><td>并事件(和事件)</td><td>若某事件发生当且仅当事件A发生或事件B发生,称此事件为事件A与事件B的并事件(或和事件)</td><td> $A \cup B$ (或 $A + B$ .)</td></tr><tr><td>交事件(积事件)</td><td>若某事件发生当且仅当事件A发生且事件B发生,则称此事件为事件A与事件B的交事件(或积事件)</td><td> $A \cap B$ (或 $AB$ )</td></tr><tr><td>互斥事件</td><td>若 $A \cap B$ 为不可能事件,则称事件A与事件B互斥</td><td> $A \cap B = \emptyset$ </td></tr><tr><td>对立事件</td><td>若 $A \cap B$ 为不可能事件, $A \cup B$ 为必然事件,那么称事件A与事件B互为对立事件</td><td> $A \cap B = \emptyset P(A \cup B) = P(A) + P(B) = 1$ </td></tr></table>

# 4. 概率的几个基本性质

（1）概率的取值范围： $0 \leq P(A) \leq 1$ .  
(2) 必然事件的概率: $P(E)=1$ .  
(3) 不可能事件的概率: $P(F)=0$ .  
（4）互斥事件概率的加法公式：

如果事件 A 与事件 B 互斥，则 $P(A \cup B) = P(A) + P(B)$ .

若事件 $B$ 与事件 $A$ 互为对立事件，则 $P(A) = 1 - P(B)$ .

# 典例精讲 掌握要点·学以致用

![](images/textbook2/ca5135001872605656eee68e005ef5d854122eac0f4e2655ef40b2c65a3d67a7.jpg)

# 例题1

1. 一个袋中有5个白球和3个红球，从中任取3个，则随机变量为（）

A.所取球的个数

B. 其中所含白球的个数

C.所取白球和红球的总数

D.袋中球的总数

2. 在 200 件产品中，有 192 件一级品，8 件二级品，则事件

① “在这 200 件产品中任意选出 9 件，全部是一级品”  
② “在这 200 件产品中任意选出 9 件，全部是二级品”  
③ “在这 200 件产品中任意选出 9 件，不全是一级品”  
④ “在这 200 件产品中任意选出 9 件，其中不是一级品的件数小于 100”
\_\_\_\_是必然事件；\_\_\_\_是不可能事件；\_\_\_\_是随机事件。

![](images/textbook2/67b51f1ef09f46f438f3e5e3a77501343a37182e8841e8219903523338c7ed98.jpg)

# 变式1

1. ①某人射击一次,中靶;②从一副牌中抽到红桃 A;③种下一粒种子发芽;④掷一枚骰子,出现 6 点.其中是随机现象的是\_\_\_\_.

2. 指出下列事件是必然事件、不可能事件,还是随机事件?

(1) 如果 a, b 都是实数, 那么 $a + b = b + a$ .  
（2）从分别标有号数1,2,3,4,5,6,7,8,9,10的10张号签中任取一张,得到4号签.  
(3) 没有水分,种子发芽.  
（4）某电话总机在60秒内接到至少15次呼叫.  
(5) 在标准大气压下,水的温度达到 $50^{\circ}$ C 时沸腾.

# 例题2

1. 事件 A 发生的概率接近于 0, 则（）

A. 事件 A 不可能发生

B. 事件 A 也可能发生

C. 事件 A 一定发生

D. 事件 A 发生的可能性很大

2. 坛子中放有 3 个白球，2 个黑球，从中进行不放回地取球 2 次，每次取一球，用 A1 表示第一次取得白球，A2 表示第二次取得白球，则 A1 和 A2 是（）

A. 互斥的事件

B. 相互独立的事件

C. 对立的事件

D. 不相互独立的事件

# 变式2

1. 若在同等条件下进行 $n$ 次重复试验得到某个事件 $A$ 发生的频率 $f(n)$ ，则随着 $n$ 的逐渐增加，有（）

A. $f(n)$ 与某个常数相等

B. $f(n)$ 与某个常数的差逐渐减小

C. $f(n)$ 与某个常数差的绝对值逐渐减小

D. $f(n)$ 在某个常数附近摆动并趋于稳定

2. 下列说法正确的是（）

A. 如果一事件发生的概率为十万分之一，说明此事件不可能发生

B. 如果一事件不是不可能事件，说明此事件是必然事件

C. 事件的概率的范围是 $(0,1)$ .

D. 如果一事件发生的概率为 99.999%，说明此事件必然发生.

3. 袋中装有红球 3 个、白球 2 个、黑球 1 个，从中任取 2 个，则互斥而不对立的两个事件是（）

A. 至少有一个白球；至少有一个红球

B. 至少有一个白球；红、黑球各一个

C. 恰有一个白球；一个白球一个黑球

D. 至少有一个白球；都是白球

4. 从装有5个红球和3个白球的口袋内任取3个球，那么互斥而不对立的事件是（）

A. 至少有一个红球与都是红球

B. 至少有一个红球与都是白球

C. 恰有一个红球与恰有二个红球

D. 至少有一个红球与至少有一个白球

5. 从装有红球、白球和黑球各2个的口袋内一次取出2个球，给出以下事件：①两球都不是白球；②两球中恰有一个白球；③两球中至少有一个白球。其中与事件“两球都为白球”互斥而非对立的事件是（）

A. ①②B. ①③C. ②③D. ①②③

# 例题3

1. 从 0, 1, 2, 3, 4, 5 六个数字中，任取五个不同的数字组成一个五位数，则该数能被 2 或 5 整除的概率为 \_\_\_\_  
2. 某人有 4 把钥匙，其中 2 把能打开门，现随机地取 1 把钥匙试着开门，不能开门的就扔掉，问第二次才能打开门的概率是 \_\_\_\_；如果试过的钥匙不扔掉，这个概率是 \_\_\_\_.

# 变式3

1. 一个包装箱内有6件产品，其中4件正品，2件次品。现随机抽出两件产品。（要求罗列出所有的基本事件）

（1）求恰好有一件次品的概率。  
(2) 求都是正品的概率。  
（3）求抽到次品的概率。

2. 某企业生产的乒乓球被下届奥运会指定为乒乓球比赛专用球，目前有关部门对某批产品进行了抽样检测，检查结果如下表所示：

<table><tr><td>抽取球数 n</td><td>50</td><td>100</td><td>200</td><td>500</td><td>1 000</td><td>2 000</td></tr><tr><td>优等品数 m</td><td>45</td><td>92</td><td>194</td><td>470</td><td>954</td><td>1 902</td></tr><tr><td>优等品频率 $\frac{m}{n}$ </td><td></td><td></td><td></td><td></td><td></td><td></td></tr></table>

（1）计算表中乒乓球优等品的频率；  
(2) 从这批乒乓球产品中任取一个, 质量检查为优等品的概率是多少(结果保留到小数点后三位)?

# 例题4

1. 假设甲、乙两种品牌的同类产品在某地区市场上销售量相等，为了解它们的使用寿命，现从这两种品牌的产品中分别随机抽取100个进行测试，结果统计如图所示.

![](images/textbook2/2f442f523cba23680f4488acaaad1cbb1531dfc765cf7fe5f9e309a6bea60422.jpg)

<details>
<summary>histogram</summary>

| 品牌 | 寿命/小时 (Bin) | 频数 |
| --- | --- | --- |
| 甲品牌 | 100~150 | 5 |
| 甲品牌 | 150~200 | 20 |
| 甲品牌 | 200~250 | 40 |
| 甲品牌 | 250~300 | 25 |
| 甲品牌 | 300~350 | 10 |
| 乙品牌 | 100~150 | 10 |
| 乙品牌 | 150~200 | 20 |
| 乙品牌 | 200~250 | 30 |
| 乙品牌 | 250~300 | 25 |
| 乙品牌 | 300~350 | 15 |
</details>

（1）估计甲品牌产品寿命小于200小时的概率；  
(2) 这两种品牌产品中, 某个产品已使用了 200 小时, 试估计该产品是甲品牌的概率.

# 变式4

1. 经统计，在某储蓄所一个营业窗口等候的人数相应的概率如下：

<table><tr><td>排队人数</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5人及5人以上</td></tr><tr><td>概率</td><td>0.1</td><td>0.16</td><td>0.3</td><td>0.3</td><td>0.1</td><td>0.04</td></tr></table>

求: (1) 至多 2 人排队等候的概率是多少?  
(2) 至少 3 人排队等候的概率是多少?

2. 某超市为了解顾客的购物量及结算时间等信息，安排一名员工随机收集了在该超市购物的100位顾客的相关数据，如下表所示.

<table><tr><td>一次购物量</td><td>1至4件</td><td>5至8件</td><td>9至12件</td><td>13至16件</td><td>17件及以上</td></tr><tr><td>顾客数/人</td><td>x</td><td>30</td><td>25</td><td>y</td><td>10</td></tr><tr><td>结算时间/(分钟/人)</td><td>1</td><td>1.5</td><td>2</td><td>2.5</td><td>3</td></tr></table>

已知这 100 位顾客中一次购物量超过 8 件的顾客占 55%.

（1）确定 x, y 的值，并估计顾客一次购物的结算时间的平均值；  
(2) 求一位顾客一次购物的结算时间不超过 2 分钟的概率(将频率视为概率).

# 课后巩固 勤看笔记·独立完成

1. 甲、乙两人下棋，两人和棋的概率是 $\frac{1}{2}$ ，乙获胜的概率是 $\frac{1}{3}$ ，则乙不输的概率是（ ）

A. $\frac{5}{6}$

B. $\frac{2}{3}$

C. $\frac{1}{2}$

D. $\frac{1}{3}$

2. 在 5 张电话卡中，有 3 张移动卡和 2 张联通卡，从中任取 2 张，若事件“2 张全是移动卡”的概率是 $\frac{3}{10}$ ，那么概率是 $\frac{7}{10}$ 的事件是（）

A. 至多有一张移动卡

B. 恰有一张移动卡

C. 都不是移动卡

D. 至少有一张移动卡

3. 抛掷一粒骰子，观察掷出的点数，设事件 $A$ 为出现奇数点，事件 $B$ 为出现2点，已知 $P(A) = \frac{1}{2}$ ， $P(B) = \frac{1}{6}$ ，则出现奇数点或2点的概率为\_\_\_\_。

4. 口袋内装有一些大小相同的红球、白球和黑球，从中摸出1个球，摸出红球的概率为0.42，摸出白球的概率为0.28，若红球有21个，则黑球有\_\_\_\_个.

5. 三位同学参加跳高、跳远、铅球项目的比赛。若每人都选择其中两个项目，则有且仅有两人选择的项目完全相同的概率是( )

A. $\frac{2}{3}$

B. $\frac{2}{9}$

C. $\frac{1}{3}$

D. $\frac{7}{9}$

# 第 14 讲 古典概型与几何概型

# 要点精析 用心理解·牢记新知

![](images/textbook2/63c84168e20a46710044279dd40d02ec087c5e93a46c66905a67d91ea301993f.jpg)

# 知识点一 古典概型和几何概型概念

# 1. 基本事件的特点

（1）任何两个基本事件是互斥的.  
(2) 任何事件(除不可能事件)都可以表示成基本事件的和.

# 2. 古典概型

具有以下两个特点的概率模型称为古典概率模型，简称古典概型.

（1）试验中所有可能出现的基本事件只有有限个.  
(2) 每个基本事件出现的可能性相等.

3. 古典概型的概率公式：如果一次试验中可能出现的结果有 $n$ 个，而且所有结果出现的可能性都相等，那么每一个基本事件的概率都是 $\frac{1}{n}$ ；如果某个事件 $A$ 包括的结果有 $m$ 个，那么事件 $A$ 的概率 $P(A) = \frac{m}{n}$ .

即： $P(A)=\frac{A \text{包含的基本事件的个数}}{\text{基本事件的总数}}.$

# 4. 几何概型

(1) 定义: 如果每个事件发生的概率只与构成该事件区域的长度(面积或体积)成比例, 则称这样的概率模型为几何概率模型, 简称为几何概型.  
(2) 特点: ①无限性: 在一次试验中, 可能出现的结果有无限多个;  
②等可能性：每个结果的发生具有等可能性.

(3) 公式:

$$
P (A) = \frac {\text {构成事件} A \text {的区域长度（面积或体积）}}{\text {试验的全部结果所构成的区域长度（面积或体积）}}.
$$

# 典例精讲 掌握要点·学以致用

![](images/textbook2/4ad972608bc4cadf520ff39c236bfc3f20ac8e46a25113b482da5e73215c00f3.jpg)

# 题型二 古典概型

![](images/textbook2/d159a9fc692c099a5e96b823bcf21b883bc6aecd4b302c914e45a31665fac065.jpg)

# 例题1

1. 现有 6 道题，其中 4 道甲类题，2 道乙类题，张同学从中任取 2 道题解答．试求：

（1）所取的2道题都是甲类题的概率；（2）所取的2道题不是同一类题的概率.

# 变式1

1. 甲、乙两人参加法律知识竞答，共有10道不同的题目，其中选择题6道，判断题4道，甲、乙两人依次各抽一题.

(1) 甲抽到选择题、乙抽到判断题的概率是多少?  
(2) 甲、乙两人中至少有一人抽到选择题的概率是多少?

# 例题2

1. 将一颗骰子先后抛掷 2 次，观察向上的点数，求：

（1）两数中至少有一个奇数的概率；  
（2）以第一次向上点数为横坐标 $x$ ，第二次向上的点数为纵坐标 $y$ 的点 $(x, y)$ 在圆 $x^2 + y^2 = 15$ 的外部或圆上的概率.

# 变式2

1. 甲、乙两人玩猜数字游戏，先由甲心中想一个数字，记为 $a$ ，再由乙猜甲刚才所想的数字，把乙猜的数字记为 $b$ ，其中 $a, b \in \{1, 2, 3, 4, 5, 6\}$ ，若 $|a - b| \leq 1$ ，就称甲、乙“心有灵犀”。现任意找两人玩这个游戏，则他们“心有灵犀”的概率为（）

A. $\frac{1}{9}$

B. $\frac{2}{9}$

C. $\frac{7}{18}$

D. $\frac{4}{9}$

![](images/textbook2/badc56fdd7388acc24f1f56335f210fa4fbebfd7ace46f2f47e22bc2633274f4.jpg)

# 题型三 古典概型与统计的综合问题

![](images/textbook2/3e378116468c5384d2a14c8cfc15b6bd39d4d08dffb5de754f1f37bba5c7a2b9.jpg)

# 例题3

1. 为了解学生身高情况，某校以 $10\%$ 的比例对全校700名学生按性别进行分层抽样调查，测得身高情况的统计图如下：

男生女生

![](images/textbook2/7675b6dc29a9365f0245264e7fe1f2e8910dafa3b1726b969adf9361e38699c9.jpg)

（1）估计该校男生的人数；  
(2) 估计该校学生身高在 $170 \sim 185 \mathrm{~cm}$ 之间的概率;  
（3）从样本中身高在 $165 \sim 180 \, cm$ 之间的女生中任选 2 人，求至少有 1 人身高在 $170 \sim 180 \, cm$ 之间的概率.

# 变式3

1. 某车间共有 12 名工人，随机抽取 6 名，他们某日加工零件个数的茎叶图如图所示，其中茎为十位数，叶为个位数.

$$
\begin{array}{c c c c} 1 & 7 & 9 \\ 2 & 0 & 1 & 5 \\ 3 & 0 \end{array}
$$

（1）根据茎叶图计算样本均值；  
（2）日加工零件个数大于样本均值的工人为优秀工人．根据茎叶图推断该车间12名工人中有几名优秀工人？  
（3）从该车间 12 名工人中，任取 2 人，求恰有 1 名优秀工人的概率.

![](images/textbook2/fbd7ceb638afbca3acc016786b56dd70b79243cfdf14e155fae71a66b2b14394.jpg)

# 题型四 与长度、角度有关的几何概型

# 例题7

(1)如图,在等腰直角 $\triangle ABC$ 中,过直角顶点C作射线CM交AB于M,则使得AM小于AC的概率为\_\_\_\_.

![](images/textbook2/032cdfb8f6eda60b23464cf3e1d39aa5eae46cadcf3f011f6443efbfb693b464.jpg)

<details>
<summary>text_image</summary>

C
A     M     B
</details>

（2）如上题图，在等腰直角 $\triangle ABC$ 中，在线段AB上取点M，则使得AM小于AC的概率为\_\_\_\_。

# 变式7

（1）函数 $f(x) = -x^{2} + 2x$ ， $x \in [-1, 3]$ ，则任取一点 $x_{0} \in [-1, 3]$ ，使得 $f(x_{0}) \geq 0$ 的概率为 \_\_\_\_.  
（2）设 $A$ 为圆周上一点，在圆周上等可能地任取一点与 $A$ 连接，则弦长超过半径 $\sqrt{2}$ 倍的概率是( )

A. $\frac{3}{4}$

B. $\frac{1}{2}$

C. $\frac{1}{3}$

D. $\frac{3}{5}$

![](images/textbook2/33747d562b18447465cd041d289f983ff8081f1112f00058f8691edfa117a5cc.jpg)

# 题型五 与面积、体积有关的几何概型

![](images/textbook2/12aae68363589e1ffad1f2bf1c295481c0669019df6303d1bd6be39aa945b46d.jpg)

# 例题8

（1）由不等式组 $\left\{\begin{aligned}x&\leq0,\\ y&\geq0,\\ y&-x-2\leq0\end{aligned}\right.$ 确定的平面区域记为 $\Omega_{1}$ ，不等式组 $\left\{\begin{aligned}x+y&\leq1,\\ x+y&\geq-2\end{aligned}\right.$ 确定的平面区域记为 $\Omega_{2}$ ，在 $\Omega_{1}$ 中随机取一点，则该点恰好在 $\Omega_{2}$ 内的概率为()

A. $\frac{1}{8}$

B. $\frac{1}{4}$

C. $\frac{3}{4}$

D. $\frac{7}{8}$

（2）如图，在长方体 $ABCD - A_1B_1C_1D_1$ 中，有一动点在此长方体内随机运动，则此动点在三棱椎 $A - A_{1}BD$ 内的概率为 \_\_\_\_.

![](images/textbook2/4af3539592e73072764076a36f30327c42d141ae97ba9b9bc460400c448f4eb8.jpg)

<details>
<summary>text_image</summary>

D₁
C₁
A₁
D
B₁
C
A
B
</details>

![](images/textbook2/8bbf84c33352b85af76d06b783ef8524c93169224179ed6b6a86a70d84cb6be3.jpg)

# 变式8

（1）设不等式组 $\left\{\begin{aligned}0&\leq x\leq2,\\ 0&\leq y\leq2\end{aligned}\right.$ 表示的平面区域为D，在区域D内随机取一个点，则此点到坐标原点的距离大于2的概率是()

A. $\frac{\pi}{4}$

B. $\frac{\pi-2}{2}$

C. $\frac{\pi}{6}$

D. $\frac{4-\pi}{4}$

（2）一只蜜蜂在一个棱长为3的正方体内自由飞行，若蜜蜂在飞行过程中始终保持与正方体6个表面的距离均大于1，称其为“安全飞行”，则蜜蜂“安全飞行”的概率为\_\_\_\_。

![](images/textbook2/013ad4ba305dd9519a794a2b47682d13122b6aca18b7e3a04d9f52f009a588d5.jpg)

# 题型六 几何概型实际问题

# 例题9

（1）张先生订了一份报纸，送报人在早上6：30～7：30之间把报纸送到他家，张先生离开家去上班的时间在早上7：00～8：00之间，则张先生在离开家之前能得到报纸的概率是\_\_\_\_。

# 变式9

(1) 将一段 1 米长的木棍折成三段, 则这三段木棍能围成三角形的概率为 \_\_\_\_.

# 课后巩固 勤看笔记·独立完成

1. 取一根长度为 $4\mathrm{m}$ 的绳子，拉直后在任意位置剪断，那么剪得的两段都不少于 $1\mathrm{m}$ 的概率是( )

A. $\frac{1}{4}$

B. $\frac{1}{3}$

C. $\frac{1}{2}$

D. $\frac{2}{3}$

2. 在长为 $12 \mathrm{~cm}$ 的线段 $AB$ 上任取一点 $C$ . 现作一矩形, 邻边长分别等于线段 $AC$ , $CB$ 的长, 则该矩形面积大于 $20 \mathrm{~cm}^{2}$ 的概率为( )

A. $\frac{1}{6}$

B. $\frac{1}{3}$

C. $\frac{2}{3}$

D. $\frac{4}{5}$

3. 如图，在圆心角为直角的扇形 $OAB$ 中，分别以 $OA, OB$ 为直径作两个半圆。在扇形 $OAB$ 内随机取一点，则此点取自阴影部分的概率是（）

![](images/textbook2/8d33073e3fb802d84cafe655d97b22dd326e9904b214005656e9d8882f5f451b.jpg)

<details>
<summary>text_image</summary>

B
O
A
</details>

A. $\frac{1}{2}-\frac{1}{\pi}$

B. $\frac{1}{\pi}$

C. $1 - \frac{2}{\pi}$

D. $\frac{2}{\pi}$

4. 设关于 $x$ 的一元二次方程 $x^{2} + 2ax + b^{2} = 0$ . 若 $a$ 是从区间 $[0, 3]$ 任取的一个数， $b$ 是从区间 $[0, 2]$ 任取的一个数，则方程有实根的概率为 \_\_\_\_.

5. 身处广州的姐姐和身处沈阳的弟弟在春节前约定分别乘 $A, B$ 两列火车在郑州火车站会面，并约定先到者等待时间不超过10分钟。当天 $A, B$ 两列火车正点到站的时间是上午9点，每列火车到站的时间误差为 $\pm 15$ 分钟，不考虑其他因素，求姐弟俩在郑州火车站会面的概率。