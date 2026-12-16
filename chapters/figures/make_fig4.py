"""Figures 4.1 and 4.2 of the thesis (style of Figures 2.1 and 2.2).

Every number is taken from Chapter 4 (Sections 4.3-4.5, Table 4.1, Table 4.2); see the captions.
Run: python3 make_fig4.py  ->  fig4_1_upward_route.png, fig4_2_findings_path.png (200 dpi)
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

BLUE = '#2a78d6'; BOX = '#e8f0fb'; GREY_BOX = '#f1f0ec'; INK = '#0b0b0b'; INK2 = '#52514e'
GREY_BAR = '#b9b8b2'; EDGE = '#52514e'
plt.rcParams['font.family'] = 'DejaVu Sans'

# ------------------------------------------------------------------ Figure 4.1
# Section 4.5 ¶2 and Table 4.2: route known 6 of 6; own request or concern went past a peer 4 of 6;
# stopped at a specialist function 3 of 6; at management 1 of 6; reached a rule owner 0 of 6.
labels = ['Knew a route upward', 'Own request or concern\nwent past a peer',
          'Stopped at a specialist\nfunction', 'Stopped at management', 'Reached a rule owner']
values = [6, 4, 3, 1, 0]
fig, ax = plt.subplots(figsize=(8.3, 2.9), dpi=200)
y = list(range(len(values)))[::-1]
colors = [BLUE] * 5
ax.barh(y, values, height=0.55, color=colors, edgecolor='white', linewidth=2)
for yi, v in zip(y, values):
    ax.text(v + 0.08, yi, f'{v} of 6', va='center', ha='left', fontsize=10.5, color=INK)
ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=10.5, color=INK)
ax.set_xlim(0, 6.9); ax.set_xticks(range(0, 7))
ax.tick_params(axis='x', colors=INK2, labelsize=9.5); ax.tick_params(axis='y', length=0)
ax.set_xlabel('Number of analysed cases (n = 6)', fontsize=10, color=INK2)
ax.grid(axis='x', color='#e6e5e1', linewidth=0.8); ax.set_axisbelow(True)
for s in ['top', 'right', 'left']: ax.spines[s].set_visible(False)
ax.spines['bottom'].set_color('#c9c8c3')
fig.tight_layout(rect=(0, 0, 1, 0.9))
fig.text(0.01, 0.95, 'Every participant knew a route up; no own request reached a rule owner',
         fontsize=11.5, fontweight='bold', color=INK, ha='left', va='center')
fig.savefig('fig4_1_upward_route.png', dpi=200, facecolor='white')
plt.close(fig)

# ------------------------------------------------------------------ Figure 4.2
# Same path as Figure 2.1, with what the six cases showed at each step (Sections 4.3-4.5).
fig = plt.figure(figsize=(7.95, 4.25), dpi=200)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1589); ax.set_ylim(850, 0); ax.axis('off')

def box(x, y, w, h, fc, ec, ls='-', lw=2.0, r=14):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f'round,pad=0,rounding_size={r}',
                                fc=fc, ec=ec, lw=lw, ls=ls))

# rule-setters
box(40, 40, 1497, 80, GREY_BOX, EDGE, lw=1.4, r=10)
ax.text(788, 80, "Rule-setters: the organisation's GenAI rules", ha='center', va='center',
        fontsize=13, fontweight='bold', color=INK)
ax.annotate('', xy=(176, 200), xytext=(176, 124), arrowprops=dict(arrowstyle='-|>', lw=1.8, color=INK))
ax.text(192, 162, 'down', fontsize=11, color=INK2, va='center')

steps = [
    ('4.3', 'Rule arrives', 'narrow written rule\nwhere one existed\n(5 of 6 cases)'),
    ('4.3', 'Ask or\nact now?', 'act now: 5 incidents\nin 4 of 6 cases;\nask: 4 incidents\nin 4 of 6 cases'),
    ('4.3', 'Working rule\nmade at use', 'from talk, rulings,\nset-ups and own\nreading of gaps\n(6 of 6 cases)'),
    ('4.4', 'Use shaped,\nnot stopped', 'narrowed, moved\nor bounded\n(5 of 6 cases)'),
    ('4.5', 'Requests\nstop below', 'at a specialist\nfunction or a\nmanager; no new\nrule came back'),
]
bw, bh, gap, x0, y0 = 273, 300, 34, 40, 205
for i, (sec, head, body) in enumerate(steps):
    x = x0 + i * (bw + gap)
    last = i == len(steps) - 1
    box(x, y0, bw, bh, 'white' if last else BOX, BLUE, ls='--' if last else '-')
    ax.text(x + bw / 2, y0 + 38, sec, ha='center', va='center', fontsize=14, fontweight='bold', color=BLUE)
    ax.text(x + bw / 2, y0 + 105, head, ha='center', va='center', fontsize=11.5, fontweight='bold',
            color=INK, linespacing=1.05)
    ax.text(x + bw / 2, y0 + 222, body, ha='center', va='center', fontsize=9.2, color=INK2, linespacing=1.2)
    if not last:
        ax.annotate('', xy=(x + bw + gap - 4, y0 + bh / 2), xytext=(x + bw + 4, y0 + bh / 2),
                    arrowprops=dict(arrowstyle='-|>', lw=1.8, color=INK))
# upward arrow that stops short of the rule-setters
xl = x0 + 4 * (bw + gap) + bw / 2
ax.plot([xl, xl], [y0 - 6, 150], color=BLUE, lw=1.8, ls='--')
ax.plot([xl - 18, xl + 18], [150, 150], color=BLUE, lw=2.4)
ax.text(xl - 26, 168, 'rule owner reached:\n0 of 6 cases', ha='right', va='center', fontsize=10.5,
        color=BLUE, linespacing=1.1)
ax.text(788, 538, "In BI practitioners' work (Themes 1 and 3: downward; Theme 2: upward)",
        ha='center', va='center', fontsize=11.5, style='italic', color=INK2)
# bottom strip
box(40, 580, 1497, 230, 'white', EDGE, lw=1.4, r=10)
ax.text(74, 625, 'Between the participant and the rules', fontsize=13.5, fontweight='bold', color=INK, va='center')
lines = ['Intermediaries: IT, a specialist function, management or a colleague stood between',
         'the participant and the rules (6 of 6 cases).',
         'Change: participants saw the results of change but not how decisions were made (6 of 6 cases).',
         'Counter-cases: Case 3 (a request led to an opening); Case 6 (no own fork).']
for k, l in enumerate(lines):
    ax.text(74, 678 + k * 33, l, fontsize=10.2, color=INK2, va='center')
fig.savefig('fig4_2_findings_path.png', dpi=200, facecolor='white')
plt.close(fig)
print('done')
