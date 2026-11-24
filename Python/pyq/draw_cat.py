import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse, Polygon, Arc

# ===== 색상 설정 (원하는 고양이 색으로 바꿔보세요) =====
FUR = "#F4A460"        # 털 색
FUR_DARK = "#D2863C"   # 줄무늬/꼬리 끝
INNER_EAR = "#FFC0CB"  # 귀 안쪽
EYE = "#7CFC00"        # 눈 색
LINE = "#333333"       # 선 색

fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(-3, 3)
ax.set_ylim(-3.5, 2.5)
ax.set_aspect("equal")
ax.axis("off")

# 꼬리
ax.add_patch(Arc((1.9, -2.0), 2.2, 2.6, theta1=-60, theta2=100,
                 color=FUR, lw=18, capstyle="round"))

# 몸통
ax.add_patch(Ellipse((0, -1.9), 3.4, 2.8, fc=FUR, ec=LINE, lw=2))

# 앞발
for x in (-0.7, 0.7):
    ax.add_patch(Ellipse((x, -3.0), 0.9, 0.55, fc=FUR, ec=LINE, lw=2))

# 귀 (바깥 + 안쪽)
ax.add_patch(Polygon([(-1.25, 0.5), (-1.1, 1.9), (-0.2, 1.15)],
                     fc=FUR, ec=LINE, lw=2))
ax.add_patch(Polygon([(1.25, 0.5), (1.1, 1.9), (0.2, 1.15)],
                     fc=FUR, ec=LINE, lw=2))
ax.add_patch(Polygon([(-1.05, 0.8), (-1.0, 1.55), (-0.5, 1.1)], fc=INNER_EAR))
ax.add_patch(Polygon([(1.05, 0.8), (1.0, 1.55), (0.5, 1.1)], fc=INNER_EAR))

# 머리
ax.add_patch(Circle((0, 0), 1.5, fc=FUR, ec=LINE, lw=2))

# 이마 줄무늬
for dx in (-0.35, 0, 0.35):
    ax.plot([dx, dx], [1.0, 1.4], color=FUR_DARK, lw=4, solid_capstyle="round")

# 눈
for x in (-0.55, 0.55):
    ax.add_patch(Ellipse((x, 0.2), 0.55, 0.65, fc=EYE, ec=LINE, lw=2))
    ax.add_patch(Ellipse((x, 0.2), 0.14, 0.5, fc="black"))       # 세로 동공
    ax.add_patch(Circle((x + 0.08, 0.34), 0.06, fc="white"))     # 하이라이트

# 코와 입
ax.add_patch(Polygon([(-0.12, -0.2), (0.12, -0.2), (0, -0.35)], fc="#FF69B4", ec=LINE))
ax.plot([0, 0], [-0.35, -0.55], color=LINE, lw=2)
ax.add_patch(Arc((-0.2, -0.55), 0.4, 0.3, theta1=180, theta2=360, color=LINE, lw=2))
ax.add_patch(Arc((0.2, -0.55), 0.4, 0.3, theta1=180, theta2=360, color=LINE, lw=2))

# 수염
for side in (-1, 1):
    for dy, tilt in ((-0.25, 0.15), (-0.45, 0.0), (-0.65, -0.15)):
        ax.plot([side * 0.5, side * 1.9], [dy, dy + tilt], color=LINE, lw=1.5)

plt.title("Cat 🐱", fontsize=16)
plt.tight_layout()
plt.savefig("cat.png", dpi=150, transparent=False)
plt.show()
