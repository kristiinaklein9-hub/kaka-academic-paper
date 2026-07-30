#!/usr/bin/env python3
"""生成本小节文献检索的 PRISMA 式流程图（中文）。"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams["font.sans-serif"] = ["WenQuanYi Zen Hei"]
plt.rcParams["axes.unicode_minus"] = False

INK = "#1f2933"
EDGE = "#4a5568"
FILL = "#eef2f7"
FILL_OUT = "#fdf3f3"
EDGE_OUT = "#b04a4a"
FILL_IN = "#eaf4ec"
EDGE_IN = "#3d7a53"

fig, ax = plt.subplots(figsize=(9.0, 10.2), dpi=220)
ax.set_xlim(0, 100)
ax.set_ylim(-3, 118)
ax.axis("off")

ax.text(50, 114.5, "Angio-FFR 术后计算证据检索流程", ha="center", va="center",
        fontsize=15, color=INK, fontweight="bold")
ax.text(50, 110.3, "检索日期 2026-07-30｜Scholar Gateway 语义检索 + 网页题录检索",
        ha="center", va="center", fontsize=9, color=EDGE)


def box(x, y, w, h, text, fill=FILL, edge=EDGE, size=9.5, weight="normal"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.6,rounding_size=1.4",
                                linewidth=1.2, facecolor=fill, edgecolor=edge))
    ax.text(x, y, text, ha="center", va="center", fontsize=size,
            color=INK, linespacing=1.55, fontweight=weight)


def arrow(x1, y1, x2, y2, color=EDGE):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                 arrowstyle="-|>", mutation_scale=13,
                                 linewidth=1.2, color=color,
                                 shrinkA=0, shrinkB=0))


# 识别
box(28, 99, 44, 11.5, "Scholar Gateway 语义检索\n(全文语料库, 截至 2026-05)\nn = 15 篇")
box(74, 99, 40, 11.5, "网页题录检索\n(PubMed / PMC / 出版商)\n8 组检索式, n = 12 篇")

arrow(28, 93.2, 40, 88.4)
arrow(74, 93.2, 60, 88.4)

box(50, 83, 52, 9.5, "合并检索结果\nn = 27 篇")
arrow(50, 78.2, 50, 72.4)

box(50, 67, 52, 9.5, "去重后\nn = 23 篇")
box(88.5, 75.5, 21, 7.5, "去除重复\nn = 4", fill=FILL_OUT, edge=EDGE_OUT, size=8.5)
arrow(50, 75.3, 78.5, 75.5, color=EDGE_OUT)

arrow(50, 62.2, 50, 56.4)

box(50, 51, 52, 10.5, "题名与摘要筛选\nn = 15 篇")
box(88.5, 59, 21, 12.5,
    "排除 n = 8\n· CT-FFR 研究\n· 纯术前且无边界\n  条件数据\n· 非 FFR 为参照",
    fill=FILL_OUT, edge=EDGE_OUT, size=8)
arrow(50, 59.3, 78.5, 59, color=EDGE_OUT)

arrow(50, 45.8, 50, 40.4)

box(50, 35, 52, 10.5, "主题相关性复核\nn = 12 篇")
box(88.5, 43, 21, 11.0,
    "排除 n = 3\n· residual QFR /\n  虚拟支架模拟\n  (按写作要求)",
    fill=FILL_OUT, edge=EDGE_OUT, size=8)
arrow(50, 43.1, 78.5, 43, color=EDGE_OUT)

arrow(50, 29.8, 50, 24.4)

box(50, 18, 60, 12.5,
    "纳入本小节引用  n = 12 篇\n沿用原稿 10 篇 ([51]–[59], [61])｜新增 2 篇",
    fill=FILL_IN, edge=EDGE_IN, size=10, weight="bold")

arrow(30, 11.6, 30, 9.2, color=EDGE_IN)
arrow(70, 11.6, 70, 9.2, color=EDGE_IN)
box(28, 4.8, 40, 8.0, "术后直接验证 + 可行性边界\n[57][58][59][61][53][55]",
    fill=FILL_IN, edge=EDGE_IN, size=8.5)
box(72, 4.8, 40, 8.0, "术前基础 + 术后结局旁证\n[51][52][54][56] + 新增 2 篇",
    fill=FILL_IN, edge=EDGE_IN, size=8.5)

fig.savefig("/home/user/kaka-academic-paper/outputs/angio-ffr-post-pci/figures/prisma_flow.png",
            bbox_inches="tight", facecolor="white")
print("saved")
