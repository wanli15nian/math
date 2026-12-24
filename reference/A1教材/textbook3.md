# 目录 CONTENTS

第 1 讲 空间向量的基本运算.... 1  
第 2 讲 向量法在立体几何中的应用....12  
第 3 讲 直线的方程....24  
第 4 讲 圆的方程....35  
第 5 讲 直线和圆的综合....46  
第 6 讲 等差数列.... 53  
第 7 讲 等比数列.... 60  
第 8 讲 数列求和.... 67  
第 9 讲 递推数列的通项公式....76

# 第1讲

# 空间向量的基本运算

# 思维导航 把握体系·心明所学

![](images/textbook3/2a8d90474617cb5f46e13468a9e136bdad22059cb296b7bfe7837042e9696279.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["加减运算\n数乘运算\n数量积运算"] --> B["空间向量的线性运算"]
  C["坐标表示\n坐标运算"] --> D["空间向量的坐标运算"]
  B --> E["空间向量基本运算"]
  D --> E
  E --> F["空间向量基本定理"]
  F --> G["共面向量及推论"]
  H["平行垂直条件"] --> I["(1) ā//b̄(b̄ ≠ 0) ⇔ ā = λb̄ ⇔ {x₁ = λx₂\ny₁ = λy₂ ⇔ x₁/x₂ = y₁/y₂ = z₁/z₂;}\nz₁ = λz₂"]
  I --> J["(2) ā ⊥ b̄ ⇔ ā · b̄ = 0 ⇔ x₁x₂ + y₁y₂ + z₁z₂ = 0."]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook3/457612ef641e5739dc95020f3f4f0e0e28d7ed24122b18054dfd515a0e52b325.jpg)

# 知识点一 空间向量的几个重要定理

1. 空间向量及其加减运算：与平面向量一样，空间向量加减运算同样遵循平行四边形法则及三角形法则，进而遵循一样的数乘运算  
2. 空间向量的数量积运算: 数量积: 称 $\vec{a} \cdot \vec{b} = |\vec{a}| \cdot |\vec{b}| \cdot \cos <\vec{a}, \vec{b} >$ 为空间两个向量 $\vec{a}, \vec{b}$ 的数量积
记向量 $\vec{a}$ 和 $\vec{b}$ 的夹角为： $<\vec{a}, \vec{b}>$ 且 $0 \leq <\vec{a}, \vec{b} > \leq \pi$  
3. 共面向量定理及推论: 平行于同一平面的向量叫共面向量. 向量 $\vec{p}$ 与向量 $\vec{a}, \vec{b}$ 共面的充要条件是存在有序实数对 x、y 使 $\vec{p} = x\vec{a} + y\vec{b}$

推论 1：空间一点 P 位于平面 MAB 内的充要条件是：存在有序实数对 x、y 使 $\overrightarrow{MP}=x\overrightarrow{MA}+y\overrightarrow{MB}$

推论 2：对于空间任一点 O，和不共线三点 A、B、C， $\overrightarrow{OP}=x\overrightarrow{OA}+y\overrightarrow{OB}+z\overrightarrow{OC}$ 且 $x+y+z=1$ ，则 P、A、B、C 四点共面

4. 空间向量的基本定理: 如果三个向量 $\vec{a}, \vec{b}, \vec{c}$ 不共面, 那么对空间任一向量 $\vec{p}$ , 存在一个唯一的有序实数组 x、y、z, 使 $\vec{p} = x\vec{a} + y\vec{b} + z\vec{c}$ , 其中 $\left\{\vec{a}, \vec{b}, \vec{c}\right\}$ 叫做空间的一个基底, $\vec{a}, \vec{b}, \vec{c}$ 为基向量

# 典例精讲 掌握要点·学以致用

![](images/textbook3/74ab4953584910c24029af3e0be358aa6c59683251dc9fcf9669ff50ee23c2e5.jpg)

# 题型一 空间向量的概念、表示和运算

# 例题1 ★

下列命题正确的是（）

A. 若 $\vec{a}$ 与 $\vec{b}$ 共线， $\vec{b}$ 与 $\vec{c}$ 共线，则 $\vec{a}$ 与 $\vec{c}$ 共线；  
B. 向量 $\vec{a}, \vec{b}, \vec{c}$ 共面就是它们所在的直线共面;  
C. 零向量没有确定的方向;  
D. 若 $\vec{a} // \vec{b}$ ，则存在唯一的实数 $\lambda$ 使得 $\vec{a} = \lambda \vec{b}$ .

# 变式1 ★

①向量 a 与 b 平行，则 a 与 b 的方向相同或相反；  
②两个有共同起点而且相等的向量，其终点必相同；  
③两个有公共终点的向量，一定是共线向量；  
④若 $\vec{a},\vec{b},\vec{c}$ 是共面向量，则存在实数 m、n，使得 $\vec{a}=m\vec{b}+n\vec{c}$ .  
⑤若 $\left\{\vec{a},\vec{b},\vec{c}\right\}$ 是空间向量的一组基底，则 $x\vec{a}+y\vec{b}+z\vec{c}=\vec{0}\Leftrightarrow x=y=z=0$

其中假命题的个数为( )

A. 2

B. 3

C. 4

D. 1

# 例题2 ★

如图已知空间四边形 $OABC$ ，其对角线 $OB, AC$ ， $M, N$ 分别是对边 $OA, BC$ 的中点，点 $G$ 在线段 $MN$ 上，且 $MG = 2GN$ ，用基底向量 $\overrightarrow{OA}, \overrightarrow{OB}, \overrightarrow{OC}$ 表示向量 $\overrightarrow{OG}$ .

![](images/textbook3/e0fe151a95488759d20def026c247a6cf888d7d6725c550b6880b72e2877e5d7.jpg)

<details>
<summary>text_image</summary>

O
M
C
A
G
N
B
</details>

# 变式2 ★

（1）如图：在平行六面体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 中， $M$ 为 $A_{1}C_{1}$ 与 $B_{1}D_{1}$ 的交点．若 $\overrightarrow{AB} = \vec{a},\overrightarrow{AD} = \vec{b},\overrightarrow{AA_{1}} = \vec{c}$ ，则下列向量中与 $\overrightarrow{BM}$ 相等的向量是（） $D_{1}$

A. $-\frac{1}{2} \vec{a} + \frac{1}{2} \vec{b} + \vec{c}$

B. $\frac{1}{2}\vec{a} +\frac{1}{2}\vec{b} +\vec{c}$

C. $-\frac{1}{2} \vec{a} - \frac{1}{2} \vec{b} + \vec{c}$

D. $\frac{1}{2}\vec{a} -\frac{1}{2}\vec{b} +\vec{c}$

![](images/textbook3/6cfa3f16d15ca7066e39bcc9d8765b693e6eda295984a2d4ba9dc3546cc553d6.jpg)

<details>
<summary>text_image</summary>

D₁
M
C₁
A₁
B₁
D
C
A
B
</details>

(2) 已知正方体 $ABCD-A_{1}B_{1}C_{1}D_{1}$ 中，点 F 是侧面 $CDD_{1}C_{1}$ 的中心， $\overrightarrow{AF}=\overrightarrow{AD}+x\overrightarrow{AB}+y\overrightarrow{AA_{1}}$ ，求 x-y 的值.

![](images/textbook3/8d70082511e56e87547364e5f83edbb5ab19a692d0102c61c9f095dae593a72d.jpg)

# 题型二 空间向量共线、共面的判定

# 例题3 ★

已知非零向量 $\overrightarrow{e_1},\overrightarrow{e_2}$ 不共线，如果 $\overrightarrow{AB} = \overrightarrow{e_1} +\overrightarrow{e_2},\overrightarrow{AC} = 2\overrightarrow{e_1} +8\overrightarrow{e_2},\overrightarrow{AD} = 3\overrightarrow{e_1} -3\overrightarrow{e_2}$ ，求证： $A$ 、 $B$ 、 $C$ 、 $D$ 四点共面.

# 变式3 ★

（1）设 $e_{1}$ ， $e_{2}$ 是空间两个不共线的向量，已知 $\overrightarrow{AB}=e_{1}+ke_{2}$ ， $\overrightarrow{BC}=5e_{1}+4e_{2}$ ， $\overrightarrow{DC}=-e-2e_{2}$ ，且 A, B, D 三点共线，则实数 k 的值是 \_\_\_\_。

（2）已知向量 a, b，且 $\overrightarrow{AB} = a + 2b$ ， $\overrightarrow{BC} = -5a + 6b$ ， $\overrightarrow{CD} = 7a - 2b$ ，则一定共线的三点是（）

A. A、B、D

B. $A 、 B 、 C$

C. B、C、D

D. $A 、 C 、 D$

# 例题4 ★★

如图所示，已知矩形 ABCD 和矩形 ADEF 所在的平面互相垂直，点 M，N 分别在对角线 BD，AE 上，且 $BM=\frac{1}{3}BD$ ， $AN=\frac{1}{3}AE$ 。求证：向量 $\overrightarrow{MN}$ ， $\overrightarrow{CD}$ ， $\overrightarrow{DE}$ 共面。

![](images/textbook3/55b39465c7aed67e5d7357c940c1819f601ab5f980400df828ea73c775f38b22.jpg)

<details>
<summary>text_image</summary>

Geometric diagram with labeled points and lines, likely from a math problem or proof
</details>

# 变式4 ★

在平行六面体 $ABCD - A_{1}B_{1}C_{1}D_{1}$ 中， $O$ 是 $B_{1}D_{1}$ 的中点，求证： $B_{1}C // \text{平面} ODC_{1}$

![](images/textbook3/b41977033f0d81c39d654cfda0174f384826504d36bdb60229a2c5d09637a826.jpg)

<details>
<summary>text_image</summary>

D₁
C₁
O
A₁
B₁
C
D
A
B
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook3/a3d3272e9a8718852da2b0478dc6ac7f072e890dae8b9931f54fdbd0bd1122ca.jpg)

# 知识点二 空间向量的坐标

1. 空间向量的坐标表示:

①坐标 $\vec{a}=(x,y,z)$ ②向量的坐标记法： $\vec{a}=x\vec{i}+y\vec{j}+z\vec{k}$

③两点的距离公式：设点 $P_{1}(x_{1},y_{1},z_{1}),P_{2}(x_{2},y_{2},z_{2})$ ,

则 $\left|P_{1}P_{2}\right| = \sqrt{\left(x_{2} - x_{1}\right)^{2} + \left(y_{2} - y_{1}\right)^{2} + \left(z_{2} - z_{1}\right)^{2}}$

2. 向量坐标运算法则：设 $\vec{a} = (x_1, y_1, z_1), \vec{b} = (x_2, y_2, z_2)$

(1) $\vec{a} +\vec{b} = (x_1 + x_2,y_1 + y_2,z_1 + z_2)$

(2) $\vec{a} -\vec{b} = (x_1 - x_2,y_1 - y_2,z_1 - z_2)$

(3) $\lambda \vec{a} = (\lambda x_1, \lambda y_1, \lambda z_1)$

(4) $\vec{a} \cdot \vec{b} = x_{1} \cdot x_{2} + y_{1} \cdot y_{2} + z_{1} \cdot z_{2}$

3. 空间向量平行和垂直的条件：设向量 $\vec{a} = (x_1, y_1, z_1), \vec{b} = (x_2, y_2, z_2)$

(1) $\vec{a} // \vec{b} (\vec{b} \neq 0) \Leftrightarrow \vec{a} = \lambda \vec{b} \Leftrightarrow \begin{cases} x_1 = \lambda x_2 \\ y_1 = \lambda y_2 \\ z_1 = \lambda z_2 \end{cases} \Leftrightarrow \frac{x_1}{x_2} = \frac{y_1}{y_2} = \frac{z_1}{z_2};$

(2) $\vec{a} \perp \vec{b} \Leftrightarrow \vec{a} \cdot \vec{b} = 0 \Leftrightarrow x_1x_2 + y_1y_2 + z_1z_2 = 0.$

![](images/textbook3/ec034e8b64b8d7ef1671c2e29ad43722b6c17bc191a177d20d74cbaa66285406.jpg)

# 题型 三 空间向量的平行、垂直的判定

# 例题5 ★★

（1）若 $\vec{a}=(1,1,x),\vec{b}=(1,2,1),\vec{c}=(1,1,1)$ ，满足条件 $(\vec{c}-\vec{a})\cdot(2\vec{b})=-2$ ，则 x= \_\_\_\_.

（2）若 $\vec{a} = (2x,1,3),\vec{b} = (1, - 2y,9)$ ，如果 $\vec{a}$ 与 $\vec{b}$ 为共线向量，则（

A. $x = 1, y = 1$

B. $x = \frac{1}{2}, y = -\frac{1}{2}$

C. $x=\frac{1}{6}, y=-\frac{3}{2}$

D. $x = -\frac{1}{6}, y = \frac{3}{2}$

（3）已知向量 $\vec{a}=(2,4,x),\vec{b}=(2,y,2)$ ，若 $\left|\vec{a}\right|=6,\vec{a}\perp\vec{b}$ ，则 $x+y$ 的值是 \_\_\_\_.

# 变式5 ★★

（1）已知 $\vec{a} = (2,4,5),\vec{b} = (3,x,y)$ ，若 $\vec{a} // \vec{b}$ ，则（ ）

A. $x = 6, y = 15$

B. $x = 3, y = \frac{15}{2}$

C. $x = 3, y = 15$

D. $x = 6, y = \frac{15}{2}$

（2）空间三点 $A(1,5,-2)$ , $B(2,4,1)$ , $C(p,3,q+2)$ ，且 A、B、C 三点共线，则 p=\_\_\_\_，
q = \_\_\_\_

（3）已知 $\vec{a} = (2, -1, 3), \vec{b} = (-4, 2, x), \vec{c} = (1, -x, 2)$ ，若 $(\vec{a} + \vec{b}) \perp \vec{c}$ ，则 $x =$ \_\_\_\_

![](images/textbook3/d5d7477101e6afd7020b353b0c260fe18f0d6cab9443ee5f391306b03444baf3.jpg)

# 题型 四 空间向量的距离角度

# 例题6 ★★

如图已知在平行六面体 $ABCD-A'B'C'D'$ 中 AB=4,AD=3, $AA'=5,\angle BAD=90^{\circ}$ $\angle BAA=\angle DAA'=60^{\circ}$ ，求 $AC'$ 的长.

![](images/textbook3/81960e17e1f3c55fd0f7e6e1910ee5b5aa172a79681741f9af1ed6560263df84.jpg)

<details>
<summary>text_image</summary>

D'
A'
B'
C'
D
C
A
B
</details>

# 变式6 ★★

已知平行六面体 $ABCD-A'B'C'D'$ 中，顶点 A 为端点的三条棱长都等于 1，且两两夹角都是 $60^{\circ}$ ，则对角线 $AC'$ 的长是 \_\_\_\_

# 例题7 ★★★

棱长为 1 的正方体 $ABCD-A_{1}B_{1}C_{1}D_{1}$ 中，E，F，G 分别是 $DD_{1}$ ，BD， $BB_{1}$ 的中点.

（1）求证： $EF \perp CF;$  
(2) 求 $\overrightarrow{EF}$ 与 $\overrightarrow{CG}$ 所成角的余弦值;  
(3) 求 CE 的长.

# 变式7 ★★★

如图，在四棱锥 P-ABCD 中，底面是边长为 2 的菱形， $\angle DAB=60^{\circ}$ ，对角线 AC 与 BD 相交于点 O， $PO \perp$ 平面 ABCD，PB 与平面 ABCD 所成的角为 $60^{\circ}$ .

（1）求四棱锥 P-ABCD 的体积；  
（2）若 E 是 PB 的中点，求异面直线 DE 与 PA 所成角的余弦值.

![](images/textbook3/ee258d18123efd93365407680277bcd1feb3808d9a3a894237df96b392f27a5d.jpg)

<details>
<summary>text_image</summary>

P
D
E
A
O
C
B
</details>

# 课后巩固 勤看笔记·独立完成

1. 在下列命题中:

①若 $\vec{a}$ 、 $\vec{b}$ 共线，则 $\vec{a}$ 、 $\vec{b}$ 所在的直线平行；  
②若 $\vec{a},\vec{b}$ 所在的直线是异面直线，则 $\vec{a},\vec{b}$ 一定不共面；  
③若 $\vec{a}$ 、 $\vec{b}$ 、 $\vec{c}$ 三向量两两共面，则 $\vec{a}$ 、 $\vec{b}$ 、 $\vec{c}$ 三向量一定也共面；

④已知三向量 $\vec{a},\vec{b},\vec{c}$ ，则空间任意一个向量 $\vec{p}$ 总可以唯一表示 $\vec{p}=x\vec{a}+y\vec{b}+z\vec{c}$ .

其中正确命题的个数为（）

A. 0

B. 1

C. 2

D. 3

2. 已知向量 $\vec{a} = (8, \frac{x}{2}, x), \vec{b} = (x, 1, 2)$ ，其中 $x > 0$ 。若 $\vec{a} // \vec{b}$ ，则 $x$ 的值为（）

A. 8

B. 4

C. 2

D. 0

3. 在四面体 $O - ABC$ 中， $\overrightarrow{OA} = \vec{a},\overrightarrow{OB} = \vec{b},\overrightarrow{OC} = \vec{c}$ ， $D$ 为 $BC$ 的中点， $E$ 为 $AD$ 的中点，则 $\overrightarrow{OE}$ 可表示为(用 $a,b,c$ 表示)( )

A. $\frac{1}{2} \vec{a} + \frac{1}{4} \vec{b} + \frac{1}{4} \vec{c}$

B. $\frac{1}{2} \vec{a} + \frac{1}{3} \vec{b} - \frac{1}{2} \vec{c}$

C. $\frac{1}{3}\vec{a} +\frac{1}{4}\vec{b} +\frac{1}{4}\vec{c}$

D. $\frac{1}{3}\vec{a} -\frac{1}{4}\vec{b} +\frac{1}{4}\vec{c}$

4. 已知 $\vec{a}=3\vec{m}-2\vec{n}-4\vec{p},\vec{b}=(x+1)\vec{m}+8\vec{n}+2y\vec{p}$ 且 $\vec{m},\vec{n},\vec{p}$ 异面, 若 $\vec{a}//\vec{b}$ , 则 x=\_\_\_\_, y=\_\_\_\_.

5. 若 A、B、C 共线，O 为空间一点，且 $x\overrightarrow{OA} + y\overrightarrow{OB} + z\overrightarrow{OC} = \vec{0}$ ，则 $x + y + z =$ \_\_\_\_ .

6. 求证: $\vec{a}=(1,6,-3),\vec{b}=(1,-2,9),\vec{c}=(-4,8,-36)$ 共面.

7. 设动点 $P$ 在棱长为 1 的正方体 $ABCD - A_1B_1C_1D_1$ 的对角线 $BD_1$ 上, 记 $\frac{D_1P}{D_1B} = \lambda$ , 当 $\angle APC$ 为钝角时, 求 $\lambda$ 的取值范围.

8. $PA$ 、 $PB$ 、 $PC$ 是互相垂直的三条直线，做 $PM \perp$ 平面 $ABC$ 于 $M$ ，若 $\left|\overrightarrow{PA}\right| = 1$ 、 $\left|\overrightarrow{PB}\right| = \left|\overrightarrow{PC}\right| = 2$

（1）试用 $\overrightarrow{PA}$ 、 $\overrightarrow{PB}$ 、 $\overrightarrow{PC}$ 表示 $\overrightarrow{PM}$ ，并求 $\overrightarrow{PM}$ 的长度.  
(2) 求 AM 与 PB 所成角的余弦值.

# 第2讲

# 向量在立体几何中的应用

# 思维导航 把握体系·心明所学

![](images/textbook3/0dc35939b8b9ed66a0cbcf1a910108a4f3cfbc59ad84c671beb94d0e9d020c86.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["直线的方向向量\n与平面的法向量"] --> B["用空间向量\n解立体几何"]
  C["用空间向量证平行与垂直问题"] --> B
  B --> D["求空间角"]
  B --> E["求空间距离"]
  
  subgraph Details
  D --> F["&quot;异面直线所成角 (0°,90°) ⊙ cosθ = |a·b/|a||b|<br>  D --> G[&quot;直线与平面所成角 [0°,90°"] ⊙ sinθ = |a·n/|a||n|
  D --> H["&quot;二面角 [0°,180°"] ⊙ cosθ = n̄₁·n̄₂/|n̄₁||n̄₂|
  E --> I["点到直线的距离\n直线与平面的距离\n平行平面之间的距离"]
  I --> J["d = |a·n/|n̄|"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook3/0081f4c8c246ffaacf02d5206c8f30ad75e6646b28c8b080553e2759e567d108.jpg)

# 知识点一直线、平面的向量表示

1. 直线的方向向量：直线的方向向量就是指和这条直线所对应向量平行(或共线)的向量

直线的表示方法：直线上任一点 $A$ 加上其方向向量 $\vec{a}$

2. 平面的法向量: 已知平面 $\alpha$ , 如果向量 $n$ 的基线与平面 $\alpha$ 垂直, 则向量 $n$ 叫做平面 $\alpha$ 的法向量或说向量 $n$ 与平面 $\alpha$ 正交

(1) 平面法向量的性质:

①平面 $\alpha$ 的一个法向量垂直于与平面 $\alpha$ 共面的所有向量  
②一个平面的法向量有无限多个，它们互相平行

(2) 平面法向量的求法: 若要求出一个平面的法向量的坐标, 一般要建立空间直角坐标系, 然后用待定系数法求解, 一般步骤如下:

①设出平面的法向量为 $\vec{n}=(x,y,z)$  
②找出（求出）平面内的两个不共线的向量的坐标 $\vec{a} = (a_{1},b_{1},c_{1})$ ， $\vec{b} = (a_2,b_2,c_2)$  
③根据法向量的定义建立关于 $x, y, z$ 的方程组 $\begin{cases} \vec{n} \cdot \vec{a} = 0 \\ \vec{n} \cdot \vec{b} = 0 \end{cases}$  
④解方程组，取其中一个解，即得法向量

平面的表示方法：平面上任一点 $A$ 加上其法向量 $\vec{a}$

![](images/textbook3/1ef39d7c62b5431bf974fa719e46e7069894bef0c2ae501124e0f2c02ac8d3f1.jpg)

# 知识点二 线面位置关系的向量表达

1. 若两直线 $l_{1}, l_{2}$ , 的方向向量分别是 $\vec{u}_{1}, \vec{u}_{2}$ , 则有 $l_{1} // l_{2} \Leftrightarrow \vec{u}_{1} // \vec{u}_{2}$ , $l_{1} \perp l_{2} \Leftrightarrow \vec{u}_{1} \perp \vec{u}_{2}$  
2. 若两平面 $\alpha, \beta$ 的法向量分别是 $\vec{v}_1, \vec{v}_2$ ，则有 $\alpha // \beta \Leftrightarrow \vec{v}_1 // \vec{v}_2$ ， $\alpha \perp \beta \Leftrightarrow \vec{v}_1 \perp \vec{v}_2$  
3. 若直线 $l$ 的方向向量是 $\vec{u}$ ，平面 $\alpha$ 的法向量是 $\vec{v}$ ，则有 $l // \alpha \Leftrightarrow \vec{u} \perp \vec{v}$ ， $l \perp \alpha \Leftrightarrow \vec{u} // \vec{v}$

![](images/textbook3/335796cd0071c829c18e9f6b220d16c4155204ee58d65f7d4d6ca34e44e11ac4.jpg)

# 知识点三 向量法求解空间中的角度和距离

# 1. 角度求解:

<table><tr><td>角的分类</td><td>向量求法</td><td>范围</td></tr><tr><td>异面直线所成的角</td><td>设两异面直线所成的角为 $\theta$ ,它们的方向向量分别为 $a,b$ ,则 $\cos\theta=|\cos\langle a,b\rangle|=\frac{|a\cdot b|}{|a||b|}$ </td><td> $\left(0,\frac{\pi}{2}\right]$ </td></tr><tr><td>直线与平面所成的角</td><td>设直线 $l$ 与平面 $\alpha$ 所成的角为 $\theta$ , $l$ 的方向向量为 $a$ ,平面 $\alpha$ 的法向量为 $n$ ,则 $\sin\theta=|\cos\langle a,n\rangle|=\frac{|a\cdot n|}{|a||n|}$ </td><td> $\left[0,\frac{\pi}{2}\right]$ </td></tr><tr><td>二面角</td><td>设二面角 $\alpha-l-\beta$ 为 $\theta$ ,平面 $\alpha,\beta$ 的法向量分别为 $n_1,n_2$ ,则 $|\cos\theta|=|\cos\langle n_1,n_2\rangle|=\frac{|n_1\cdot n_2|}{|n_1||n_2|}$ </td><td> $[0,\pi]$ </td></tr></table>

# 2. 距离求解:

先确定平面的法向量，再求点与平面内一点的连线形成的斜线段在平面的法向量上的射影长．如图，设 $n = (a, b, c)$ 是平面 $\alpha$ 的一个法向量， $P_0(x_0, y_0, z_0)$ 为 $\alpha$ 外一点， $P(x, y, z)$ 是平面 $\alpha$ 内的任意一点，则点 $P_0$ 到平面 $\alpha$ 的距离

$$
d = \frac {| \overrightarrow {P P _ {0}} \cdot \boldsymbol {n} |}{| \boldsymbol {n} |} = \frac {| a (x _ {0} - x) + b (y _ {0} - y) + c (z _ {0} - z) |}{\sqrt {a ^ {2} + b ^ {2} + c ^ {2}}}.
$$

线面距离、面面距离都可以转化为点到平面的距离，因此，只要掌握点到平面距离的求法，就可解决其他的距离问题.

# 典例精讲 掌握要点·学以致用

![](images/textbook3/73aca65ff71858eff02eb663a67db37a7e9741f3c1dc4f3689ce7e7b1488424d.jpg)

# 题型 一 平面法向量的求解、应用

# 例题1 ★

已知 $\triangle ABC$ 的三个顶点的坐标分别为 $A(2,1,0)$ ， $B(0,2,3)$ ， $C(1,1,3)$ ，试求出平面 $ABC$ 的一个法向量.

# 变式1 ★

（1）若 $\vec{n}=(2,-3,1)$ 是平面 $\alpha$ 的一个法向量，则下列向量中能作为平面 $\alpha$ 法向量的是（）

A. $(0, -3, 1)$

B. $(2,0,1)$

C. $(-2, -3, 1)$

D. $(-2,3,-1)$

（2）已知 $A(1,0,0), B(0,1,0), C(0,0,1)$ ，则平面 $ABC$ 的一个单位法向量是（ ）

A. $\left(\frac{\sqrt{3}}{3}, \frac{\sqrt{3}}{3}, -\frac{\sqrt{3}}{3}\right)$

B. $\left(\frac{\sqrt{3}}{3}, -\frac{\sqrt{3}}{3}, \frac{\sqrt{3}}{3}\right)$

C. $\left(-\frac{\sqrt{3}}{3}, \frac{\sqrt{3}}{3}, \frac{\sqrt{3}}{3}\right)$

D. $\left(-\frac{\sqrt{3}}{3}, -\frac{\sqrt{3}}{3}, -\frac{\sqrt{3}}{3}\right)$

（3）若直线 l 的方向向量为 $\vec{a} = (1,0,2)$ ，平面 $\alpha$ 的法向量为 $\vec{u} = (-2,0,-4)$ ，则()

A. $l \parallel \alpha$

B. $l \perp \alpha$

C. $l \subset \alpha$

D. $l$ 与 $\alpha$ 斜交

![](images/textbook3/20407178da99c882f1e2ea55fb6d6fe1e110768895a34c053bbea0a1cc8a602d.jpg)

# 题型二 空间角度求解

# 例题2 ★★

若直线 $l$ 的方向向量是 $\vec{a} = (1,2,2)$ 、平面 $\alpha$ 的法向量是 $\vec{n} = (-1,3,0)$ ，试求直线 $l$ 与平面 $\alpha$ 所成角的余弦值.

# 变式2 ★★

已知平面 $\alpha$ 内有三点 $A(1,0,0)$ , $B(0,2,0)$ , $C(0,0,3)$ ，平面 $\alpha$ 外有一点 $P(2,2,2)$ ，试求直线 PA 与平面 $\alpha$ 所成的角的正弦值.

# 例题3 ★★

如图所示，长方体 $ABCD - A_1B_1C_1D_1$ 中，已知 $AB = 4,AD = 3,AA_{1} = 2,E$ 、 $F$ ，分别是线段 $AB$ 、 $BC$ 上的点，且 $BE = BF = 1$

（1）求直线 $EC_{1}$ 与 $FD_{1}$ 所成角的余弦值；  
(2) 求二面角 $C - DE - C_{1}$ 的正切值.

![](images/textbook3/26be6608cab021703f7c4c323cea508cfe6dc7b285d6951591f00c0763fc24b3.jpg)

<details>
<summary>text_image</summary>

D₁
A₁
B₁
C₁
D
C
A
E
B
F
</details>

# 变式3 ★★★

已知正方形 ABCD 和矩形 ACEF 所在的平面互相垂直， $AB = \sqrt{2}$ ，AF = 1，M 是线段 EF 的中点

(1) 求证: $AM //$ 平面 $BDE$  
(2) 求 AM 与平面 BCE 夹角的余弦值  
(3) 求二面角 A - DF - B 的大小  
(4) 试在线段 AC 上确定一点 P, 使得 PF 与 BC 所成的角是 $60^{\circ}$

![](images/textbook3/d6a1bd76aa14562ff14fb1e363c61c8d7c8d5efaed8fe7323cf4dc0a7ac29813.jpg)

<details>
<summary>text_image</summary>

E
M
F
C
B
D
N
A
</details>

![](images/textbook3/dc813aaa926f85bd66e44a35d3b8233fe27f92bd4738c485e926b507a9ac3a85.jpg)

# 题型三 空间距离求解

# 例题4 ★★

已知点 $P(-1,0,2)$ 是平行四边形 ABCD 所在平面外一点，如果 $\overrightarrow{AB}=(2,-1,-4)$ ， $\overrightarrow{AD}=(4,2,0)$

(1) 求平面 ABCD 的法向量;  
(2) 若 $A(2,1,0)$ ，求 P 到平面 ABCD 的距离 d.

# 变式4 ★★

如图所示，已知 $ABCD$ 是边长为4的正方形， $E$ 、 $F$ 分别是 $AD$ 、 $AB$ 的中点， $CG$ 垂直于

ABCD 所在平面，且 CG = 2 .

(1) 求点 B 到平面 EFG 的距离;  
(2) 求异面直线 $CD$ 、 $GF$ 的距离

![](images/textbook3/71598191660a9078b03a8a1686ac7cbb327824213159a0d8fd30dc2fa2be5d0c.jpg)

<details>
<summary>text_image</summary>

z
G
C
D
E
A
F
B
y
x
</details>

![](images/textbook3/668cd96974d15de428b9f992e93277c87ef706848c8537d14968010cb288eedf.jpg)

# 题型 四 立体几何和向量法综合

# 例题5 ★★★

如图，在以 A, B, C, D, E, F 为顶点的五面体中，平面 ABEF 为正方形，AF=2FD， $\angle AFD=90^{\circ}$ ，且二面角 D-AF-E 与二面角 C-BE-F 都是 $60^{\circ}$ .

（1）证明：平面 $ABEF \perp$ 平面 EFDC;  
(2) 求二面角 E-BC-A 的余弦值.

![](images/textbook3/d3b3d28cc853aee9cfff8537b2b3f7517dc51bd1eece47c4748223bf2390c30b.jpg)

<details>
<summary>text_image</summary>

C
D
F
E
A
B
</details>

# 变式5 ★★★

如图，在直棱柱 $ABC - A_{1}B_{1}C_{1}$ 中， $D$ ， $E$ 分别是 $AB$ ， $BB_{1}$ 的中点， $AA_{1} = AC = CB = \frac{\sqrt{2}}{2} AB$ .

（1）证明： $BC_{1}$ // 平面 $A_{1}CD;$  
(2) 求二面角 $D-A_{1}C-E$ 的正弦值.

![](images/textbook3/4b8e57e940034ff6937dc4e84a43d884a48a9de294768876a1749fc3adf67d5b.jpg)

<details>
<summary>text_image</summary>

A₁
B₁
C₁
E
A
D
B
C
</details>

# 课后巩固 勤看笔记·独立完成

1. 若直线 $l_{1}$ 的方向向量与 $l_{2}$ 的方向向量的夹角是 $150^{\circ}$ , 则 $l_{1}$ 与 $l_{2}$ 这两条异面直线所成的角等于（）

A. $30^{\circ}$

B. $150^{\circ}$

C. $30^{\circ}$ 或 $150^{\circ}$

D. 以上均错

2. 在正三棱柱 $ABC - A_{1}B_{1}C_{1}$ 中，若 $AB = \sqrt{2} BB_{1}$ ，则 $AB_{1}$ 与 $C_{1}B$ 所成角的大小为（）

A. $60^{\circ}$

B. $90^{\circ}$

C. $105^{\circ}$

D. $75^{\circ}$

3. 已知三棱锥 $P - ABC$ 中， $PA \perp$ 面 $ABC, AB \perp AC, PA = AC = \frac{1}{2} AB, N$ 为 $AB$ 上一点，

$AB = 4AN, M, S$ 分别为 $PB, BC$ 的中点.

(1) 证明: $CM \perp SN$  
(2) 求 SN 与平面 CMN 所成角的大小.

![](images/textbook3/6800283fea1df94842a1095bdbd2327b7bf47c8837f6f72040a96bc1513a2e85.jpg)

<details>
<summary>text_image</summary>

P
M
A
C
N
S
B
</details>

4. 已知长方体 $ABCD - A_{1}B_{1}C_{1}D_{1}, AB = 2, AA_{1} = 1$ ，直线 BD 与平面 $AA_{1}B_{1}B$ 所成的角为 $30^{\circ}$ ，AE 垂直

BD于E，F为 $A_{1}B_{1}$ 的中点.

（1）求异面直线 AE 与 BF 所成角的余弦；  
(2) 求平面 BDF 与平面 $AA_{1}B$ 所成锐二面角的余弦.

![](images/textbook3/e6bf37fa38090ac3e79ce639a72fe87a31daa08cd05f0cbd297a72393590f261.jpg)

<details>
<summary>text_image</summary>

D₁
A₁
C₁
B₁
D
C
A
B
</details>

5. 如图，已知四棱锥 $P - ABCD$ ，底面 $ABCD$ 为菱形， $PA \perp$ 平面 $ABCD, \angle ABC = 60^{\circ}, E, F$ ，分别是 $BC, PC$ 的中点.

![](images/textbook3/cd099c3ab611cc7e10ffe580b579c6ce67b332878aa0145b18618a8294aab3e2.jpg)

<details>
<summary>text_image</summary>

P
F
A
B
E
C
D
</details>

（1）证明： $AE\perp PD$  
（2）若 $H$ 为 $PD$ 上的动点， $EH$ 与平面 $PAD$ 所成最大角的正切值为 $\frac{\sqrt{6}}{2}$ ，求二面角 $E - AF - C$ 的余弦值.

6. 如图所示，直二面角 $D - AB - E$ 中，四边形ABCD是边长为2的正方形， $AE = EB,F$ 为CE上的点，且 $BF \perp$ 平面ACE：

(1) 求证: $AE \perp$ 平面 $BCE$  
(2) 求二面角 B - AC - E 的余弦值的大小  
(3) 求点 D 到平面 ACE 的距离

![](images/textbook3/f925dbc2638713195564359a309ccd7670f00a76032b6feca98ba260d429f2f6.jpg)

<details>
<summary>text_image</summary>

D
C
F
A
B
E
</details>

# 第3讲

# 直线的方程

# 思维导航 把握体系·心明所学

![](images/textbook3/430dce12229091bcf3bc2df8db4fbecfb36bdc1920c4bf9dc702320437c3501e.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["斜交垂直"] --> B["位置关系"]
  C["平行重合"] --> B
  D["相交"] --> B
  E["倾斜角与斜率"] --> F["直线系方程"]
  G["斜截式\n点斜式\n两点式\n截距式\n一般式"] --> H["方程的形式"]
  I["点到点的距离\n点到直线的距离\n两平行直线之间的距离"] --> J["距离"]
  K["点关于直线对称\n直线关于直线对称"] --> L["对称问题"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook3/c5a11ba09fe3269952b2b5bc629fd4d65f6926dbbaf340c70bde4b7b9357f3c7.jpg)

# 知识点一 斜率和倾斜角

1. 倾斜角与斜率的概念

<table><tr><td></td><td>定义</td><td>表示或记法</td></tr><tr><td>倾斜角</td><td>对于一条与x轴相交的直线,把x轴所在的直线绕着交点按____方向旋转到和直线重合时所转的____记为α,那么α就叫做直线的倾斜角;当直线l与x轴平行或重合时,我们规定它的倾斜角为0°</td><td> $\alpha$ </td></tr><tr><td>斜率</td><td>直线l的倾斜角 $\alpha (\alpha \neq 90^{\circ})$ 的____</td><td> $k = \tan\alpha$ </td></tr></table>

过两点的直线的斜率公式：经过两点 $P_{1}(x_{1},y_{1}), P_{2}(x_{2},y_{2})(x_{1}\neq x_{2})$ 的直线的斜率为

2. 倾斜角与斜率的对应关系

<table><tr><td>图示</td><td><img src="images/textbook3/ada8ef1b446458e13da63434930aea9463e07b48f25f1576507a1c2295f50460.jpg"/></td><td><img src="images/textbook3/fe8af9f2cf68bceba89f297e55b2d1746ddc78fa21d1de077ac5ec9a296fa28d.jpg"/></td><td><img src="images/textbook3/b1da39c90367898aaeda0979c259760956cd7d85188c1cbed5763e27ce763166.jpg"/></td><td><img src="images/textbook3/51524f20fed75e479fbf7b31d026df17060c0893ff13e28ac97248ce451d5594.jpg"/></td></tr><tr><td>倾斜角(范围)</td><td> $\alpha = \_\_\_\_$ </td><td> $0^{\circ} < \alpha < 90^{\circ}$ </td><td> $\alpha = \_\_\_\_$ </td><td> $90^{\circ} < \alpha < 180^{\circ}$ </td></tr><tr><td>斜率(范围)</td><td>0</td><td>大于0</td><td>斜率不存在</td><td>小于0</td></tr></table>

![](images/textbook3/7722b01fb632caa82f1329bf4141a569c40a7a46f8b729d4453a8c66587e050e.jpg)

# 题型 一直线的倾斜角和斜率

# 例题1 ★

（1）已知直线 l 的倾斜角为 $15^{\circ}$ ，设直线 l 与 x 轴的交点为 A，若将直线 l 绕着 A 点逆时针旋转 $45^{\circ}$ 得到的直线 $l_{1}$ 的斜率为 \_\_\_\_；若将直线 l 绕着 A 点顺时针旋转 $45^{\circ}$ 得到的直线 $l_{2}$ 的斜率为 \_\_\_\_。  
（2）已知坐标平面内有三个点 $A(-1,1), B(1,1), C(2, \sqrt{3} + 1)$ ，则直线 $AB$ 的斜率为\_\_\_\_，倾斜角为\_\_\_\_；直线 $BC$ 的斜率为\_\_\_\_，倾斜角为\_\_\_\_；直线 $AC$ 的斜率为\_\_\_\_，倾斜角为\_\_\_\_．若点 $D$ 为 $\triangle ABC$ 的边 $AB$ 上一动点，则直线 $CD$ 的斜率 $k$ 的取值范围是\_\_\_\_.  
（3）已知两点 $A(-4,3), B(3,2)$ ，过点 $P(0,-1)$ 的直线 $l$ 与线段 $AB$ 有公共点，则直线 $l$ 的斜率取值范围是 \_\_\_\_，其倾斜角的取值范围是 \_\_\_\_

# 变式1 ★

（1）经过点 $M(-2,m)$ 、 $N(m,4)$ 的直线的斜率等于1，则 $m$ 的值为（ ）

A. 1

B. 4

C. 1 或 3

D. 1 或 4

（2）经过两点 $A(4, 2y + 1)$ ， $B(2, -3)$ 的直线的倾斜角为 $\frac{3\pi}{4}$ ，则 $y =$ （ ）

A. -1

B. -3

C. 0

D. 2

（3）已知 $A(0, -4)$ , $B(2, -2)$ 两点，直线 $l$ 过点 $C(1, 1)$ 且与线段 $AB$ 相交，直线 $l$ 的斜率 $k$ 的取值范围是 \_\_\_\_.  
（4）已知过点 $P(-\sqrt{3},1)$ 和 $Q(0,b)$ 的直线的倾斜角 $\alpha$ 满足 $30^{\circ} \leq \alpha \leq 150^{\circ}$ ，则 $b$ 的取值范围是 \_\_\_\_.

![](images/textbook3/5ecfd0cd529bc86c75a4d278893f1cffe3afb44a0ed133e36900dc60d514aa73.jpg)

# 知识点二 直线方程的五种形式

<table><tr><td>名称</td><td>已知条件</td><td>示意图</td><td>方程</td><td>使用范围</td></tr><tr><td>点斜式</td><td>点 $P(x_0, y_0)$ 和斜率k</td><td><img src="images/textbook3/2ba0e65fcc6eaa2dd7c759f5591fc2c7b187266745f9eaf47521cf982c65f4bc.jpg"/></td><td>____</td><td>斜率存在</td></tr><tr><td>斜截式</td><td>斜率k和在y轴上的截距b</td><td><img src="images/textbook3/43edb3eae5f88e9faf4d5638dceaae524d616e030bbdaf0ac96362a86124d7ed.jpg"/></td><td>____</td><td>存在斜率</td></tr><tr><td>两点式</td><td> $P_1(x_1, y_1), P_2(x_2, y_2)$ ,其中 $x_1 \neq x_2, y_1 \neq y_2$ </td><td><img src="images/textbook3/56c5359312bf57a0b6e82de32b16dae648d00d37b34c296cccf8b7f262111b6d.jpg"/></td><td> $\frac{y - y_1}{y_2 - y_1} = \frac{x - x_1}{x_2 - x_1}$ </td><td>斜率存在且不为0</td></tr><tr><td>截距式</td><td>在x,y轴上的截距分别为a,b且ab≠0</td><td></td><td>____</td><td>斜率存在且不为0,不过原点</td></tr></table>

一般式：关于 $x, y$ 的二元一次方程 \_\_\_\_ (其中 $A, B$ ) 叫做直线的一般式方程.

当 $B \neq 0$ 时，\_\_\_\_是斜率，\_\_\_\_是 y 轴上的截距.

# 典例精讲 掌握要点·学以致用

![](images/textbook3/36d372c0c00cb334c3ad950630ba9d400cc2bc4762fde82e3eb7792ebb6f7061.jpg)

# 题型 二 求直线方程

# 例题2 ★

三角形的三个顶点为 $A(-5,0), B(3,-3), C(0,2)$ ，是否存在过点 $C$ 的直线，使得直线 $CD$ 平分 $\Delta ABC$ 的面积？若存在求它的方程；若不存在，说明理由.

# 变式2 ★

过两直线 $l_{1}: x-3y+4=0$ 和 $l_{2}: 2x+y+5=0$ 的交点和原点的直线方程为（）

A. $19x - 9y = 0$

B. $9x + 19y = 0$

C. $19x - 3y = 0$

D. $3x+19y=0$

# 例题3 ★★

已知点 $A(-3, -1)$ ， $B(1, 5)$ ，直线 $l$ 过线段 $AB$ 的中点，且在 $x$ 轴上的截距是它在 $y$ 轴上的截距的2倍，求直线 $l$ 的方程.

# 变式3 ★★

直线 l 过点 $P(4,-1)$ ，若直线在两坐标轴上的截距相等，求直线 l 的方程.

![](images/textbook3/a977dc5b97e1d372e60eb403012bdea846c67f646a73f4d759e96fafa1040f88.jpg)

# 知识点三 直线平行垂直的判定

1. ①若直线 $l_{1}$ 和 $l_{2}$ 有斜截式方程 $l_{1}: y = k_{1}x + b_{1}, l_{2}: y = k_{2}x + b_{2}$ ，则

直线 $l_{1} // l_{2} \Leftrightarrow$ \_\_\_\_ 且 \_\_\_\_

直线 $l_{1} \perp l_{2} \Leftrightarrow$ \_\_\_\_

②若 $l_{1}$ 和 $l_{2}$ 都没有斜率，则 $l_{1}$ 与 $l_{2}$ \_\_\_\_.

若 $l_{1}$ 和 $l_{2}$ 中有一条没有斜率而另一条斜率为0，则\_\_\_\_.

2. 两直线方程为一般式时的判定：设 $l_{1}: A_{1}x + B_{1}y + C_{1} = 0, l_{2}: A_{2}x + B_{2}y + C_{2} = 0$

① $l_{1} // l_{2} \Rightarrow A_{1}B_{2} - A_{2}B_{1} = 0$

$$
A _ {1} B _ {2} - A _ {2} B _ {1} = 0 \Rightarrow \underline {{\quad}}
$$

② $l_{1}\perp l_{2}\Leftrightarrow$ \_\_\_\_

3. 若直线 $l: Ax + By + C = 0$ ，则：

（1）所有与 l 平行的直线方程可设为：\_\_\_\_；  
（2）所有与 l 垂直的直线方程可设为：\_\_\_\_。

# 典例精讲 掌握要点·学以致用

![](images/textbook3/e88f0c90950e6bbfc492dd9fca176b3e0acf39c81aae1106f4b1d22de99683e7.jpg)

# 题型三 直线平行、垂直的判定

# 例题4 ★

（1）如果直线 $ax+2y+2=0$ 与直线 3x-y-2=0 平行，则系数 a = （）

A. -3

B. -6

C. $-\frac{3}{2}$

D. $\frac{2}{3}$

（2）若直线 $l_{1}$ : $2x+(m+1)y+4=0$ 与直线 $l_{2}$ : $mx+3y-2=0$ 平行，则 m= \_\_\_\_.

（3）若直线 $l_{1}$ : $(m+2)x+(1-m)y-3=0$ 与 $l_{2}$ : $(m-1)x+(2m+3)y+2=0$ 垂直，则 m= \_\_\_\_.

# 变式4 ★★

（1）直线 $2x + y + m = 0$ 和 $x + 2y + n = 0$ 的位置关系是（ ）

A. 平行

B. 垂直

C. 相交但不垂直

D. 不确定

(2) 过点 $(1,0)$ 且与直线 x-2y-2=0 平行的直线方程是（）

A. $x + 2y - 1 = 0$

B. $x - 2y - 1 = 0$

C. $2x + y - 2 = 0$

D. $x - 2y + 1 = 0$

（3）已知两直线 $l_{1}$ ： $mx + y - 2 = 0$ 和 $l_{2}$ ： $(m + 2)x - 3y + 4 = 0$ 与两坐标轴围成的四边形有外接圆，那么 m = \_\_\_\_.

（4）三条直线 $x + y + 1 = 0$ ， $2x - y + 8 = 0$ 和 $ax + 3y - 5 = 0$ 只有两个不同的交点，则 $a = \underline{\quad}$

![](images/textbook3/1b4faa901860e799daadf27b44f7478d69356e7febbc37abbf73a3c00a6d87d5.jpg)

# 知识点四 平面内的距离

1. 两点间的距离：平面上两点 $P_{1}(x_{1}, y_{1})$ 和 $P_{2}(x_{2}, y_{2})$ 间的距离为 $d =$ \_\_\_\_  
2. 点到直线的距离：点 $P(x_0, y_0)$ 到直线 $l: Ax + By + C = 0$ 的距离 $d =$ \_\_\_\_

![](images/textbook3/0d0eac94906cf1def74efbfd7a2ec26be52ea72a7c245eee5ffb78fcc33ab498.jpg)

![](images/textbook3/477a46fde23830a8758ac61a65e8a6a4964f62479f6361bae99800adcdfffe6f.jpg)

3. 两平行线间的距离: 若直线 $l_{1}: Ax + By + C_{1} = 0$ 和 $l_{2}: Ax + By + C_{2} = 0$ 平行, 则这两条平行直线间的距离 $d =$ \_\_\_\_ (注意要将一般式中的 $x, y$ 系数化成相同)

# 典例精讲 掌握要点·学以致用

![](images/textbook3/bb2a320af89c94a59d50f62b3eb389b4a68be79180d7523af30a97ae889e0b23.jpg)

# 题型 四 平面内的距离求解

![](images/textbook3/a2de10d228a65bd09665b361f351a67fb912160cb2e022e4b839354a6a76a7f9.jpg)

# 例题5 ★★

过点(1,2),且与原点距离最大的直线方程为（）

A. $x+2y-5=0$

B. $2x + y - 4 = 0$

C. $x+3y-7=0$

D. $3x + y - 5 = 0$

![](images/textbook3/72cb6202febb8f5f0cb1b1ef673cbdd2e3c0a2dc1ed9e8f21e6ee4dbbd6cb130.jpg)

# 变式5 ★★

已知点 $M(a,b)$ 在直线 $3x + 4y = 10$ 上，则 $\sqrt{a^2 + b^2}$ 的最小值为（）

A. 2

B. 3

C. $\frac{15}{4}$

D. 5

![](images/textbook3/980433655313e26ed14d7f233f23f267c455ce5328ed241f21ee1589610f520f.jpg)

# 例题6 ★★

直线 $3x + y - 3 = 0$ 与 $6x + my + 1 = 0$ 平行，则它们之间的距离为（）

A. 4

B. $\frac{2}{13}\sqrt{13}$

C. $\frac{5}{26}\sqrt{13}$

D. $\frac{7}{20}\sqrt{10}$

![](images/textbook3/7ded773d16b7004b60c9019bca1e395d90412e4ef744a0e0de26e1fcc9c4ef75.jpg)

# 变式6 ★★

已知 P, Q 分别为直线 $3x + 4y - 12 = 0$ 与 $6x + 8y + 6 = 0$ 上任一点, 则 $|PQ|$ 的最小值为（）

A. $\frac{9}{5}$

B. $\frac{18}{5}$

C. 3

D. 6

![](images/textbook3/a04601f5ee6c123948bd32bcd2429f3b24355f3978b39deccab5dba80552570c.jpg)

# 知识点五 对称问题

1. 中点公式：两点 $P_{1}(x_{1}, y_{1})$ ， $P_{2}(x_{2}, y_{2})$ ，则线段 $P_{1}P_{2}$ 的中点坐标为 \_\_\_\_.  
2. 点关于点对称；利用对称中心恰是这两点为端点的线段的\_\_\_\_。

例：设 $P(x_0,y_0)$ ，对称中心为 $M(a,b)$ ，则 $P$ 关于 $M$ 的对称点为 $P(2a - x_0,2b - y_0)$

3. 点关于直线成轴对称：利用对称轴即为两对称点连线的“垂直平分线”.

例：设点 $P(x_0,y_0)$ 关于直线 $Ax + By + C = 0(A^2 +B^2\neq 0)$ 的对称点为 $Q(x,y)$ ，则有

$$
\left\{ \begin{array}{l} \frac {y - y _ {0}}{x - x _ {0}} \cdot \left(- \frac {A}{B}\right) = - 1, \\ A \cdot \frac {x + x _ {0}}{2} + B \cdot \frac {y + y _ {0}}{2} + C = 0 \end{array} \quad \text {可求出} x, y. \right.
$$

# 4. 直线关于直线对称:

求直线 $l_{1}:A_{1}x+B_{1}y+C_{1}=0$ 关于直线 $l_{2}:A_{2}x+B_{2}y+C_{2}=0$ 对称的直线l方程

（1）若 $l_{1} / / l_{2}$ ，即 $A_{1}B_{2} - A_{2}B_{1} = 0$ ，则先将两直线化成 $Ax + By + C_{1} = 0$ 和 $Ax + By + C_{2} = 0$ ，那么所求的对称直线为 $Ax + By + (2C_{2} - C_{1}) = 0$  
（2）若 $l_{1}$ 与 $l_{2}$ 相交，那么先求出交点 $M$ ，然后在 $l_{1}$ 上任取一点 $N$ （不同于 $M$ ），求出 $N$ 关于直线 $l_{2}$ 的对称点 $N'$ ，然后由 $M$ 和 $N'$ 两点求出直线 $l$

# 典例精讲 掌握要点·学以致用

![](images/textbook3/9cd9b66fff5b79334ebdeae778ab744095a8eb35a280ad5c2094f9a0a2966ccf.jpg)

# 题型 五 直线相关的对称问题

# 例题7 ★★

（1）已知点 $A(x,5)$ 关于点 $(1,y)$ 的对称点为 $(-2, - 3)$ ，则点 $P(x,y)$ 到原点的距离是（

A. 2

B. 4

C. 5

D. $\sqrt{17}$

（2）在平面直角坐标系中，点(0,2)与点(4,0)关于直线 $l$ 对称，则直线 $l$ 的方程为（ ）

A. $x+2y-4=0$

B. $x - 2y = 0$

C. $2x - y - 3 = 0$

D. $2x - y + 3 = 0$

(3) 直线 $2x + 3y - 6 = 0$ 关于点 $(1, -1)$ 对称的直线方程是（）

A. $3x - 2y - 6 = 0$

B. $2x + 3y + 7 = 0$

C. 3x-2y-12=0

D. $2x + 3y + 8 = 0$

（4）已知直线 $l: x + 2y - 2 = 0$ ，则直线 $l_1: y = x - 2$ 关于直线 $l$ 对称的直线 $l_2$ 的方程为 \_\_\_\_.

# 变式7 ★★★

已知两点 A（2，3）、B（4，1），直线 l： $x+2y-2=0$ ，在直线 l 上求一点 P.

(1) 使 $|PA|+|PB|$ 最小;  
(2) 使 $\left|\left|PA\right|-\left|PB\right|\right|$ 最大.

![](images/textbook3/94cb636107f8a211adaded0dfdc96eef5917ccabe6fbb082fb7ae90afa121027.jpg)

# 题型 六 直线过定点问题

# 例题8 ★★

设直线方程为 $(2m+1)x+(3m-2)y-18m+5=0$ ，求证：直线过定点，并求出定点坐标.

# 变式8 ★★★

(1) 方程 $(a-1)x-y+2a+1=0(a\in R)$ 所表示的直线（）

A. 恒过定点 $(-2,3)$

B. 恒过定点(2,3)

C. 恒过点 $(-2, 3)$ 和点 $(2, 3)$

D. 都是平行直线

（2）若 $m, n$ 满足 $m + 2n - 1 = 0$ ，则直线 $mx + 3y + n = 0$ 过定点（）

A. $\left(\frac{1}{2},\frac{1}{6}\right)$

B. $(\frac{1}{2}, - \frac{1}{6})$

C. $(\frac{1}{6}, - \frac{1}{2})$

D. $\left(-\frac{1}{6},\frac{1}{2}\right)$

（3）若直线 $l_{1}$ ： $y = k(x - 4)$ 与直线 $l_{2}$ 关于点(2,1)对称，则直线 $l_{2}$ 恒过定点（

A. $(0, 4)$

B. $(0, 2)$

C. $(-2,4)$

D. $(4, -2)$

# 课后巩固 勤看笔记·独立完成

1. 若方程 $(2m^{2} + m - 3)x + (m^{2} - m)y - 4m + 1 = 0$ 表示一条直线，则实数 $m$ 满足（）

A. $m \neq 0$

B. $m \neq -\frac{3}{2}$

C. $m \neq 1$

D. $m \neq 1, m \neq -\frac{3}{2}, m \neq 0$

2. 已知点 $A(1,2), B(3,1)$ ，则线段 $AB$ 的垂直平分线的方程是（ ）

A. $4x+2y=5$

B. $4x - 2y = 5$

C. $x+2y=5$

D. x-2y=5

3. 已知点 $P(x, y)$ 在直线 $2x + y + 5 = 0$ 上, 则 $x^{2} + y^{2}$ 的最小值为 ( )

A. $\sqrt{5}$

B. $2\sqrt{5}$

C. 5

D. $2\sqrt{10}$

4. 已知直线 $l$ 过点 $P(3, -2)$ 且在两坐标轴上的截距相等，则直线 $l$ 的方程为 \_\_\_\_.

5. 已知两平行直线分别经过点(1,0)和(0,5)，当两直线之间的距离为 5 时，求两直线方程 \_\_\_\_.

6. 两条互相平行的直线分别过点 $A(6,2), B(-3,-1)$ ，并且各自绕着 $A$ 、 $B$ 点旋转，如果两直线间的距离为 $d$ ，则 $d$ 的取值范围是 \_\_\_\_.

7. 光线经过点 $A(-2,4)$ ，经直线 $2x - y - 7 = 0$ 反射，若反射光线通过点 $B(5,8)$ ，则入射光线所在直线的方程为 \_\_\_\_；反射光线所在直线的方程是 \_\_\_\_.

8. 求直线 $x - y - 2 = 0$ 关于直线 $l:3x - y + 3 = 0$ 对称的直线方程.

# 第4讲

# 圆的方程

# 思维导航 把握体系·心明所学

![](images/textbook3/b6f010ebb6a16eed0f03874724b42185ebe5b769852ed6506167ae424ad4fdb2.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["圆的一般方程"] --> B["圆的标准方程"]
  A --> C["圆的定义"]
  A --> D["直线和圆的位置关系"]
  
  B --> E["点和圆的位置关系"]
  C --> F["圆与圆的位置关系"]
  D --> G["圆的方程"]
  
  E --> H["点在圆内 (x-a)^2+(y-b)^2<r^2, (a,b)为圆心, r为半径\n点在圆上 (x-a)^2+(y-b)^2=r^2, (a,b)为圆心, r为半径\n点在圆外 (x-a)^2+(y-b)^2>r^2, (a,b)为圆心, r为半径"]
  
  F --> H
  
  G --> I["四条公切线\nd>R+r\n三条公切线\nd=R+r\n两条公切线\nR-r<d<R+r\n一条公切线\nd= | R-r|\n无公切线\nd< | R-r|\n同心圆 d=0"]
  
  H --> J["外离"]
  J --> K["外切"]
  K --> L["相交"]
  L --> M["内切"]
  M --> N["内含"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook3/ea456f381298a98df98a1bc0cf4e31beb15788163da46354054de3711001a641.jpg)

# 知识点一 圆的方程

1. 圆的标准方程: 圆心为 $(a, b)$ , 半径为 $r$ 的圆的标准方程为 \_\_\_\_.  
2. 圆的一般方程为: \_\_\_\_.

将其配方整理得： $(x + \frac{D}{2})^2 +(y + \frac{E}{2})^2 = \frac{D^2 + E^2 - 4F}{4}$

(1) 当 $D^{2} + E^{2} - 4F > 0$ 时，其表示一个 \_\_\_\_ ，圆心为 \_\_\_\_ ，半径为 \_\_\_\_ ；  
(2) 当 $D^{2} + E^{2} - 4F = 0$ 时，其表示一个 \_\_\_\_ ，坐标为 \_\_\_\_ ；  
(3) 当 $D^{2} + E^{2} - 4F < 0$ 时，不表示任何图形  
(4)形如 $Ax^{2} + Bxy + Cy^{2} + Dx + Ey + F = 0$ 的方程表示圆的条件 $\Rightarrow \left\{ \begin{array}{l} A = C \neq 0 \\ B = 0 \\ D^{2} + E^{2} - 4AF > 0 \end{array} \right.$

# 典例精讲 掌握要点·学以致用

![](images/textbook3/12062ea04e9e7e82a02c1282acd6e5ca54a686f0e45a64324a8d2e7929e67371.jpg)

# 题型 一 圆的基本概念

# 例题1 ★

(1) 方程 $x^{2} + y^{2} + x + y - m = 0$ 表示一个圆, 则 $m$ 的取值范围是 ( )

A. $m > -\frac{1}{2}$

B. $m < -\frac{1}{2}$

C. $m \leqslant -\frac{1}{2}$

D. $m \geqslant -\frac{1}{2}$

# 变式1 ★★

已知方程 $x^{2}+y^{2}-2(m+3)x+2(1-4m^{2})y+16m^{4}+9=0$ 表示一个圆.

（1）求实数 m 的取值范围；  
(2) 求该圆半径 r 的取值范围.

# 例题2 ★★

（1）若直线 $3x+y+a=0$ 过圆 $x^{2}+y^{2}+2x-4y=0$ 的圆心, 则 a 的值为（）

A.-1

B. 1

C. 3

D. -3

(2) 圆 $(x-3)^{2}+(y+4)^{2}=1$ 关于直线 x-2=0 对称的圆方程为 \_\_\_\_

# 变式2 ★★

（1）圆 $x^{2}+y^{2}-2x+2y+1=0$ 的圆心到直线 $x-y+1=0$ 的距离是 \_\_\_\_

（2）已知圆 C: $x^{2}+y^{2}+2x+ay-3=0$ (a 为实数) 上任意一点关于直线 l: $x-y+2=0$ 的对称点都在圆 C 上，则 a= \_\_\_\_.

![](images/textbook3/76405b15ad32e774777ebf7e075ad60ebbbc5c2a55e539f8ebc3c80ff577756f.jpg)

# 题型二 圆的方程求解

# 例题3 ★★

（1）求过点 A（1，-1），B（-1，1）且圆心在直线 $x + y - 2 = 0$ 上的圆的方程.  
(2) $\Delta ABC$ 的三个顶点坐标分别为 $A(-1,5)$ , $B(-2,-2)$ , $C(5,5)$ ，求其外接圆的方程.  
（3）求经过 $A(4,2)$ , $B(-1,3)$ 两点，且在两坐标轴上的四个截距之和是 2 的圆的方程.

# 变式3 ★★

圆 C 过点 $A(6,0)$ , $B(1,5)$ ，且圆心在直线 l:2x-7y+8=0 上.

(1) 求圆 C 的方程;  
(2) P 为圆 C 上的任意一点, 定点 $Q(8,0)$ , 求线段 PQ 中点 M 的轨迹方程.

![](images/textbook3/8fd179f2a4a3750f7eaeaa75c93bcce6fb9535f01c9a6e4ee701f5ce88f0e2b2.jpg)

# 知识点二 点圆位置关系

# 1. 由圆的标准方程判断点与圆的位置关系

设点 P 到圆心的距离为 d，圆的半径为 r，点 P 在圆外 $\Leftrightarrow$ \_\_\_\_；

点 P 在圆上 $\Leftrightarrow$ \_\_\_\_； 点 P 在圆内 $\Leftrightarrow$ \_\_\_\_.

# 2. 由圆的一般方程判断点与圆的位置关系

已知点 $M(x_0, y_0)$ 和圆的方程 $x^2 + y^2 + Dx + Ey + F = 0 (D^2 + E^2 - 4F > 0)$ . 则其位置关系如下表：

<table><tr><td>位置关系</td><td>代数关系</td></tr><tr><td>点M在圆外</td><td> $x_{0}^{2} + y_{0}^{2} + Dx_{0} + Ey_{0} + F$ ____0</td></tr><tr><td>点M在圆上</td><td> $x_{0}^{2} + y_{0}^{2} + Dx_{0} + Ey_{0} + F$ ____0</td></tr><tr><td>点M在圆内</td><td> $x_{0}^{2} + y_{0}^{2} + Dx_{0} + Ey_{0} + F$ ____0</td></tr></table>

# 典例精讲 掌握要点·学以致用

![](images/textbook3/8ed0ec935782dd29765ff42348a6ff09fd0675248a4a0122758d5d451e33efca.jpg)

# 题型 三点圆位置关系判定

# 例题4 ★

已知两点 $P_{1}(4,9)$ 和 $P_{2}(6,3)$ .

(1) 求以 $P_{1}$ 、 $P_{2}$ 为直径的圆的方程.  
（2）试判断点 $M(6,9)$ ， $N(3,3)$ ， $Q(5,3)$ 是在圆上、圆内、还是在圆外？

# 变式4 ★

（1）点 $(5\sqrt{a}+1,\sqrt{a})$ 在圆 $(x-1)^{2}+y^{2}=26$ 的内部，则a的取值范围是\_\_\_\_.

（2）已知圆 C 的标准方程为 $(x-5)^{2}+(y-6)^{2}=a^{2}(a>0)$ ，若点 $P(3,3)$ 与 $Q(5,3)$ 有一点在圆内，另一点在圆外，则 a 的取值范围是 \_\_\_\_.

![](images/textbook3/5ceedca975b32e0125c95016749f936604201e91f3c3daf2c9958da7c18526eb.jpg)

# 知识点三 直线与圆位置关系

# 1、直线与圆的位置关系

设直线 $l: Ax + By + C = 0$ 与圆 $C: (x - a)^2 + (y - b)^2 = r^2$ ，则圆心 $(a, b)$ 到直线 $l$ 的距离 $d = \frac{|Aa + Bb + C|}{\sqrt{A^2 + B^2}}$ .

(1) $0 \leq d < r \Leftrightarrow$ 直线与圆 \_\_\_\_ ;  
(2) $d = r \Leftrightarrow$ 直线与圆 \_\_\_\_ ;  
(3) $d > r \Leftrightarrow$ 直线与圆 \_\_\_\_.

# 2、切线问题

（1）圆 $(x - a)^2 +(y - b)^2 = r^2$ 上一点 $P(x_0,y_0)$ 处的切线方程为 $(x - a)(x_0 - a) + (y - b)(y_0 - b) = r^2$  
(2) 圆 $x^{2} + y^{2} + Dx + Ey + F = 0$ 上一点 $P(x_{0},y_{0})$ 处的切线方程 $x_0x + y_0y + D\cdot \frac{x + x_0}{2} +E\cdot \frac{y + y_0}{2} +F = 0$

# 3、弦长问题

直线 l 与圆 C 交于 A, B 两点，圆心 C 到直线 l 的距离为 d，则圆的半径 r，d 与弦长 AB 的一半构成直角三角形的三边，即 \_\_\_\_，故求出 $\frac{AB}{2}$ 后再求 AB.

# 典例精讲 掌握要点·学以致用

![](images/textbook3/a10f66029b126fed6fcb3436da4ac329ea6381b6aca1c9bcf33ece6d09ec2d13.jpg)

# 题型 四 直线与圆位置关系判定

# 例题5 ★★

当 $a(a > 0)$ 分别取何值时，直线 $x + y - 2a + 1 = 0$ 与圆 $x^{2} + y^{2} - 2ax + 2y + a^{2} - a + 1 = 0$ 相切、相交、相离.

# 变式5 ★★

若直线 $ax + by = 1$ 与圆 $C: x^2 + y^2 = 1$ 相交，则点 $P(a, b)$ 与圆 $C$ 的位置关系是（）

A. $P$ 在圆内

B. $P$ 在圆外

C. $P$ 在圆上

D. 不确定

![](images/textbook3/d7eea23e92fbd59c24a796b8862635262dac3d356db4f7e8158f017c2f5b1f80.jpg)

# 题型五 切线问题

![](images/textbook3/6f2eaa464badd9714ac074c062bbbbe5bbd5286459dc0329b3f89e02a5770bbf.jpg)

# 问题6 ★★★

已知圆 $O: x^{2} + y^{2} = 13$ ，求：

(1) 过点 $P(-3,-2)$ 的圆的切线方程;

(2) 过点 $Q(5, -1)$ 的圆切线方程

![](images/textbook3/f115cd7887f718affa31ce788ce53bf623b5da32fdecef7104e1424ad11943f2.jpg)

# 变式6 ★★★

（1）过点 $M(3,2)$ 作圆 $O: x^{2} + y^{2} + 4x - 2y + 4 = 0$ 的切线方程是 \_\_\_\_.

（2）经过点 A（-2，-4）且与直线 $l: x + 3y = 26$ 相切于点 B（8，6）的圆的方程是 \_\_\_\_.

![](images/textbook3/1ac3067986285c1a9517f0ab14406d147ab0fe20036b84835a871c661d73314f.jpg)

# 题型六弦长求解

![](images/textbook3/031d8963761d35d85ff5837ece3f785376885a833563c0a68f0b947228dca0ce.jpg)

# 例题7 ★★

（1）求圆心为 $(2, -1)$ 且截直线 $y = x - 1$ 所得弦长为 $2\sqrt{2}$ 的圆方程

（2）已知圆的半径为 $\sqrt{10}$ ，圆心在直线y=2x上，圆被直线y=x截得的弦长为 $4\sqrt{2}$ ，求圆的方程.

# 变式7 ★★

（1）求直线 $l:3x + y - 6 = 0$ 被圆 $C:x^{2} + y^{2} - 2y - 4 = 0$ 截得的弦长

(2) 经过原点的直线被圆 $x^{2}+y^{2}-6x-2y-15=0$ 所截得的弦长为 $4\sqrt{5}$ ，求该直线的方程.

# 例题8 ★★★

圆 $x^{2} + y^{2} + 2x + 4y - 3 = 0$ 上到直线 $l: x + y + 1 = 0$ 的距离为 $\sqrt{2}$ 的点有（）

A. 1 个

B. 2 个

C. 3 个

D. 4 个

# 变式8 ★★★

能够使得圆 $x^{2}+y^{2}-2x+4y+1=0$ 上恰有两个点到直线 $2x+y+c=0$ 距离等于 1 的 c 的值.

![](images/textbook3/3df8fcb7caf4c20e1622ef08eea26863f989067bd8b5093ab0af5dd0f03b9bf5.jpg)

# 知识点四 圆与圆位置关系

圆与圆的位置关系：外离、外切、相交、内切和内含：

(1) 两圆的公共点的个数由方程组的解来确定.  
（2）依据圆心距 $d = C_{1}C_{2}$ 与两圆半径和或差的绝对值的大小来确定，具体列表如下：

<table><tr><td>位置关系</td><td>外离</td><td>外切</td><td>相交</td><td>内切</td><td>内含</td></tr><tr><td>图形表示</td><td><img src="images/textbook3/4f9f352a253f381cfd1e05b03cbd39b09e94770e36d92cae2d09106bc962ad3a.jpg"/></td><td><img src="images/textbook3/016d23d760f7e61fb15bd531316cf4e70f2fbeba0e524ed06aeb1be4e0d7a2e0.jpg"/></td><td><img src="images/textbook3/58e3646a07285b91300fab4e9ab2e7676c8e0d0122378ce63deeff702d640042.jpg"/></td><td><img src="images/textbook3/2c67d0a0d05ef29d97bca6b08532c6852b72b76c0eb96794093d0836c0186138.jpg"/></td><td><img src="images/textbook3/a3c9177ec793fc1a47826d52b40fc20ff38b392945067feac94fb7736f9e7097.jpg"/></td></tr><tr><td>几何特征</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>代数特征</td><td></td><td></td><td></td><td></td><td></td></tr></table>

# 典例精讲 掌握要点·学以致用

![](images/textbook3/8c712e3f30acacff26c1da893d087c6d18ff3e29d77a7bbce62a60be2d9bb7ad.jpg)

# 题型 七 圆与圆位置关系判定

# 例题9 ★

圆 $O_{1}$ ： $x^{2} + y^{2} - 2x = 0$ 和圆 $O_{2}$ ： $x^{2} + y^{2} - 4y = 0$ 的位置关系为

# 变式9 ★★

已知圆 $C_{1}$ : $x^{2}+y^{2}-2mx+4y+m^{2}-5=0$ ，圆 $C_{2}$ : $x^{2}+y^{2}+2x-2my+m^{2}-3=0$ ，当 m=\_\_\_\_ 时，两圆外切；当 m=\_\_\_\_ 时两圆内含.

# 例题10 ★★★

已知圆 $x^{2}+y^{2}=10$ 和圆 $(x-1)^{2}+(y-3)^{2}=20$ 相交于 A, B 两点，则直线 AB 的方程为 \_\_\_\_.

# 变式10 ★★★

已知圆 $C_{1}$ : $x^{2}+y^{2}-10x-10y=0$ 和圆 $C_{2}$ : $x^{2}+y^{2}+6x+2y-40=0$ 相交于 A、B 两点，求公共弦 AB 的长.

# 例题11 ★★★

求过两圆 $x^{2}+y^{2}-x-y-2=0$ 与 $x^{2}+y^{2}+4x-4y-8=0$ 的交点和点(3,1)的圆的方程.

# 变式11 ★★★

经过两圆 $x^{2}+y^{2}+6x-4=0$ 和 $x^{2}+y^{2}+6y-28=0$ 的交点，且圆心在直线 x-y-4=0 上的圆的方程.

# 课后巩固 勤看笔记·独立完成

1. 已知点 $P(3,2)$ 和圆的方程 $(x - 2)^{2} + (y - 3)^{2} = 4$ ，则它们的位置关系为（）

A. 在圆心

B. 在圆上

C. 在圆内

D. 在圆外

2. 以两点 $A(-3, -1)$ 和 $B(5,5)$ 为直径端点的圆的方程是（）

A. $(x - 1)^{2} + (y - 2)^{2} = 10$

B. $(x - 1)^2 + (y - 2)^2 = 100$

C. $(x - 1)^2 + (y - 2)^2 = 5$

D. $(x - 1)^2 + (y - 2)^2 = 25$

3.函数 $y = \sqrt{9 - x^2}$ 的图象是（）

A. 一条射线

B. 一个圆

C. 两条射线

D. 半圆弧

4. 若 $x^{2}+y^{2}+(\lambda-1)x+2\lambda y+\lambda=0$ 表示圆，则 $\lambda$ 的取值范围是 \_\_\_\_.

5. 如果直线 $l$ 将圆 $x^{2} + y^{2} - 2x - 4y = 0$ 平分，且不通过第四象限，那么 $l$ 的斜率的取值范围是（）

A. $[0,\frac{1}{2}]$

B. [0,1]

C. [0,2]

D. $\left[\frac{1}{2},1\right]$

6. 设 $\triangle ABC$ 的顶点坐标 $A(0, a), B(\sqrt{3a}, 0), C(\sqrt{3a}, 0)$ , 其中 $a > 0$ , 圆 $M$ 为 $\triangle ABC$ 的外接圆.

(1) 求圆 M 的方程;  
(2) 当 a 变化时, 圆 M 是否过某一定点? 请说明理由.

# 第5讲

# 直线和圆的综合

# 思维导航 把握体系·心明所学

![](images/textbook3/723e2545095972d69bbcc6f1c372676f72df4640dc3f10686433e9cb784b9374.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["直线和圆的综合"] --> B["几何意义"]
  A --> C["综合问题"]
  B --> D["距离型最值"]
  B --> E["斜率型最值"]
  B --> F["其他问题"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook3/82c40157ae6b500915841e823df7dc6ebf83e8a8287f8717bc802fde51067421.jpg)

# 题型一 数形结合问题

# 例题1 ★★

已知圆 $C: x^{2} + y^{2} - 4x - 14y + 45 = 0$ 及点 $P(-2,3)$ ，若 M 为圆 C 上任意一点，则 $|MP|$ 的最大值为 \_\_\_\_，最小值为 \_\_\_\_。

# 变式1 ★★

(1)已知圆 $C: x^{2} + y^{2} - 4x - 14y + 45 = 0$ 和直线 $l: x + y + 2 = 0$ ，若 $M$ 为圆 $C$ 上任意一点，则点 $M$ 到直线 $l$ 的最大距离为 \_\_\_\_，最小距离为 \_\_\_\_。若 $N$ 为圆上一点，则 $|MN|$ 的最小值为 \_\_\_\_。

（2）已知两点 $A(-2,0)$ , $B(0,2)$ ，点 C 是圆 $x^{2}+y^{2}-2x=0$ 上任意一点，则 $\triangle ABC$ 的面积最小值为 \_\_\_\_.

（3）若圆 $(x-3)^{2}+(y-\sqrt{3})^{2}=24$ 上至少有三个不同的点到直线 $l:ax+by=0$ 的距离为 $\sqrt{6}$ ，则直线l的倾斜角的取值范围是（）

A. $\left[\frac{\pi}{12}, \frac{\pi}{4}\right]$

B. $\left[\frac{\pi}{12}, \frac{5\pi}{12}\right]$

C. $[0, \frac{\pi}{12}] \cup [\frac{11\pi}{12}, \pi)$

D. $[0, \frac{5\pi}{12} ] \cup [\frac{11\pi}{12}, \pi)$

（4）已知圆 $C:(x-1)^{2}+(y-1)^{2}=1$ ，一束光线从点(5,2)出发经 x 轴反射后到达圆 C, 则该光线行走的最小距离是 \_\_\_\_.

# 例题2 ★★

已知实数 $x$ 、 $y$ 满足方程 $x^{2} + y^{2} - 4x + 1 = 0$ 求

(1) $\frac{y}{x}$ 的最大值和最小值;  
(2) y-x 的最小值;  
(3) $x^{2}+y^{2}$ 的最大值和最小值.

# 变式2 ★★★

（1）已知 $A(-2,0)$ ， $B(2,0)$ ，点 $P$ 在圆 $(x - 3)^2 + (y - 4)^2 = 4$ 上运动，则 $\left|PA\right|^2 + \left|PB\right|^2$ 的最小值是 \_\_\_\_.  
（2）若 $x - 2y + 2 = 0$ ，则函数 $u = x^{2} + y^{2} - 2x + 4y$ 的最小值是

（3）设点 $P(x,y)$ 是圆 $x^{2} + y^{2} = 1$ 是任一点，则 $u = \frac{y - 2}{x + 1}$ 的取值范围是

(4) 若集合 $M = \left\{ (x, y) \middle| \begin{cases} x = 3 \cos \theta \\ y = 3 \sin \theta \end{cases}, 0 < \theta < \pi \right\}$ ，集合 $N = \{(x, y) | x - y + b = 0\}$ ，且 $M \cap N \neq \emptyset$ ，则 $b$ 的取值范围是 \_\_\_\_.

(5) 已知 $P$ 是直线 $3x + 4y + 8 = 0$ 上的动点, $PA$ 、 $PB$ 是圆 $C: x^2 + y^2 - 2x - 2y + 1 = 0$ 的两条切线, $A, B$ 是切点, 那么四边形 $PACB$ 面积的最小值为 , 此时 $P$ 点的坐标为 .

![](images/textbook3/1f3ec8b9965d3d4d7c4731ca2a924b216fd292df54dbd276a139b5d929d7c5cf.jpg)

# 题型二 综合问题

# 例题3 ★★★

已知圆 $C_{1}:(x-2)^{2}+y^{2}=4$ ， $C_{2}:(x-2-5\cos\theta)^{2}+(y-5\sin\theta)^{2}=1$ ，过圆 $C_{2}$ 上一点 P 作圆 $C_{1}$ 的两条切线，切点分别是 E、F，则 $\overrightarrow{PE}\cdot\overrightarrow{PF}$ 的最小值是（）

A. 6

B. 5

C. 4

D. 3

# 变式3 ★★★

已知点 $Q(0,5)$ ，若P、R分别是 $\odot O: x^{2} + y^{2} = 4$ 和直线 $y = \frac{3}{4}x$ 上的动点，则 $\left|\overrightarrow{QP} + \overrightarrow{QR}\right|$ 的最小值为\_\_\_\_.

# 例题4 ★★★

如图，圆 $C: x^{2} - (1 + a)x + y^{2} - ay + a = 0$ .

（1）若圆 C 与 x 轴相切，求圆 C 的方程；  
（2）已知a>1，圆C与x轴相交于两点M，N（点M在点N的左侧）。过点M任作一条直线与圆 $O: x^{2} + y^{2} = 4$ 相交于两点A，B。问：是否存在实数a，使得 $\angle ANM = \angle BNM$ ？若存在，求出实数a的值，若不存在，请说明理由。

![](images/textbook3/d5c80327d89d48317a67c938c209e80e3b4a34d3b31b2e21e9a5a26148afd6c3.jpg)

<details>
<summary>text_image</summary>

y
A
C
O
M
N
x
B
</details>

# 变式4 ★★★

已知定圆 $C: x^{2} + (y - 3)^{2} = 4$ ，定直线 $m: x + 3y + 6 = 0$ ，过 $A(-1,0)$ 的一条动直线 $l$ 与直线， $m$ 相交于 $N$ ，与圆 $C$ 相交于 $P$ 、 $Q$ 两点， $M$ 是 $PQ$ 中点.

(1) 当 l 与 m 垂直时, 求证: l 过圆心 C;  
(2) 当 $|PQ|=2\sqrt{3}$ 时, 求直线 l 的方程;  
（3）设 $t=\overrightarrow{AM}\cdot\overrightarrow{AN}$ ，试问t是否为定值,若为定值,请求出t的值;若不为定值,请说明理由.

# 课后巩固 勤看笔记·独立完成

1. 方程 $\sqrt{4 - x^2} = k(x - 2) + 3$ 有两个不等实根，则 $k$ 的取值范围为（）

A. $\left(\frac{5}{12},\frac{3}{4}\right]$

B. $\left[\frac{3}{4},+\infty\right)$

C. $\left(-\infty,\frac{5}{12}\right]$

D. $\left(\frac{5}{12},\frac{3}{4}\right)$

2. 已知点 $A(8, -6)$ 与圆 $C: x^2 + y^2 = 25$ , $P$ 是圆 $C$ 上任意一点, 则 $|AP|$ 的最小值是 \_\_\_\_.  
3. 一束光线从点 $A(-1,1)$ 出发经 $x$ 轴反射到圆 $(x - 2)^{2} + (y - 3)^{2} = 1$ 上的最短路程为 \_\_\_\_.  
4. 已知 $P$ 是直线 $3x + 4y + 8 = 0$ 上的动点， $PA$ 、 $PB$ 是圆 $x^{2} + y^{2} - 2x - 2y + 1 = 0$ 的两条切线，  
A、B 是切点，C 是圆心，求四边形 PACB 面积的最小值.

![](images/textbook3/781d72631810ebe5c004cafb5fd74c68b69b9cbf7f5bf16c814b3d16a451e504.jpg)

<details>
<summary>text_image</summary>

y
2 A
C(1,1)
1
-3 P O 1B 2 x
-1
-2
</details>

5. 规定：在桌面上，用母球击打目标球，使目标球运动，球的位置是指球心的位置，我们说球 $A$ 是指该球的球心点 $A$ 。两球碰撞后，目标球在两球的球心所确定的直线上运动，目标球的运动方向是指目标球被母球击打时，母球球心所指向目标球球心的方向。所有的球都简化为平面上半径为1的圆，且母球与目标球有公共点时，目标球就开始运动，在桌面上建立平面直角坐标系，解决下列问题：

![](images/textbook3/0f8da48ad5a409bbaf38a972e78e583c620b2360cc74a57efae2d27addcc6510.jpg)

（1）如图，设母球 A 的位置为 $(0,0)$ ，目标球 B 的位置为 $(4,0)$ ，要使目标球 B 向 C(8,-4) 处运动，求母球 A 球心运动的直线方程；  
（2）如图，若母球 A 的位置为 $(0, -2)$ ，目标球 B 的位置为 $(4, 0)$ ，能否让母球 A 击打目标 B 球后，使目标 B 球向 $(8, -4)$ 处运动？  
（3）若 $A$ 的位置为 $(0, a)$ 时，使得母球 $A$ 击打目标球 $B$ 时，目标球 $B(4\sqrt{2}, 0)$ 运动方向可以碰到目标球 $C(7\sqrt{2}, -5\sqrt{2})$ ，求 $a$ 的最小值（只需要写出结果即可）

# 思维导航 把握体系·心明所学

![](images/textbook3/2eaffe9391999f0d88a820c9db24fb263edf8f122f3b6e2870acbc05b38e315f.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  Root["等差数列"] --> A["定义"]
  Root --> B["通项公式"]
  Root --> C["前n项和"]
  Root --> D["前n项和性质"]
  
  A --> E["如果一个数列从第2项起，每一项与它的前一项的差等于同一个常数，那么这个数列就叫做等差数列，这个常数叫做等差数列的公差，公差通常用字母d表示"]
  B --> F["若等差数列{an}的首项是a1，公差是d，则其通项公式为 a_i = a_i + (n-1)d(m, n∈N)"]
  C --> G["通项公式的推广：a_i = a_i + (n-m)d(m, n∈N)"]
  G --> H["S = (n(a_i + a_i)/2 = na_i + (n(n-1))/2 d(其中 n∈N, a_i 为首项, d为公差, a_i 为第 n项)"]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook3/24f48f23c82eb7fee88273f3bf389ade6ede752164e06e6de52961b45e37a59b.jpg)

# 知识点一 等差数列及其性质

# 1. 等差数列的定义:

如果一个数列从第2项起，每一项与它的前一项的差等于同一个常数，那么这个数列就叫做等差数列，这个常数叫做等差数列的公差，公差通常用字母 $d$ 表示.

数学语言表达式： $a_{n+1}-a_{n}=d$ （ $n\in N^{*}$ ，d为常数），或 $a_{n}-a_{n-1}=d$ （ $n\geq2$ ，d为常数）。

# 2. 等差数列的通项公式与前 $n$ 项和公式:

（1）若等差数列 $\{a_{n}\}$ 的首项是 $a_1$ ，公差是 $d$ ，则其通项公式为 $a_{n} = a_{1} + (n - 1)d$ ：

通项公式的推广： $a_{n} = a_{m} + (n - m)d(m,n\in N^{*}).$

数列 $\left\{a_{n}\right\}$ 是等差数列 $\Leftrightarrow a_{n}=An+B$ （A,B为常数）.

(2) 等差数列的前 n 项和公式

$S_{n} = \frac{n(a_{1} + a_{n})}{2} = na_{1} + \frac{n(n - 1)}{2} d$ （其中 $n\in N^{*}$ ， $a_1$ 为首项， $d$ 为公差， $a_{n}$ 为第 $n$ 项）.数列 $\{a_n\}$ 是等差数列 $\Leftrightarrow S_n = An^2 +Bn$ （ $A,B$ 为常数）.

# 3. 等差数列及前 $n$ 项和的性质:

（1）若 $\{a_{n}\}$ 为等差数列，且 $m + n = p + q$ ，则 $a_{m} + a_{n} = a_{p} + a_{q}\left(m,n,p,q\in N^{*}\right)$  
（2）若 $a, A, b$ 成等差数列，则 $A$ 叫做 $a, b$ 的等差中项，且 $A = \frac{a + b}{2}$ .  
（3）若 $\{a_{n}\}$ 是等差数列，公差为 $d$ ，则 $a_{k}, a_{k+m}, a_{k+2m}, \ldots (k, m \in N^{*})$ 是公差为 $md$ 的等差数列.  
（4）数列 $S_{m}, S_{2m} - S_{m}, S_{3m} - S_{2m}, \ldots$ 也是等差数列，且公差为 $m^{2}d$ 。  
(5) $S_{2n - 1} = (2n - 1)a_n$ .

（6）数列 $\{\frac{S_n}{n}\}$ 是以 $a_1$ 为首项的等差数列，公差为 $\frac{d}{2}$ .  
（7）若数列 $\{a_{n}\}$ 和数列 $\{b_{n}\}$ 都为等差数列，其前 $n$ 项和分别为 $S_{n}$ 和 $T_{n}$ ，则 $\frac{a_n}{b_n} = \frac{S_{2n-1}}{T_{2n-1}}$ .

# 4. 等差数列的前 $n$ 项和的最值:

在等差数列 $\left\{a_{n}\right\}$ 中， $a_{1}>0,d>0$ ，则 $S_{n}$ 存在最大值；若 $a_{1}<0,d>0$ ，则 $S_{n}$ 存在最小值.

# 典例精讲 掌握要点·学以致用

![](images/textbook3/037400e99282a5a50ac77f74137b2ff8d4208fc58d7565289d31c8fa7b6e2256.jpg)

# 题型一 通项公式及前 $n$ 项和的运算

# 例题1 ★

（1）在等差数列 $\{a_{n}\}$ 中，已知 $a_{5}=10,\quad a_{12}=31$ ，则 $S_{20}=$ \_\_\_\_.

（2）设 $S_{n}$ 为等差数列 $\{a_{n}\}$ 的前 $n$ 项和， $S_{8} = 4a_{3}, a_{7} = -2$ ，则 $a_{9} = (\quad)$

A. -6

B. -4

C. -2

D. 2

（3）设数列 $\{a_{n}\}$ ， $\{b_{n}\}$ 都是等差数列，且 $a_{1} = 25, b_{1} = 75, a_{2} + b_{2} = 100$ ，则 $a_{37} + b_{37}$ 等于（

A. 0

B. 37

C. 100

D. -37

# 变式1 ★★

已知等差数列 $\{a_{n}\}$ 的公差 $d > 0$ 。设 $\{a_{n}\}$ 的前 $n$ 项和为 $S_{n}$ ， $a_{1} = 1, S_{2} \cdot S_{3} = 36$ 。

(1) 求 d 及 $S_{n}$ ;  
（2）求 $m, k (m, k \in N^{*})$ 的值，使得 $a_{m} + a_{m+1} + a_{m+2} + \ldots + a_{m+k} = 65$ .

![](images/textbook3/1ea62d57a72b06086545e5ab9e04e4c0775245a5dd67c2422ff3389a23ac1530.jpg)

# 题型二 等差数列的性质

![](images/textbook3/3af7ce98545bcac8ad7ba1159cbc8bfe71f6e6761a748d3a80fb09f86075fc79.jpg)

# 例题2 ★★

（1）已知等差数列 $\{a_{n}\}$ 中， $a_{7}+a_{9}=16,a_{4}=1$ ，则 $a_{12}=$ \_\_\_\_.  
（2）已知等差数列 $\{a_{n}\}$ 中， $a_{3}+a_{4}+a_{5}+a_{6}+a_{7}=450$ ，则 $S_{9}=$ \_\_\_\_.  
（3）已知等差数列 $\{a_{n}\}$ ，且 $a_{2}+a_{6}+a_{10}+a_{14}=56$ ，则 $a_{8}=$ \_\_\_\_.  
（4）已知等差数列 $\{a_{n}\}$ 的前n项和为 $S_{n}$ ，且 $S_{5}=10$ 、 $S_{20}=100$ ，则 $S_{25}=$ \_\_\_\_.  
（5）若一个等差数列前 5 项的和为 25，最后 5 项的和为 135，且所有项的和为 256, 则它的项数为 \_\_\_\_.

![](images/textbook3/f4b88ae5a5de48626939cce3afffd4e508f624daa979327b06fe839e48cf8876.jpg)

# 变式2 ★★

（1）已知等差数列 $\{a_{n}\}$ 中， $a_{1}+3a_{8}+a_{15}=120$ ，则 $2a_{9}-a_{10}=$ \_\_\_\_.  
（2）若一个等差数列前 3 项的和为 34，最后 3 项的和为 146，且所有项的和为 390，则这个数列的项数为（）

A. 13

B. 12

C. 11

D. 10

（3）已知等差数列 $\{a_{n}\}$ 中， $a_{1}+a_{k}=10,a_{2}+a_{5}+a_{8}+a_{k-2}=20$ ，则k=\_\_\_\_.  
（4）已知等差数列的前 n 项和为 $S_{n}$ ，且 $S_{10}=10, S_{20}=30$ ，则 $S_{30}=$ \_\_\_\_ .

# 例题3 ★★

（1）数列 $\{a_{n}\}$ 和 $\{b_{n}\}$ 都是等差数列，它们的前n项和分别是 $S_{n}$ 和 $T_{n}$ ，如果 $\frac{S_{n}}{T_{n}}=\frac{3n+2}{2n-1}$ ，那么 $\frac{a_{6}}{b_{6}}=$ \_\_\_\_ .  
（2）已知两个等差数列 $\{a_{n}\}$ ， $\{b_{n}\}$ ，它们的前n项和分别是 $S_{n}, T_{n}$ ，若 $\frac{a_{n}}{b_{n}}=\frac{2n+3}{3n-1}$ ，则 $\frac{S_{9}}{T_{9}}=$ \_\_\_\_.  
(3)已知等差数列共有10项,其中奇数项之和15,偶数项之和为30,则其公差是\_\_\_\_.

# 变式3 ★★

（1）两等差数列 $\{a_{n}\},\{b_{n}\}$ ，前 $n$ 项和分别为 $S_{n}$ 、 $T_{n}$ ，且 $\frac{S_n}{T_n} = \frac{7n + 2}{n + 3}$ ，则 $\frac{a_2 + a_{20}}{b_7 + b_{15}} =$ \_\_\_\_.  
（2）一个等差数列共有奇数项，其奇数项的和为72，其偶数项的和为64．则这个数列的项数为\_\_\_\_.  
(3) 在等差数列 $\{a_{n}\}$ 中， $S_{n}=m, S_{m}=n$ ，其中 $m \neq n, m, n \in R^{+}$ ，则 $S_{m+n}=$ \_\_\_\_ .

![](images/textbook3/86595d8ad74da8295311df0c97c64a056e87337e4e139dfd7f5d74821e5b9ff6.jpg)

# 题型三 等差数列判定与证明

![](images/textbook3/5bc5614fa9c95029747ea2ff563fdc5300502f520f158b8a8010cdb0c290aa58.jpg)

# 例题4 ★★★

若数列 $\{a_{n}\}$ 的前n项和为 $S_{n}$ ，且满足 $a_{n}+2S_{n}S_{n-1}=0(n\geq2),a_{1}=\frac{1}{2}$ .

（1）求证： $\left\{\frac{1}{S_{n}}\right\}$ 成等差数列；  
(2) 求数列 $\{a_{n}\}$ 的通项公式.

![](images/textbook3/8088cdc979b072989fb7280fbb5773efee65763c7bce4a3eb99b206a06d1d3f4.jpg)

# 变式4 ★★★

已知公差大于零的等差数列 $\{a_{n}\}$ 的前n项和为 $S_{n}$ ，且满足 $a_{3}\cdot a_{4}=117,a_{2}+a_{5}=22$ .

（1）求数列 $\{a_{n}\}$ 的通项公式；  
（2）若数列 $\{b_n\}$ 满足 $b_{n} = \frac{S_{n}}{n + c}$ ，是否存在非零实数 $c$ 使得 $\{b_n\}$ 为等差数列？若存在，求出 $c$ 的值；若不存在，请说明理由.

![](images/textbook3/0af9d3cbd6f01737e526691a2b97d09b19f0392c7d9662b85710c0818cfbab9b.jpg)

# 题型 四 等差数列前 $n$ 项和的性质

# 例题5 ★★

等差数列 $\{a_{n}\}$ 的前n项和为 $S_{n}$ ，已知 $a_{5}+a_{7}=4,a_{6}+a_{8}=-2$ ，则 $S_{n}$ 的最大值是\_\_\_\_。

# 变式5 ★★

设数列 $\{a_{n}\}$ 是公差d<0的等差数列， $S_{n}$ 为前n项和，若 $S_{6}=5a_{1}+10d$ ，则 $S_{n}$ 取最大值时，n的值为（）

A. 5

B. 6

C. 5 或 6

D. 11

# 例题6 ★★

等差数列 $\{a_{n}\}$ 中，已知 $a_5 > 0, a_4 + a_7 < 0, \{a_n\}$ 的前 $n$ 项和为 $S_{n}$ ，则

（1）当 $S_{n}$ 取最大值时， $n$ 为何值？  
(2) 使 $S_{n}>0$ 的最大正整数 n 为何值?

# 变式6 ★★

（1）等差数列的 $\{a_{n}\}$ 首项 $a_{1}>0$ ，设其前n项和为 $S_{n}$ ，且 $S_{5}=S_{12}$ ，则当 $S_{n}$ 最大时， $n=$ \_\_\_\_.  
（2）若 $\{a_{n}\}$ 是等差数列，首项 $a_{1}<0,\quad a_{2015}+a_{2016}>0,a_{2015}a_{2016}<0$ ，则使前n项和 $S_{n}<0$ 成立最大正整数n是\_\_\_\_.

1. ★记 $S_{n}$ 为等差数列 $\{a_{n}\}$ 的前 $n$ 项和，若 $\frac{S_3}{3} -\frac{S_2}{2} = 1$ ，则其公差 $d =$ （

A. $\frac{1}{2}$

B. 2

C. 3

D. 4

2. ★★已知等差数列 $\{a_{n}\}$ ，且 $3\left(a_{3}+a_{5}\right)+2\left(a_{7}+a_{10}+a_{13}\right)=48$ ，则数列 $\{a_{n}\}$ 的前13项之和为（）

A. 24

B. 39

C. 104

D. 52

3. ★★设 $S_{n}$ 是等差数列 $\{a_{n}\}$ 的前 $n$ 项和，公差 $d \neq 0$ ，若 $S_{11} = 132, a_{3} + a_{k} = 24$ ，则正整数 $k$ 的值为（）

A. 9

B. 10

C. 11

D. 12

4. ★已知数列 $\{a_{n}\}$ 满足 $a_{n+1}=a_{n}-\frac{5}{7}$ ，且 $a_{1}=5$ ，设 $\{a_{n}\}$ 的前n项和为 $S_{n}$ ，则使得 $S_{n}$ 取得最大值的序号n的值为（）

A. 7

B. 8

C. 7 或 8

D. 8 或 9

5. ★★设 $S_{n}$ 为等差数列 $\{a_{n}\}$ 的前 $n$ 项和， $(n + 1)S_{n} < nS_{n + 1}(n \in N^{*})$ 。若 $\frac{a_8}{a_7} < -1$ ，则（）

A. $S_{n}$ 的最大值是 $S_{8}$

B. $S_{n}$ 的最小值是 $S_{8}$

C. $S_{n}$ 的最大值是 $S_{7}$

D. $S_{n}$ 的最小值是 $S_{7}$

6. $\star$ 等差数列 $\{a_{n}\}, \{b_{n}\}$ 的前 $n$ 项和分别为 $S_{n}, T_{n}$ , 若 $\frac{S_{n}}{T_{n}} = \frac{2n}{3n + 1}$ , 则 $\frac{a_{n}}{b_{n}} = (\quad)$

A. $\frac{2}{3}$

B. $\frac{2n - 1}{3n - 1}$

C. $\frac{2n+1}{3n+1}$

D. $\frac{2n-1}{3n+4}$

7. ★★★已知 $\{a_{n}\}$ 为等差数列， $a_{n}=10-3n$ ，则 $\left|a_{1}\right|+\left|a_{2}\right|+\cdots+\left|a_{n}\right|=$ \_\_\_\_

8. ★★设等差数列 $\{a_{n}\}$ 的前n项和为 $S_{n}$ ，若 $a_{1}<0,S_{2015}=0$ .

（1）求 $S_{n}$ 的最小值及此时n的值；  
(2) 求 n 的取值集合，使 $a_{n} > S_{n}$ .

9. ★★已知等差数列的前三项依次为 $a$ ，4，3a，前 $n$ 项和为 $S_{n}$ ，且 $S_{k} = 110$ ：

(1) 求 a 及 k 的值;  
（2）设数列 $\{b_n\}$ 的通项 $b_{n} = \frac{S_{n}}{n}$ ，证明数列 $\{b_n\}$ 是等差数列，并求其前 $n$ 项和 $T_{n}$ .

# 7

# 思维导航 把握体系·心明所学

![](images/textbook3/65a351e2a31b639e3a924ebf23821095fcce0be1a0984daa363f791918a6d7fb.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["等比数列"] --> B["定义"]
  A --> C["通项公式"]
  A --> D["前n项和"]
  A --> E["前n项和的性质"]
  B --> F["如果一个数列从第2项起，每一项与它的前一项的比等于同一个非零常数，那么这个数列叫做等比数列，这个常数叫做等比数列的公比，公比通常用字母 q(q≠0)表示"]
  C --> G["若等比数列{an}的首项为a1，公比是q，则其通项公式为 a_n=a_1q^n-1"]
  C --> H["通项公式的推广：a_n=a_nq^{n-m}"]
  D --> I[")等比数列的前n项和公式：当q=1时，Sn=na1；当q≠1时，S_n=a_1(1-q^n)/1-q=a_1-a_nq/1-q"]
  E --> J[""]
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook3/25a50533785ed78ed1296dbcafc8b9e6a4fd0a9912b0e2c274a0d7d6f8c40bf1.jpg)

# 知识点一 等差数列及其性质

# 1. 等比数列的定义

如果一个数列从第2项起，每一项与它的前一项的比等于同一个非零常数，那么这个数列叫做等比数列，这个常数叫做等比数列的公比，公比通常用字母 $q$ （ $q \neq 0$ ）表示.

数学语言表达式: $\frac{a_{n}}{a_{n-1}} = q$ ( $n \geq 2$ , $q$ 为非零常数), 或 $\frac{a_{n+1}}{a_n} = q$ ( $n \in N^*$ , $q$ 为非零常数).

# 2. 等比数列的通项公式及前 $n$ 项和公式

（1）若等比数列 $\{a_{n}\}$ 的首项为 $a_1$ ，公比是 $q$ ，则其通项公式为 $a_{n} = a_{1}q^{n - 1}$

通项公式的推广： $a_{n} = a_{m}q^{n - m}$

(2)等比数列的前 $n$ 项和公式: 当 $q = 1$ 时, $S_{n} = na_{1}$ ; 当 $q \neq 1$ 时, $S_{n} = \frac{a_{1}(1 - q^{n})}{1 - q} = \frac{a_{1} - a_{n}q}{1 - q}$ .

# 3. 等比数列及前 $n$ 项和的性质

（1）若 $\{a_{n}\}$ 为等比数列，且 $k + l = m + n(k,l,m,n\in N^{*})$ ，则 $a_{k}\cdot a_{l} = a_{m}\cdot a_{n}$  
（2）如果 $a, G, b$ 成等比数列，那么 $G$ 叫做 $a$ 与 $b$ 的等比中项。即： $G$ 是 $a$ 与 $b$ 的等比中项 $\Leftrightarrow a, G, b$ 成等比数列 $\Leftrightarrow G^2 = ab$ .  
（3）相隔等距离的项组成的数列仍是等比数列，即 $a_{k}, a_{k+m}, a_{k+2m}, \ldots$ 仍是等比数列，公比为 $q^{m}$ .

(4) 当 $q \neq -1$ ，或 $q = -1$ 且 $n$ 为奇数时， $S_{n}, S_{2n} - S_{n}, S_{3n} - S_{2n}$ 仍成等比数列，其公比为 $q^{n}$ .

# 典例精讲 掌握要点·学以致用

![](images/textbook3/d057c2e12097416a7f8031116c67b860391122ff13ab4a0802158c3fe9f60da7.jpg)

# 题型一 通项公式及前 $n$ 项和的运算

# 例题1 ★

在等比数列 $\{a_{n}\}$ 中， $a_{2}-a_{1}=2$ ，且 $2a_{2}$ 为 $3a_{1}$ 和 $a_{3}$ 的等差中项，求数列 $\{a_{n}\}$ 的首项、公比及前n项和.

# 变式1 ★★

（1）设 $\{a_{n}\}$ 是由正数组成的等比数列， $S_{n}$ 为其前n项和，已知 $a_{2}\cdot a_{4}=1,S_{3}=7$ ，则 $S_{5}$ 等于（）

A. $\frac{15}{2}$

B. $\frac{31}{4}$

C. $\frac{33}{4}$

D. $\frac{17}{2}$

（2）公比为2的等比数列 $\{a_{n}\}$ 的各项都是正数，且 $a_3\cdot a_{11} = 16$ ，则 $\log_2a_{10} =$ （

A. 4

B. 5

C. 6

D. 7

（3）在等比数列 $\{a_{n}\}$ 中， $a_{2}+a_{5}=18,a_{3}+a_{6}=9,a_{n}=1$ ，则n=\_\_\_\_.

![](images/textbook3/0695f60bdc902cec136214dd4a76068f3c82d359e93414ebd4bfa1e9b0fb74fa.jpg)

# 题型二 等比数列性质运用

# 例题2 ★★

（1）等比数列 $\{a_{n}\}$ 中，若 $a_{2}\cdot a_{8}=36,a_{3}+a_{7}=15$ ，则公比q=\_\_\_\_.

（2）设 $\{a_{n}\}$ 是由正数组成的等比数列，公比q=2，且 $a_{1}\cdot a_{2}\cdot a_{3}\cdots a_{30}=2^{30}$ ，那么 $a_{3}\cdot a_{6}\cdot a_{9}\cdots a_{30}=(\quad)$

A. $2^{10}$

B. $2^{20}$

C. $2^{16}$

D. $2^{15}$

（3）设 $\{a_{n}\}$ 是等比数列，若 $a_{1}+a_{4}=2$ 、 $a_{2}+a_{5}=3$ ，则 $a_{3}+a_{6}=$ \_\_\_\_.

# 变式2 ★★

（1）已知 $x, y, z \in R$ ，若 $-1, x, y, z, -3$ 成等比数列，则 $xyz$ 的值为（ ）

A. -3

B. ±3

C. $-3\sqrt{3}$

D. $\pm3\sqrt{3}$

（2）已知各项均为正数的等比数列 $\{a_{n}\}$ 中， $a_{1}\cdot a_{2}\cdot a_{3}=5,a_{7}\cdot a_{8}\cdot a_{9}=10,$ ，则 $a_{4}\cdot a_{5}\cdot a_{6}$ 等于()

A. $5\sqrt{2}$

B. 7

C. 6

D. $4\sqrt{2}$

(3) 已知 $2^{a}=3,2^{b}=6,2^{c}=12$ ，则 a, b, c()

A. 成等差数列不成等比数列

B. 成等比数列不成等差数列

C. 成等差数列又成等比数列

D. 既不成等差数列又不成等比数列

# 例题3 ★★★

（1）等比数列 $\{a_{n}\}$ 中，已知对任意自然数n， $a_{1}+a_{2}+a_{3}+\cdots+a_{n}=2^{n}-1$ ，则 $a_{1}^{2}+a_{2}^{2}+a_{3}^{2}+\cdots+a_{n}^{2}$ 等于（）

A. $(2^{n} - 1)^{2}$

B. $\frac{1}{3} (2^n - 1)$

C. $4^{n} - 1$

D. $\frac{1}{3} (4^n - 1)$

（2）已知等比数列 $\{a_{n}\}$ 的前n项和 $S_{n}=t\cdot2^{n-1}+1$ ，则实数t的值为\_\_\_\_。

# 变式3 ★★

（1）在等比数列 $\{a_{n}\}$ 中， $a_1 = 2$ ，前 $n$ 项和为 $S_{n}$ ，若数列 $\{a_n + 1\}$ 也是等比数列，则 $S_{n}$ 等于（ ）

A. $2^{n + 1} - 2$

B. 3n

C. 2n

D. $3^{n} - 1$

（2）等比数列 $\{a_{n}\}$ 的首项 $a_{1}=-1$ ，前n项和为 $S_{n}$ ，若 $\frac{S_{10}}{S_{5}}=\frac{31}{32}$ ，则公比q=\_\_\_\_.

# 例题4 ★★

一个等比数列前 $n$ 项的和为48，前 $2n$ 项的和为60，则前 $3n$ 项的和为（）

A. 83

B. 108

C. 75

D. 63

# 变式4 ★★

$S_{n}$ 为等比数列 $\{a_n\}$ 的前 $n$ 项和，若 $\frac{S_6}{S_3} = 3,$ 则 $\frac{S_9}{S_6} =$ \_\_\_\_.

![](images/textbook3/c61f302e72f747c3bb3004c3863752bf2248b26300ee97886821ad8941c5a419.jpg)

# 题型三 等比数列证明

# 例题5 ★★★

已知数列 $\{a_{n}\}$ 的前 $n$ 项和为 $S_{n}$ ，数列 $\{b_{n}\}$ 中， $b_{1} = a_{1}, b_{n} = a_{n} - a_{n-1} (n \geq 2)$ ，且 $a_{n} + S_{n} = n$ 。

（1）设 $c_{n} = a_{n} - 1$ ，求证： $\{c_n\}$ 是等比数列；  
(2) 求数列 $\{b_{n}\}$ 的通项公式.

# 变式5 ★★★

成等差数列的三个正数的和等于15，并且这三个数分别加上2，5，13后成为等比数列 $\{b_n\}$ 中的 $b_{3}, b_{4}, b_{5}$ .

（1）求数列 $\{b_n\}$ 的通项公式；（2）数列 $\{b_n\}$ 的前 $n$ 项和为 $S_{n}$ ，求证：数列 $\left\{S_{n} + \frac{5}{4}\right\}$ 是等比数列.

# 课后巩固 勤看笔记·独立完成

1. ★在等比数列 $\{a_{n}\}$ 中， $a_{n}>0$ ，且 $a_{1}\cdot a_{10}=27,\log_{3}a_{2}+\log_{3}a_{9}=$ （）

A. 9

B. 6

C. 3

D. 2

2. ★记等比数列 $\{a_{n}\}$ 的前n项积为 $\coprod_{n}$ ，若 $a_{4}\cdot a_{5}=2$ ，则 $\coprod_{8}=(\quad)$

A. 256

B. 81

C. 16

D. 1

3. ★在正项等比数列 $\{a_{n}\}$ 中， $a_{n+1}<a_{n},a_{2}\cdot a_{8}=6,a_{4}+a_{6}=5$ ，则 $\frac{a_{5}}{a_{7}}$ （）

A. $\frac{5}{6}$

B. $\frac{6}{5}$

C. $\frac{2}{3}$

D. $\frac{3}{2}$

4. ★★已知等比数列 $\{a_{n}\}$ 的前 n 项和为 $S_{n}, a_{4} - a_{1} = 78, S_{3} = 39$ ，设 $b_{n} = \log_{3} a_{n}$ ，那么数列 $\{b_{n}\}$ 的前 10 项和为（）

A. $\log_371$

B. $\frac{69}{2}$

C. 50

D. 55

5. ★★数列 $\{a_{n}\}$ 满足 $\log_3 a_n + 1 = \log_3 a_{n+1} (n \in N^*)$ ， $a_2 + a_4 + a_6 = 9$ ，则 $\log_{\frac{1}{3}} (a_5 + a_7 + a_9) = (\quad)$

A. $-\frac{1}{5}$

B. -5

C. 5

D. $\frac{1}{5}$

6. ★★数列 $\{a_{n}\}$ 中， $a_{1}+a_{2}+a_{3}+\ldots+a_{n}=3^{n}-1,\quad n\in N^{*}$ ，则 $a_{1}^{2}+a_{2}^{2}+a_{3}^{2}+\ldots+a_{n}^{2}$ 等于（）

A. $(3^{n} - 1)^{2}$

B. $\frac{1}{2} (9^n - 1)$

C. $9^{n} - 1$

D. $\frac{1}{4} (3^n - 1)$

7. ★★若等比数列 $\{a_{n}\}$ 各项均为正数，且 $a_{10}\cdot a_{11}+a_{9}\cdot a_{12}=2e^{5}$ ，则 $\ln a_{1}+\ln a_{2}+\ldots+\ln a_{20}=$ \_\_\_\_.

8. ★★★已知在正项数列 $\{a_{n}\}$ 中， $a_{1}=2$ ，点 $A_{n}\left(\sqrt{a_{n}},\sqrt{a_{n+1}}\right)$ 在双曲线 $y^{2}-x^{2}=1$ 上，数列 $\{b_{n}\}$ 中，点 $(b_{n},T_{n})$ 在直线 $y=-\frac{1}{2}x+1$ 上，其中 $T_{n}$ 是数列 $\{b_{n}\}$ 的前n项和.

（1）求数列 $\{a_{n}\}$ 的通项公式；  
(2) 求证: 数列 $\{b_{n}\}$ 是等比数列.

# 8

# 思维导航 把握体系·心明所学

![](images/textbook3/76cacfec02acb8241d574697309cd2082412a968dfaf218247ff733ecedd1872.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  Root["数列求和公式"] --> Split["分组求和法"]
  Root --> Partition["裂项相消法"]
  Root --> Offset["错位相减法"]

  Split -->|"对于通项公式中有等差和等比相加（减）的数列，可以采用分组求和"| Partition

  Partition --> Details1["(1) a_n = (1/n(n+1)) = (1/n - 1/n + 1)\n(2) a_n = (1/(2n-1)(2n+1)) = (1/2-(1/2n-1 - 1/2n+1).\n(3) a_n = (1/n(n+k)) = (1/k-(1/n - 1/n+k))\n(4) a_n = (2^n/(2^n+k)(2^{n+1} + k)) = (1/2^n + k - 1/2^{n+1} + k)\n(5) \frac{1}{\sqrt{n + \sqrt{n+1}}} = \sqrt{n+1} - \sqrt{n}.\n\nLack A: Number of columns and numbers are equal; Lack B: Number of numbers are equal; Lack C: Number of numbers are equal; Lack D: Number of numbers are equal.
```
</details>

# 要点精析 用心理解·牢记新知

![](images/textbook3/ece84b26d7f5718abda12e505a5161e008d402b738250a622206da44ac09fab7.jpg)

# 知识点一 公式法求和

1. （1）等差数列求和公式： $S_{n}=\frac{n(a_{1}+a_{n})}{2}=na_{1}+\frac{n(n-1)}{2}d$

(2) 等比数列求和公式: $S_{n} = \left\{ \begin{array}{ll} na_{1} & (q = 1) \\ \frac{a_{1}(1 - q^{n})}{1 - q} = \frac{a_{1} - a_{n}q}{1 - q} & (q \neq 1) \end{array} \right.$

2. (1) $S_{n} = \sum_{k=1}^{n} k = \frac{1}{2} n(n+1)$ ; (2) $S_{n} = \sum_{k=1}^{n} k^{2} = \frac{1}{6} n(n+1)(2n+1)$ ;

(3) $S_{n} = \sum_{k = 1}^{n}k^{3} = [\frac{1}{2} n(n + 1)]^{2}$

# 典例精讲 掌握要点·学以致用

# 题型一 公式法求和

# 例题1 ★★

求数列 $\left\{n(n+1)(2n+1)\right\}$ 的前n项和.

# 变式1 ★★

若 $1^{2}+2^{2}+\cdots+(n-1)^{2}=an^{3}+bn^{2}+cn$ ，则a=\_\_\_\_，b=\_\_\_\_，c=\_\_\_\_

# 题型二 分组求和

1. 对于通项公式中有等差和等比相加（减）的数列，可以采用分组求和.

# 例题2 ★★

已知 $a_{n} = 4^{n} - 3n + 2$ ，求数列 $\{a_{n}\}$ 的前 $n$ 项和 $S_{n}$

# 变式2 ★★

（1）求和： $S_{n}=(a-1)+(a^{2}-2)+(a^{3}-3)+\cdots+(a^{n}-n)$ .

（2）求和： $1+11+111+\cdots+\underbrace{111\cdots1}_{n个1}$ .

2. 针对一些特殊的数列，将某些项合并在一起就具有某种特殊的性质，因此，在求数列的和时，可将这些项先求和，然后再整体求和

# 例题3 ★★

已知 $f(n)=\left\{\begin{aligned}n^{2},&n\text{为正奇数}\\ -n^{2},&n\text{为正偶数}\end{aligned}\right.$ ，且 $a_{n}=f(n)+f(n+1)$ ，则 $a_{1}+a_{2}+\cdots+a_{2017}=(\quad)$

A. 0

B. 2019

C. -2019

D. $2018 \times 2019$

# 变式3 ★★

（1）已知数列 $\{a_{n}\}$ 的前 $n$ 项和 $S_{n} = 1 - 5 + 9 - 13 + \dots +(-1)^{n - 1}(4n - 3)$ ，则 $S_{15} + S_{22} - S_{31}$ 的值为（）

A. -76

B. -78

C. -80

D. -82

（2）已知数列 $\{a_{n}\}$ 满足： $a_{1}=1,a_{2}=3,a_{3}=2,a_{n+2}=a_{n+1}-a_{n}$ ，则 $S_{2002}=$ \_\_\_\_.

![](images/textbook3/b705022953ef2b3df8c59668a6f31fa7077e393fe2f8a17334bf5ddd3acb35aa.jpg)

# 题型三 裂项相消法

裂项求和是将数列的每一项拆成两项之差，达到隔项相消的目的，常见的拆项变形有：

(1) $a_{n} = \frac{1}{n(n + 1)} = \frac{1}{n} -\frac{1}{n + 1}$  
(2) $a_{n} = \frac{1}{(2n - 1)(2n + 1)} = \frac{1}{2}\left(\frac{1}{2n - 1} -\frac{1}{2n + 1}\right)$  
(3) $a_{n} = \frac{1}{n(n + k)} = \frac{1}{k}\left(\frac{1}{n} -\frac{1}{n + k}\right)$  
(4) $a_{n} = \frac{2^{n}}{(2^{n} + k)(2^{n + 1} + k)} = \frac{1}{2^{n} + k} -\frac{1}{2^{n + 1} + k}$  
(5) $\frac{1}{\sqrt{n} + \sqrt{n + 1}} = \sqrt{n + 1} - \sqrt{n}$ .

# 例题4 ★★★

等差数列 $\{a_{n}\}$ 的前 $n$ 项和为 $S_{n}$ ．已知 $a_1 = 10$ ， $a_2$ 为整数，且 $S_{n} \leq S_{4}$ .

(1) 求 $\{a_{n}\}$ 的通项公式;  
（2）设 $b_{n}=\frac{1}{a_{n}a_{n+1}}$ ，求数列 $\left\{b_{n}\right\}$ 的前n项和 $T_{n}$ .

# 变式4 ★★★

（1）已知数列 $\{a_{n}\}$ ：1， $\frac{1}{1+2}$ ， $\frac{1}{1+2+3}$ ，…， $\frac{1}{1+2+3+\cdots+n}$ ，…，求它的前n项和.

（2）数列 $\{a_{n}\}$ 的通项公式是 $a_{n} = \frac{1}{4n^{2} - 1}$ ，求它的前10项和.

（3）已知函数 $y = f(x)(x \in \mathbf{R})$ 满足 $f(x) + f(1 - x) = \frac{1}{2}$ ，

①求 $f\left(\frac{1}{2}\right)$ 和 $f\left(\frac{1}{n}\right)+f\left(\frac{n-1}{n}\right)(n\in\mathbf{N}^{*})$ 的值；

②若数列 $\{a_{n}\}$ 满足 $a_{n}=f(0)+f\left(\frac{1}{n}\right)+f\left(\frac{2}{n}\right)+\cdots+f\left(\frac{n-1}{n}\right)+f(1)$ ，求数列 $\{a_{n}\}$ 的通项公式；  
③若数列 $\{b_{n}\}$ 满足 $a_{n}b_{n}=\frac{1}{4}$ ， $S_{n}=b_{1}b_{2}+b_{2}b_{3}+b_{3}b_{4}+\cdots+b_{n}b_{n+1}$ ，求 $S_{n}$ .

![](images/textbook3/332dde9d8fdbabf2a433c3a6502669ff2bb963c2b966ed2ac7ed8eb5ff6b55b7.jpg)

# 题型 四 错位相减法

一般地，如果数列 $\{a_{n}\}$ 为等差数列，数列 $\{b_n\}$ 为等比数列，在求数列 $\{a_{n} \cdot b_{n}\}$ 的前 $n$ 项和的时候，常用错位相减法．若式子中含有字母，则需要注意进行讨论.

# 例题5 ★★★

已知 $a_{n} = n\cdot 2^{n - 1}$ ，求数列 $\{a_n\}$ 的前 $n$ 项和 $S_{n}$

# 变式5 ★★★

设数列 $\{a_{n}\}$ 满足 $a_{1}=2,a_{n+1}-a_{n}=3\cdot2^{2n-1}$ .

（1）求数列的 $\{a_{n}\}$ 通项公式；  
(2) 令 $b_{n}=na_{n}$ ，求数列 $\{b_{n}\}$ 的前 n 项和 $S_{n}$ .

# 例题6 ★★★

设数列 $\{a_{n}\}$ 满足 $a_{1}+3a_{2}+3^{2}a_{3}+\cdots+3^{n-1}a_{n}=\frac{n}{3},\quad n\in\mathbf{N}^{*}$ .

（1）求数列 $\left\{a_{n}\right\}$ 的通项；  
（2）设 $b_{n}=\frac{n}{a_{n}}$ ，求 $\left\{b_{n}\right\}$ 数列的前n项和 $S_{n}$ .

# 变式6 ★★★

已知 $\{a_{n}\}$ 满足 $2a_{n}a_{n - 1} + a_{n} = a_{n - 1}(n\geq 2)$ ， $a_1 = 1$ ，令 $b_{n} = \frac{1}{a_{n}}$

（1）求证 $\{b_{n}\}$ 是等差数列；（2） $c_{n}=b_{n}2^{b_{n}}$ ，求 $\{c_{n}\}$ 的前n项和

# 课后巩固 勤看笔记·独立完成

1. ★★等差数列 $\{a_{n}\}$ 的通项公式为 $a_{n}=2n+1$ ，其前n项和为 $S_{n}$ ，则数列 $\left\{\frac{S_{n}}{n}\right\}$ 的前10项的和为（）

A. 120

B. 70

C. 75

D. 100

2. ★★已知数列 $\{a_{n}\}$ : $\frac{1}{2}$ , $\frac{1}{3}+\frac{2}{3}$ , $\frac{1}{4}+\frac{2}{4}+\frac{3}{4}$ , ..., $\frac{1}{10}+\frac{2}{10}+\frac{3}{10}+\ldots+\frac{9}{10}$ , ..., 若 $b_{n}=\frac{1}{a_{n}a_{n+1}}$ ，那么数列 $\{b_{n}\}$ 的前 n 项和 $S_{n}$ 为（）

A. $\frac{n}{n+1}$

B. $\frac{4n}{n+1}$

C. $\frac{3n}{n+1}$

D. $\frac{5\mathrm{n}}{\mathrm{n} + 1}$

3. ★数列 $\{a_{n}\}$ 满足 $a_{n}+a_{n+1}=\frac{1}{2}\left(n\in N^{*}\right)$ ，且 $a_{1}=1$ ， $S_{n}$ 是数列 $\{a_{n}\}$ 的前n项和，则 $S_{21}=$ （）

A. $\frac{21}{2}$

B. 6

C. 10

D. 11

4. ★★已知函数 $f(n) = n^2 \cos(n\pi)$ ，且 $a_n = f(n) + f(n+1)$ ，则 $a_1 + a_2 + a_3 + \ldots + a_{100} =$ （）

A. -100

B. 0

C. 100

D. 10200

5. ★★★★已知数列 $\{a_{n}\}$ 的前 n 项和是 $S_{n}$ ，且 $S_{n}+\frac{1}{2}a_{n}=1\ (n\in N^{*})$ .

（1）求数列 $\{a_{n}\}$ 的通项公式；  
（2）设 $b_{n} = \log \frac{1}{3} (1 - S_{n + 1})$ （ $n \in N^{*}$ ），令 $T_{n} = \frac{1}{b_{1}b_{2}} + \frac{1}{b_{2}b_{3}} + \ldots + \frac{1}{b_{n}b_{n + 1}}$ ，求 $T_{n}$ .

6. ★★★★已知数列 $\{a_{n}\}$ 的首项为 $a_{1}=\frac{2}{3},a_{n+1}=\frac{2a_{n}}{a_{n}+1},\quad n\in N^{*}$ ;

（1）求证 $\left\{\frac{1}{a_n} - 1\right\}$ 是等比数列；（2）求数列 $\{a_n\}$ 的通项公式；（3）求数列 $\left\{\frac{n}{a_n}\right\}$ 的前 $n$ 项和 $S_{n}$ .

7．★★已知首项都是1的两个数列 $\{a_{n}\}$ ， $\{b_{n}\}$ （ $b_{n}\neq0,n\in N^{*}$ ）满足 $a_{n}b_{n+1}-a_{n+1}b_{n}+b_{n+1}b_{n}=0$ .

（1）令 $c_{n} = \frac{a_{n}}{b_{n}}$ ，求数列 $\{c_n\}$ 的通项公式；  
(2) 若 $b_{n}=3^{n-1}$ ，求数列 $\{a_{n}\}$ 的前 n 项和 $S_{n}$ .

# 9

# 思维导航 把握体系·心明所学

![](images/textbook3/973f7b200509790a8dd72a2afb73fd95156f4020c09e244b8450150746552004.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["递推数列求通项公式"] --> B["题型四、形如 a(n+1)=p*an+r*qn，用待定系数法"]
  A --> C["题型五、形如 a(n+1)=p*an+an+b，这种类型一般利用待定系数法构造等比数列"]
  A --> D["题型六、形如pa(n+1)=q*an/(r*an+s)，先化整式，再除a(n+1)*an,取倒数，转化为题型三"]
  A --> E["题型七、形如a(n+2)=p*a(n+1)+q*an,取特征方程"]
  A --> F["题型一、形如a(n+1)-an=f(n)，采用累加法。"]
  A --> G["题型二、形如a(n+1)=an*f(n)，采用累乘法"]
  A --> H["题型三、形如a(n+1)=p*an+q，p≠0，p≠1，q≠0，可用待定系数法"]
```
</details>

# 要点精析 用心理解·牢记新知

求递推数列的通项公式一般是将递推公式变形，推得原数列是一种特殊的数列或原数列的项的某种组合是一种特殊数列，把一些较难处理的数列问题化为等差或等比数列来求解.

![](images/textbook3/50192473fc5afcde7e40820cd99cba2cc3f4bba434eeae1cd5605649f2f6e0af.jpg)

# 知识点一 累加法和累乘法

![](images/textbook3/c2f7b6ea1af26b9680afdfae6edc92b87c1a2212850964dd4911fc3b5c44cd5d.jpg)

# 题型一 累加法

1. 形如 $a_{n+1} = a_n + f(n)$ ，采用累加法

(1) 若 $f(n)$ 为关于 $n$ 的一次函数, 累加后转化为等差数列求和  
(2) 若 $f(n)$ 为关于 $n$ 的指数函数，累加后转化为等比数列求和  
(3) 若 $f(n)$ 为关于 $n$ 的分式函数, 累加后可以裂项求和

# 例题1 ★

已知数列 $\{a_{n}\}$ 满足 $a_1 = \frac{1}{2}$ ， $a_{n + 1} = a_n + \frac{1}{n^2 + n}$ ，求 $a_{n}$

# 变式1 ★★

已知数列 $\{a_{n}\}$ 满足 $a_1 = 1, a_{n+1} = \left(1 + \frac{1}{n}\right)a_n + \frac{n+1}{2^n}\left(n \in N^*\right)$ ，求数列 $\{a_n\}$ 的通项公式.

# 题型二 累乘法

形如 $a_{n + 1} = a_n\cdot f(n)$ ，采用累乘法

# 例题2 ★

已知数列 $\{a_{n}\}$ 满足 $a_1 = \frac{2}{3}$ ， $a_{n + 1} = \frac{n}{n + 1} a_n$ ，求 $a_{n}$ .

# 变式2 ★★

已知数列 $\{a_{n}\}$ 满足 $a_{1}=1,\quad n^{2}a_{n}=\left(n^{2}-1\right)a_{n-1}\quad(n\geq2)$ ，求数列 $\{a_{n}\}$ 的通项公式.

![](images/textbook3/00d7337685c75fe30bde5736e4b4e393b659bbc5ca6782a99920275c4ab707b7.jpg)

# 知识点二 构造等比数列

![](images/textbook3/0df301c7362ebf0aee3850235ef3b5db071a7ec7f6a9d5234198c1d9d26f39e1.jpg)

# 题型三

形如 $a_{n + 1} = pa_n + q$ ，则存在 $\lambda$ ，使 $\{a_{n} - \lambda\}$ 是等比数列设 $a_{n + 1} - \lambda = p(a_n - \lambda)$ ，与已知式子相比较得 $\lambda = \frac{q}{1 - p}$ ，从而数列 $\left\{a_{n} - \frac{q}{1 - p}\right\}$ 成等比数列，求出 $a_{n} - \frac{q}{1 - p}$ 的通项后可得 $a_{n}$ ：

# 例题3 ★★

已知数列 $\{a_{n}\}$ 满足 $a_1 = 1$ ， $a_{n + 1} = 2a_n + 3$ ，求数列 $\{a_n\}$ 的通项公式.

# 变式3 ★★

已知数列 $\{a_{n}\}$ 满足 $a_{1}=2$ 且 $3a_{n+1}=2a_{n}+1$ ,求数列 $\{a_{n}\}$ 的通项公式.

![](images/textbook3/5af198966137c8fb2b1af00cacc97f2a37fe9bac5994794a62c5859834190e6b.jpg)

# 题型四

形如 $a_{n + 1} = pa_n + q^n$ ，用待定系数法

方法一：设 $a_{n + 1} + \lambda q^{n + 1} = p\left(a_n + \lambda q^n\right)$ 展开后与已知式子对比，求出待定的系数 $\lambda$ ，从而就构造了一个公比为 $p$ 的等比数列 $\{a_{n} + \lambda q^{n}\}$ ，然后求出 $a_{n}$ 。注意：此方法不适用 $p = q$ 的情况方法二（通用）：一般地，要先在原递推公式两边同除以 $q^{n + 1}$ ，得： $\frac{a_{n + 1}}{q^{n + 1}} = \frac{p}{q}\cdot \frac{a_n}{q^n} +\frac{r}{q}$ 引入辅助数列 $\{b_n\}$ （其中 $b_{n} = \frac{a_{n}}{q^{n}}$ ），得： $b_{n + 1} = \frac{p}{q}\cdot b_n + \frac{r}{q}$ 再用题型4方法解决

# 例题4 ★★★

（1）已知数列 $\{a_{n}\}$ 中， $a_1 = \frac{5}{6}, a_{n + 1} = \frac{1}{3} a_n + \left(\frac{1}{2}\right)^{n + 1}$ ，求 $a_{n}$ .  
（2）已知数列 $\{a_{n}\}$ 满足 $a_{n + 1} = 2a_{n} + 3\times 2^{n}$ ， $a_1 = 2$ ，求数列 $\{a_n\}$ 的通项公式.

# 变式4 ★★★

设数列 $\{a_{n}\}$ 的前n项的和 $S_{n}=\frac{4}{3}a_{n}-\frac{1}{3}\times2^{n+1}+\frac{2}{3}$ ，求首项 $a_{1}$ 与通项 $a_{n}$ .

![](images/textbook3/46f152832ee598a04a9bb65fe6b3ce96a18f3ec5cf2407b6aa3b9af5215b4f3d.jpg)

# 题型五

形如 $a_{n + 1} = pa_n + an + b$

这种类型一般利用待定系数法构造等比数列，即令 $a_{n + 1} + x(n + 1) + y = p(a_n + xn + y)$ ，与已知递推式比较，解出 $x, y$ ，从而转化为 $\{a_n + xn + y\}$ 是公比为 $p$ 的等比数列

# 例题5 ★★★

设数列 $\{a_{n}\}$ ： $a_{1}=4,a_{n}=3a_{n-1}+2n-1,(n\geq2)$ ，求 $a_{n}$ .

# 变式5 ★★★

数列 $\{a_{n}\}$ 前n项和为 $S_{n}$ ，且 $a_{1}=1,a_{n+1}=2S_{n}+n^{2}-n+1\left(n\in N^{*}\right)$ ，求数列 $\{a_{n}\}$ 的通项公式.

![](images/textbook3/503bbb9fc4f06ec181998189a2464e7124b5b2f03a74e9304008df2a3cc39205.jpg)

# 题型六

形如 $a_{n + 1} = \frac{f(n)a_n}{g(n)a_n + h(n)}$

这种类型一般是等式两边取倒数后换元转化为其他类型

# 例题6 ★★★

（1）已知数列 $\{a_{n}\}$ 满足： $a_{n} = \frac{a_{n - 1}}{3a_{n - 1} + 1}, a_{1} = 1$ ，求数列 $\{a_{n}\}$ 的通项公式.  
（2）数列 $\{a_{n}\}$ 中， $a_1 = 1, a_{n + 1} = \frac{2^{n + 1} \cdot a_n}{a_n + 2^{n + 1}}$ ，求通项公式 $a_{n}$ ：

# 变式6 ★★★

数列 $\{a_{n}\}$ 中， $a_1 = \frac{3}{2}, a_n = \frac{3na_{n-1}}{2a_{n-1} + n-1} (n \geq 2)$ ，求通项公式 $a_{n}$ .

![](images/textbook3/8f5138746c414500714a218fd4f50db5ef557f0a51dee24a1891225a90b22485.jpg)

# 题型七

形如 $a_{n + 1} = ra_n^p$

这种类型一般是等式两边取对数后转化为 $a_{n + 1} = pa_n + q$ ，再利用待定系数法求解

# 例题7 ★★

已知数列 $\{a_{n}\}$ 中， $a_{1}=1,a_{n+1}=\frac{1}{a}\cdot a_{n}^{2}(a>0)$ ，求数列 $\{a_{n}\}$ 的通项公式.

# 变式7 ★★

已知 $a_1 = 2$ ，点 $(a_{n}, a_{n+1})$ 在函数 $f(x) = x^{2} + 2x$ 的图象上，其中 $n = 1, 2, 3 \cdots$ 求数列 $\{a_n\}$ 的通项.

![](images/textbook3/4f729d528eb4cce8d390e3ff4965f1a61d9147a7255f83f34b47489c05b515f6.jpg)

# 题型八

形如 $a_{n + 2} = pa_{n + 1} + qa_n$

方法一（待定系数法）：设 $a_{n + 2} + \lambda a_{n + 1} = k\left(a_{n + 1} + \lambda a_n\right)$ 展开后与已知式子对比，求出待定的系数 $\lambda$ ， $k$ ，从而就构造了一个公比为 $p$ 的等比数列 $\{a_{n} + \lambda q^{n}\}$ ，然后求出 $a_{n}$ ：

方法二（特征根法）：由递推公式 $a_{n + 2} = pa_{n + 1} + qa_n$ 且 $a_1$ 和 $a_2$ 给出的数列 $\{a_n\}$ ，方程 $x^{2} - px - q = 0$ ，叫做数列 $\{a_n\}$ 的特征方程．若 $x_{1},x_{2}$ 是特征方程的两个根.

（1）若 $x_{1} = x_{2}$ ，数列 $\{a_n\}$ 的通项为 $a_{n} = (A + Bn)x_{1}^{n - 1}$ ，代入 $a_1$ 和 $a_2$ ，求出 $A$ 和 $B$ ：  
(2) 若 $x_{1} \neq x_{2}$ , 数列 $\{a_{n}\}$ 的通项为 $a_{n} = Ax_{1}^{n-1} + Bx_{2}^{n-1}$ , 代入 $a_{1}$ 和 $a_{2}$ , 求出 $A$ 和 $B$ .

# 例题8 ★★

已知数列 $\{a_{n}\}$ 满足 $3a_{n + 2} - 5a_{n + 1} + 2a_{n} = 0 (n \geq 0, n \in N)$ ，且 $a_1 = 1, a_2 = 2$ ，求数列 $\{a_{n}\}$ 的通项公式.

# 变式8 ★★

数列 $\{a_{n}\}$ 中， $a_{n+2}-5a_{n+1}+6a_{n}=0$ ，且 $a_{1}=1,a_{2}=5$ ，求 $a_{n}$ 通项公式.

# 课后巩固 勤看笔记·独立完成

1. ★★★数列 $\{a_{n}\}$ 中， $a_{1}=a,a_{n+1}=(1+\frac{1}{n})a_{n}$ ，求数列 $\{a_{n}\}$ 的通项公式.  
2. ★★已知数列 $\{a_{n}\}$ 满足 $a_{1}=1,a_{n}-a_{n-1}=\frac{1}{\sqrt{n+1}+\sqrt{n}}(n\geq2)$ ，求数列 $\{a_{n}\}$ 的通项公式.  
3. ★已知数列 $\{a_{n}\}$ 满足 $a_{1}=1,\quad a_{n+1}=2a_{n}+1$ ，求数列 $\{a_{n}\}$ 的通项公式.  
4. ★★已知数列 $\{a_{n}\}$ 满足： $a_1 = 2, a_n = 3^{n-1} - 2a_{n-1}$ ，求通项 $\{a_{n}\}$ .

5. ★★已知 $a_1 = 1$ ，当 $n \geq 2$ 时， $a_n = \frac{1}{2} a_{n-1} + 2n - 1$ ，求数列 $\{a_n\}$ 的通项公式.

6. ★★在数列 $\{a_{n}\}$ 中，已知 $a_{1}=2,\ a_{n+1}=\frac{2a_{n}}{a_{n}+1}$ ，求数列 $\{a_{n}\}$ 的通项公式.

7. $\star \star S_{n}$ 为数列 $\{a_{n}\}$ 的前 $n$ 项和．已知 $a_{n} > 0$ ， $a_{n}^{2} + 2a_{n} = 4S_{n} + 3.$

(1) 求 $\{a_{n}\}$ 的通项公式;  
（2）设 $b_{n} = \frac{1}{a_{n}a_{n + 1}}$ ，求数列 $\{b_n\}$ 的前 $n$ 项和.

8. ★★已知 $S_{n}$ 为数列 $\{a_{n}\}$ 的前 $n$ 项和， $S_{n} = 2a_{n} - 2^{n + 1} + 2$ ，求数列 $\{a_{n}\}$ 的通项公式.