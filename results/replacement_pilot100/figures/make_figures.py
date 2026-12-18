import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
out = Path(__file__).resolve().parent
s = json.loads((out.parent / 'summary.json').read_text())
items, scores = s['conditions'], s['scores']
for metric, name, title in [
    ('final_validation_accuracy_percent', 'final_accuracy_by_synthetic_share', 'Primary: final-epoch validation accuracy'),
    ('best_validation_accuracy_percent', 'best_accuracy_by_synthetic_share', 'Secondary: best-checkpoint validation accuracy')]:
    x = [r['synthetic_percent'] for r in items]
    y = [r[metric]['mean'] for r in items]
    sd = [r[metric]['sample_sd'] for r in items]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.errorbar(x, y, yerr=sd, marker='o', capsize=5, label='Mean ± sample SD')
    for seed in s['protocol']['training_seeds']:
        seed_rows = [r for r in scores if r['training_seed'] == seed]
        ax.scatter([r['synthetic_percent'] for r in seed_rows], [r[metric] for r in seed_rows], s=22, alpha=.6)
    ax.set(xlabel='Synthetic share of 5,000 training images (%)', ylabel='Real-validation accuracy (%)',
           title=title, xticks=x, ylim=(0, 100))
    ax.legend()
    fig.text(.5, .01, '5,000 total images; 15 epochs; three seeds. Error bars are sample SD, not confidence intervals.', ha='center', fontsize=8)
    fig.tight_layout(rect=(0, .04, 1, 1))
    for ext in ['png', 'svg']:
        fig.savefig(out / f'{name}.{ext}', dpi=180, bbox_inches='tight')
    plt.close(fig)
