"""
Employee Attrition Analysis
Author: Sandeep Kushwaha
Description: Identifying key factors driving employee attrition using
             Python-based EDA, visualization, and HR insights.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import warnings
import os

warnings.filterwarnings('ignore')
os.makedirs('outputs', exist_ok=True)

# ── STYLE ──────────────────────────────────────────────────────────────────
plt.rcParams.update({
    'figure.facecolor': '#0d1117',
    'axes.facecolor':   '#161b22',
    'axes.edgecolor':   '#30363d',
    'axes.labelcolor':  '#c9d1d9',
    'xtick.color':      '#8b949e',
    'ytick.color':      '#8b949e',
    'text.color':       '#e6edf3',
    'grid.color':       '#21262d',
    'grid.alpha':       0.6,
    'font.family':      'DejaVu Sans',
    'axes.titlesize':   12,
    'axes.titleweight': 'bold',
    'axes.titlecolor':  '#ffffff',
})

YES_COLOR = '#f85149'   # attrition yes — red
NO_COLOR  = '#3fb950'   # attrition no  — green
PALETTE   = [YES_COLOR, NO_COLOR]
BLUE      = '#58a6ff'
YELLOW    = '#e3b341'

# ════════════════════════════════════════════════════════════════════════════
# 1. LOAD & EXPLORE
# ════════════════════════════════════════════════════════════════════════════
print("=" * 58)
print("  EMPLOYEE ATTRITION ANALYSIS — Sandeep Kushwaha")
print("=" * 58)

df = pd.read_csv('data/employee_data.csv')

total      = len(df)
attrited   = (df['Attrition'] == 'Yes').sum()
retained   = total - attrited
attr_rate  = attrited / total * 100

print(f"\n👥 Total Employees  : {total}")
print(f"🔴 Left (Attrition) : {attrited}  ({attr_rate:.1f}%)")
print(f"🟢 Stayed           : {retained}  ({100-attr_rate:.1f}%)")
print(f"❓ Missing Values   : {df.isnull().sum().sum()}")
print(f"📋 Features         : {df.shape[1]} columns\n")

df['Attrition_Num'] = (df['Attrition'] == 'Yes').astype(int)

# ════════════════════════════════════════════════════════════════════════════
# 2. CHART 1 — Overall Attrition (Donut)
# ════════════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(7, 5))
sizes  = [attrited, retained]
labels = [f'Left\n{attr_rate:.1f}%', f'Stayed\n{100-attr_rate:.1f}%']
wedges, texts = ax.pie(sizes, labels=labels, colors=PALETTE,
                       startangle=90, wedgeprops=dict(width=0.55, edgecolor='#0d1117', linewidth=3))
for t in texts:
    t.set_fontsize(12); t.set_color('#e6edf3'); t.set_fontweight('bold')
ax.text(0, 0, f'{total}\nEmployees', ha='center', va='center',
        fontsize=13, color='#e6edf3', fontweight='bold')
ax.set_title('Overall Employee Attrition Rate', pad=16)
fig.patch.set_facecolor('#0d1117')
plt.tight_layout()
plt.savefig('outputs/01_overall_attrition.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 1 saved: Overall Attrition Donut")

# ════════════════════════════════════════════════════════════════════════════
# 3. CHART 2 — Department-wise Attrition Rate
# ════════════════════════════════════════════════════════════════════════════
dept_attr = (df.groupby('Department')['Attrition_Num'].mean() * 100).sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(10, 4.5))
bar_colors = [YES_COLOR if v > attr_rate else BLUE for v in dept_attr.values]
bars = ax.bar(dept_attr.index, dept_attr.values, color=bar_colors, width=0.55, edgecolor='none')
ax.axhline(attr_rate, color=YELLOW, linestyle='--', linewidth=1.5,
           label=f'Overall avg: {attr_rate:.1f}%')

for bar, val in zip(bars, dept_attr.values):
    ax.text(bar.get_x() + bar.get_width()/2, val + 0.8,
            f'{val:.1f}%', ha='center', fontsize=9.5, color='#e6edf3', fontweight='bold')

ax.set_title('Attrition Rate by Department')
ax.set_ylabel('Attrition Rate (%)')
ax.legend(fontsize=9)
ax.set_facecolor('#161b22'); fig.patch.set_facecolor('#0d1117')
plt.tight_layout()
plt.savefig('outputs/02_department_attrition.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 2 saved: Department Attrition")

# ════════════════════════════════════════════════════════════════════════════
# 4. CHART 3 — Salary vs Attrition (Box Plot)
# ════════════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(8, 5))
data_yes = df[df['Attrition']=='Yes']['Monthly_Salary']
data_no  = df[df['Attrition']=='No']['Monthly_Salary']

bp = ax.boxplot([data_yes, data_no], patch_artist=True,
                medianprops=dict(color='white', linewidth=2),
                whiskerprops=dict(color='#8b949e'),
                capprops=dict(color='#8b949e'),
                flierprops=dict(markerfacecolor='#8b949e', markersize=4, alpha=0.5))
bp['boxes'][0].set_facecolor(YES_COLOR); bp['boxes'][0].set_alpha(0.75)
bp['boxes'][1].set_facecolor(NO_COLOR);  bp['boxes'][1].set_alpha(0.75)

ax.set_xticks([1, 2])
ax.set_xticklabels(['Left (Attrition)', 'Stayed'], fontsize=11)
ax.set_title('Monthly Salary Distribution — Attrition vs Retained')
ax.set_ylabel('Monthly Salary (₹)')
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'₹{x/1000:.0f}K'))
ax.set_facecolor('#161b22'); fig.patch.set_facecolor('#0d1117')
plt.tight_layout()
plt.savefig('outputs/03_salary_attrition.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 3 saved: Salary vs Attrition")

# ════════════════════════════════════════════════════════════════════════════
# 5. CHART 4 — Job Satisfaction vs Attrition
# ════════════════════════════════════════════════════════════════════════════
sat_attr = df.groupby(['Job_Satisfaction','Attrition']).size().unstack(fill_value=0)
sat_pct  = sat_attr.div(sat_attr.sum(axis=1), axis=0) * 100

fig, ax = plt.subplots(figsize=(9, 5))
x = np.arange(len(sat_pct))
w = 0.38
ax.bar(x - w/2, sat_pct['Yes'], width=w, label='Left', color=YES_COLOR, alpha=0.85)
ax.bar(x + w/2, sat_pct['No'],  width=w, label='Stayed', color=NO_COLOR, alpha=0.85)
ax.set_xticks(x)
ax.set_xticklabels(['1 — Very Low', '2 — Low', '3 — Neutral', '4 — High', '5 — Very High'])
ax.set_title('Job Satisfaction vs Attrition Rate')
ax.set_ylabel('% of Employees')
ax.legend(); ax.set_facecolor('#161b22'); fig.patch.set_facecolor('#0d1117')
plt.tight_layout()
plt.savefig('outputs/04_satisfaction_attrition.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 4 saved: Satisfaction vs Attrition")

# ════════════════════════════════════════════════════════════════════════════
# 6. CHART 5 — Overtime Impact
# ════════════════════════════════════════════════════════════════════════════
ot = df.groupby(['OverTime','Attrition']).size().unstack(fill_value=0)
ot_pct = ot.div(ot.sum(axis=1), axis=0) * 100

fig, ax = plt.subplots(figsize=(7, 5))
x = np.arange(2)
ax.bar(x - 0.2, ot_pct['Yes'], width=0.38, label='Left',   color=YES_COLOR, alpha=0.85)
ax.bar(x + 0.2, ot_pct['No'],  width=0.38, label='Stayed', color=NO_COLOR,  alpha=0.85)
ax.set_xticks(x); ax.set_xticklabels(['No Overtime', 'Overtime'], fontsize=11)
ax.set_title('Overtime Impact on Attrition')
ax.set_ylabel('% of Employees')

ot_yes_rate = ot_pct.loc['Yes','Yes']
ot_no_rate  = ot_pct.loc['No','Yes']
ax.annotate(f'{ot_yes_rate:.1f}% leave\nwith overtime',
            xy=(1 - 0.2, ot_yes_rate), xytext=(1.25, ot_yes_rate + 5),
            arrowprops=dict(arrowstyle='->', color=YELLOW), color=YELLOW, fontsize=9)

ax.legend(); ax.set_facecolor('#161b22'); fig.patch.set_facecolor('#0d1117')
plt.tight_layout()
plt.savefig('outputs/05_overtime_attrition.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 5 saved: Overtime Impact")

# ════════════════════════════════════════════════════════════════════════════
# 7. CHART 6 — Correlation Heatmap
# ════════════════════════════════════════════════════════════════════════════
num_cols = ['Age','Monthly_Salary','Job_Satisfaction','Years_Experience',
            'Distance_From_Home','Years_At_Company','Years_Since_Promotion','Attrition_Num']
corr = df[num_cols].corr()

fig, ax = plt.subplots(figsize=(10, 7))
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='RdYlGn',
            linewidths=0.5, linecolor='#0d1117', ax=ax,
            cbar_kws={'label': 'Correlation'}, vmin=-1, vmax=1)
ax.set_title('Feature Correlation Heatmap\n(Attrition_Num = 1 means Left)', pad=12)
fig.patch.set_facecolor('#0d1117')
plt.tight_layout()
plt.savefig('outputs/06_correlation_heatmap.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 6 saved: Correlation Heatmap")

# ════════════════════════════════════════════════════════════════════════════
# 8. CHART 7 — Years at Company vs Attrition
# ════════════════════════════════════════════════════════════════════════════
df['Tenure_Group'] = pd.cut(df['Years_At_Company'],
                             bins=[0,2,5,10,15,20],
                             labels=['0-2 yrs','3-5 yrs','6-10 yrs','11-15 yrs','15+ yrs'])
tg = df.groupby(['Tenure_Group','Attrition']).size().unstack(fill_value=0)
tg_pct = tg.div(tg.sum(axis=1), axis=0) * 100

fig, ax = plt.subplots(figsize=(10, 4.5))
x = np.arange(len(tg_pct))
ax.bar(x - 0.2, tg_pct['Yes'], width=0.38, label='Left',   color=YES_COLOR, alpha=0.85)
ax.bar(x + 0.2, tg_pct['No'],  width=0.38, label='Stayed', color=NO_COLOR,  alpha=0.85)
ax.set_xticks(x); ax.set_xticklabels(tg_pct.index, fontsize=10)
ax.set_title('Tenure (Years at Company) vs Attrition Rate')
ax.set_ylabel('% of Employees')
ax.legend(); ax.set_facecolor('#161b22'); fig.patch.set_facecolor('#0d1117')
plt.tight_layout()
plt.savefig('outputs/07_tenure_attrition.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Chart 7 saved: Tenure vs Attrition")

# ════════════════════════════════════════════════════════════════════════════
# 9. KEY INSIGHTS
# ════════════════════════════════════════════════════════════════════════════
high_sat_attr   = df[df['Job_Satisfaction']<=2]['Attrition_Num'].mean()*100
low_sat_attr    = df[df['Job_Satisfaction']>=4]['Attrition_Num'].mean()*100
ot_attr_rate    = df[df['OverTime']=='Yes']['Attrition_Num'].mean()*100
no_ot_attr_rate = df[df['OverTime']=='No']['Attrition_Num'].mean()*100
low_sal_attr    = df[df['Monthly_Salary']<40000]['Attrition_Num'].mean()*100
high_sal_attr   = df[df['Monthly_Salary']>80000]['Attrition_Num'].mean()*100
new_attr        = df[df['Years_At_Company']<=2]['Attrition_Num'].mean()*100
top_dept        = dept_attr.idxmax()

print("\n" + "═"*58)
print("  💡  KEY HR INSIGHTS")
print("═"*58)
print(f"  1. Overall attrition rate     : {attr_rate:.1f}%")
print(f"  2. Low satisfaction attrition : {high_sat_attr:.1f}% (score 1-2)")
print(f"  3. High satisfaction attrition: {low_sat_attr:.1f}% (score 4-5)")
print(f"  4. With overtime attrition    : {ot_attr_rate:.1f}%")
print(f"  5. Without overtime attrition : {no_ot_attr_rate:.1f}%")
print(f"  6. Low salary (<40K) attrition: {low_sal_attr:.1f}%")
print(f"  7. High salary (>80K) attrition:{high_sal_attr:.1f}%")
print(f"  8. New joiners (0-2yr) attrition:{new_attr:.1f}%")
print(f"  9. Highest attrition dept     : {top_dept}")
print("═"*58)
print("\n📁 All charts saved to: outputs/")
print("\n🎉 Analysis complete!\n")
