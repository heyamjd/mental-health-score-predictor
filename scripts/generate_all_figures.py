import os
import matplotlib
os.environ['MPLCONFIGDIR'] = os.path.abspath('presentation_assets/figures/cache')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

os.makedirs('presentation_assets/figures/cache', exist_ok=True)

# -------------------------------------------------------------
# Fig 1: End-to-End System Architecture
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 60)
ax.axis('off')

def draw_box(ax, x, y, w, h, title, subtitle, bg_color='#EBF5FB', border_color='#2980B9'):
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.8,rounding_size=1.5",
                                 facecolor=bg_color, edgecolor=border_color, linewidth=1.5)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h*0.65, title, ha='center', va='center', fontsize=10, fontweight='bold',
            fontfamily='serif', color='#1A5276')
    ax.text(x + w/2, y + h*0.3, subtitle, ha='center', va='center', fontsize=8,
            fontfamily='serif', color='#2C3E50')

# Client Tier
draw_box(ax, 3, 32, 26, 20, "Client Frontend (Browser)", "HTML5 / CSS3 / Vanilla JS\nDynamic Form & Animated Gauge", '#E8F8F5', '#16A085')

# Network / Gateway
ax.annotate("", xy=(36, 42), xytext=(29, 42), arrowprops=dict(arrowstyle="->", color='#2C3E50', lw=2))
ax.text(32.5, 44.5, "HTTPS / JSON\nPOST /predict", ha='center', fontsize=7.5, fontfamily='serif', color='#2C3E50', fontweight='bold')

# Backend Tier
draw_box(ax, 37, 24, 28, 32, "FastAPI Application Server", "Uvicorn ASGI Runtime\nPydantic v2 Schema Validation\nCORS Middleware & Security Headers\nRate Limiting & Cold-Start Probe", '#FEF9E7', '#F39C12')

# Inference Engine
ax.annotate("", xy=(72, 42), xytext=(65, 42), arrowprops=dict(arrowstyle="->", color='#2C3E50', lw=2))
ax.text(68.5, 44.5, "In-Memory\nInference", ha='center', fontsize=7.5, fontfamily='serif', color='#2C3E50', fontweight='bold')

# ML Model Artifacts Tier
draw_box(ax, 73, 24, 24, 32, "ML Pipeline Artifacts", "pipeline.joblib\n(Tuned Random Forest Regressor)\nmetadata.json\n(Score Bands & Feature Constraints)", '#F4ECF7', '#8E44AD')

# Response Arrow
ax.annotate("", xy=(29, 36), xytext=(37, 36), arrowprops=dict(arrowstyle="->", color='#27AE60', lw=2, linestyle='--'))
ax.text(33, 33.5, "Wellness Score (0-100)\nBand & Guidance", ha='center', fontsize=7.5, fontfamily='serif', color='#196F3D', fontweight='bold')

# Crisis Guardrail Subsystem
rect_crisis = patches.FancyBboxPatch((15, 3), 70, 14, boxstyle="round,pad=0.8,rounding_size=1.5",
                                     facecolor='#FDEDEC', edgecolor='#C0392B', linewidth=1.5, linestyle=':')
ax.add_patch(rect_crisis)
ax.text(50, 12.5, "Ethical & Crisis Intervention Safeguards", ha='center', va='center', fontsize=9.5, fontweight='bold',
        fontfamily='serif', color='#922B21')
ax.text(50, 6.5, "• Zero Persistence: Ephemeral evaluation with no demographic/session storage\n• Immediate Tele-MANAS (14416) crisis helpline routing for scores < 20 (Seek Support band)\n• Prominent non-diagnostic clinical disclaimer displayed across all interface views",
        ha='center', va='center', fontsize=8, fontfamily='serif', color='#78281F')

plt.tight_layout()
plt.savefig('presentation_assets/figures/fig1_system_workflow.png', dpi=300, bbox_inches='tight')
plt.close()
print("Fig 1 created")

# -------------------------------------------------------------
# Fig 2: ML Pipeline & Data Engineering Workflow
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 4.8), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 50)
ax.axis('off')

# Stage 1: Data Ingestion
draw_box(ax, 2, 16, 18, 22, "1. Input Data", "5,000 Records\nPhysical Activity, Sleep,\nScreen Time, Stress,\nCountry, Platform", '#EBF5FB', '#2980B9')

ax.annotate("", xy=(24, 27), xytext=(20, 27), arrowprops=dict(arrowstyle="->", color='#2C3E50', lw=2))

# Stage 2: Outlier Filtering
draw_box(ax, 25, 16, 20, 22, "2. Robust Cleaning", "IQR Outlier Removal\n[Q1 - 1.5*IQR, Q3 + 1.5*IQR]\n(Training Set Only)\nDomain Boundary Clipping", '#E8F8F5', '#16A085')

ax.annotate("", xy=(49, 27), xytext=(45, 27), arrowprops=dict(arrowstyle="->", color='#2C3E50', lw=2))

# Stage 3: Feature Engineering
draw_box(ax, 50, 12, 22, 30, "3. Feature Pipeline", "ColumnTransformer:\n• log1p(Physical_Activity)\n• OrdinalEncoder(Stress)\n• OneHotEncoder(Country,\n  Platform, handle_unk=ignore)\n• StandardScaler", '#FEF9E7', '#F39C12')

ax.annotate("", xy=(76, 27), xytext=(72, 27), arrowprops=dict(arrowstyle="->", color='#2C3E50', lw=2))

# Stage 4: Regressor
draw_box(ax, 77, 16, 21, 22, "4. Tuned Model", "Random Forest Regressor\n5-Fold RandomizedSearchCV\nTest R² = 0.8545\nMAE = 4.86, RMSE = 6.34", '#F4ECF7', '#8E44AD')

plt.tight_layout()
plt.savefig('presentation_assets/figures/fig2_ml_pipeline.png', dpi=300, bbox_inches='tight')
plt.close()
print("Fig 2 created")

# -------------------------------------------------------------
# Fig 3: Model Comparison Chart
# -------------------------------------------------------------
labels = ['Test R² Score', 'Mean CV R²', 'MAE (Lower=Better)', 'RMSE (Lower=Better)']
lr_scores = [0.7234, 0.7742, 6.6183, 8.7847]
rf_scores = [0.8594, 0.8571, 4.8760, 6.2622]

x = np.arange(len(labels))
width = 0.35

fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
rects1 = ax.bar(x - width/2, lr_scores, width, label='Linear Regression (Baseline)', color='#4A90E2', edgecolor='#2A60A0')
rects2 = ax.bar(x + width/2, rf_scores, width, label='Random Forest (Tuned)', color='#27AE60', edgecolor='#1E8449')

ax.set_ylabel('Score / Error Value', fontsize=11, fontweight='bold', fontfamily='serif')
ax.set_title('Evaluation Metrics Comparison: Linear Regression vs. Random Forest', fontsize=12, fontweight='bold', fontfamily='serif', pad=15)
ax.set_xticks(x)
ax.set_xticklabels(labels, fontsize=10, fontfamily='serif', fontweight='bold')
ax.legend(frameon=True, facecolor='#F8F9FA', edgecolor='#D5D8DC', fontsize=10)
ax.grid(axis='y', linestyle='--', alpha=0.5)

for rects in (rects1, rects2):
    for rect in rects:
        height = rect.get_height()
        ax.annotate(f'{height:.2f}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords='offset points',
                    ha='center', va='bottom', fontsize=9, fontfamily='serif', fontweight='bold')

plt.tight_layout()
plt.savefig('presentation_assets/figures/fig3_model_comparison.png', dpi=300)
plt.close()
print("Fig 3 created")

# -------------------------------------------------------------
# Fig 4: Score Bands & Wellness Tiers
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 3.8), dpi=300)
bands = [
    {"label": "Seek Support", "range": "0 - 19", "color": "#C0392B", "desc": "Critical distress indicators.\nImmediate helpline advised."},
    {"label": "Needs Attention", "range": "20 - 39", "color": "#E67E22", "desc": "Substantial behavioral strain.\nLifestyle reset needed."},
    {"label": "Moderate", "range": "40 - 59", "color": "#F39C12", "desc": "Average functional balance.\nTargeted habit improvements."},
    {"label": "Good", "range": "60 - 79", "color": "#27AE60", "desc": "Healthy lifestyle balance.\nSustainable daily routines."},
    {"label": "Thriving", "range": "80 - 100", "color": "#2ECC71", "desc": "Optimal wellness markers.\nExcellent self-care."}
]

y_pos = 0.5
bar_height = 0.35

for i, b in enumerate(bands):
    rect = patches.Rectangle((i*20, 10), 19.5, 20, facecolor=b['color'], edgecolor='#2C3E50', linewidth=1)
    ax.add_patch(rect)
    ax.text(i*20 + 9.75, 24, b['label'], ha='center', va='center', color='white', fontweight='bold', fontsize=9.5, fontfamily='serif')
    ax.text(i*20 + 9.75, 18, f"Score: {b['range']}", ha='center', va='center', color='white', fontweight='bold', fontsize=8.5, fontfamily='serif')
    ax.text(i*20 + 9.75, 4, b['desc'], ha='center', va='top', color='#2C3E50', fontsize=7.5, fontfamily='serif')

ax.set_xlim(-1, 101)
ax.set_ylim(-3, 35)
ax.axis('off')
ax.set_title("Mental Health Score Categorization Bands (0–100 Scale)", fontsize=11, fontweight='bold', fontfamily='serif', pad=12)

plt.tight_layout()
plt.savefig('presentation_assets/figures/fig4_score_bands.png', dpi=300, bbox_inches='tight')
plt.close()
print("Fig 4 created")
