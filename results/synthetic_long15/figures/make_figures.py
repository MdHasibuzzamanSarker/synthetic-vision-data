import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

out = Path(__file__).resolve().parent
summary = json.loads((out.parent / 'summary.json').read_text())
seeds = summary['training_seeds']
conditions = ['real_only', 'real_plus_100_synthetic']
colors = ['#3567a8', '#d68024']
plt.rcParams.update({'font.size': 11, 'axes.spines.top': False, 'axes.spines.right': False})

def save(fig, name):
    fig.savefig(out / (name + '.png'), dpi=180, bbox_inches='tight')
    fig.savefig(out / (name + '.svg'), bbox_inches='tight')
    plt.close(fig)

fig, ax = plt.subplots(figsize=(7.2, 4.8))
for i, condition in enumerate(conditions):
    values = [row[condition + '_accuracy'] * 100 for row in summary['paired_scores']]
    ax.bar(i, np.mean(values), yerr=np.std(values, ddof=1), capsize=7, color=colors[i], alpha=.7)
    ax.scatter(np.linspace(i-.12, i+.12, len(values)), values, color='#222222', zorder=4, s=28)
    ax.text(i, np.mean(values)+np.std(values, ddof=1)+1.2, f'{np.mean(values):.2f}% ± {np.std(values, ddof=1):.2f}', ha='center')
ax.set(xticks=[0,1], xticklabels=['5,000 real', '5,000 real + 100 synthetic'], ylabel='Best real-validation accuracy (%)', ylim=(0,100), title='15-epoch pilot: three training seeds')
fig.text(.5, -.02, 'Dots: individual seeds. Error bars: sample SD, not confidence intervals. 15 epochs; validation only.', ha='center', fontsize=9)
save(fig, 'accuracy_by_condition')

fig, ax = plt.subplots(figsize=(7.2,4.8))
for row in summary['paired_scores']:
    ax.plot([0,1], [row['real_only_accuracy']*100,row['real_plus_100_synthetic_accuracy']*100], marker='o', label='Seed '+str(row['training_seed']))
ax.set(xticks=[0,1], xticklabels=['Real only','Real + 100 synthetic'], ylabel='Best real-validation accuracy (%)', title='Paired outcomes from identical within-seed initial weights')
ax.legend();save(fig,'paired_seed_results')

fig, ax = plt.subplots(figsize=(7.2,4.8))
for condition,color in zip(conditions,colors):
    histories=[]
    for seed in seeds:
        metrics=json.loads((out.parent / f'seed_{seed}' / condition / 'metrics.json').read_text())
        histories.append([r['val_accuracy']*100 for r in metrics['history']])
    h=np.asarray(histories);mean=h.mean(axis=0);sd=h.std(axis=0,ddof=1)
    ax.plot(list(range(1,16)),mean,marker='o',color=color,label=condition.replace('_',' '))
    ax.fill_between(list(range(1,16)),mean-sd,mean+sd,color=color,alpha=.18)
ax.set(xticks=[1,5,10,15],xlabel='Epoch',ylabel='Real-validation accuracy (%)',title='Mean validation learning curves (shading: sample SD)')
ax.legend();save(fig,'learning_curves')

fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))
for ax, condition in zip(axes, conditions):
    items=[json.loads((out.parent / f'seed_{seed}' / condition / 'confusion_matrix.json').read_text()) for seed in seeds]
    counts=np.asarray([x['counts'] for x in items]).sum(axis=0)
    normalized=100 * counts / counts.sum(axis=1, keepdims=True)
    plot=ax.imshow(normalized, vmin=0, vmax=100, cmap='Blues')
    ax.set(xticks=range(10), yticks=range(10), xticklabels=items[0]['classes'], yticklabels=items[0]['classes'],
           xlabel='Predicted class', ylabel='True class', title=condition.replace('_', ' '))
    ax.tick_params(axis='x', labelrotation=60, labelsize=8)
    ax.tick_params(axis='y', labelsize=8)
    for i in range(10):
        for j in range(10):
            ax.text(j, i, f'{normalized[i,j]:.0f}', ha='center', va='center', fontsize=6,
                    color='white' if normalized[i,j]>50 else 'black')
fig.colorbar(plot, ax=axes.ravel().tolist(), label='Percentage within true class')
fig.suptitle('Best-checkpoint validation confusion matrices, aggregated across three seeds')
save(fig, 'validation_confusion')
