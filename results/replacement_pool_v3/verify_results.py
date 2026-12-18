"""Independently verify the full Colab result ZIP; pass its path as the first argument."""
import csv,hashlib,io,json,math,statistics,sys,zipfile
from pathlib import Path
p=Path(sys.argv[1]);local=Path(__file__).resolve().parents[1] / 'amount_selection_v3/experiment_manifest.json';h=lambda b:hashlib.sha256(b).hexdigest();near=lambda a,b: math.isclose(a,b,abs_tol=1e-9)
with zipfile.ZipFile(p) as z:
 assert z.testzip() is None
 names=z.namelist(); print('ZIP',p.name,'SHA256',h(p.read_bytes()),'members',len(names))
 js=lambda name:json.loads(z.read(name))
 source=z.read('experiment_manifest.json');assert h(source)==h(local.read_bytes())=='74c6548e7e7d88fcd085ba1fca055e8c44af5212d4dc01652cee65ebe2d1ee5e'
 protocol_bytes=z.read('protocol.json');protocol=json.loads(protocol_bytes);ph=h(protocol_bytes)
 assert protocol['source_manifest_sha256']==h(source);assert protocol['synthetic_counts']==[0,100,250,500];assert protocol['training_seeds']==[42,43,44];assert protocol['epochs']==15 and protocol['total_training_images']==5000 and protocol['official_test_evaluated'] is False
 assert protocol['split_sha256']=='247d5c65e4d427008038e79862f23f8f183a8f600033b4ddba056abd1ccc5b54'
 frozen=json.loads(source);records={r['image_id']:r for r in frozen['images']};prev=set()
 for n in [0,100,250,500]:
  ids=protocol['synthetic_image_ids'][str(n)];assert len(ids)==len(set(ids))==n and prev<=set(ids);prev=set(ids)
  if n:assert ids==frozen['conditions'][f'quality_{n}'];assert all(records[i]['quality_pass']=='yes' for i in ids)
 metric_names=[n for n in names if n.endswith('/metrics.json')];assert len(metric_names)==12
 runs=[js(n) for n in metric_names];assert {(r['training_seed'],r['synthetic_training_images']) for r in runs}=={(s,n) for s in [42,43,44] for n in [0,100,250,500]}
 for path,r in zip(metric_names,runs):
  assert r['source_manifest_sha256']==h(source) and r['protocol_sha256']==ph and r['split_sha256']==protocol['split_sha256'] and r['real_selection_sha256']==protocol['real_selection_sha256']
  assert r['train_images']==5000 and r['real_training_images']+r['synthetic_training_images']==5000 and r['validation_images']==1000 and r['epochs']==15 and r['optimizer_steps']==1185 and r['batch_size']==64
  hist=r['history'];assert [a['epoch'] for a in hist]==list(range(1,16));assert [a['optimizer_steps'] for a in hist]==[79*i for i in range(1,16)]
  assert near(hist[-1]['val_accuracy'],r['final_epoch_validation_accuracy']);assert near(max(a['val_accuracy'] for a in hist),r['best_validation_accuracy']);assert near(hist[r['best_epoch']-1]['val_accuracy'],r['best_validation_accuracy'])
  for typ,key in [('final','final_epoch_validation_accuracy'),('best','best_validation_accuracy')]:
   cm=js(path.replace('metrics.json',f'{typ}_confusion_matrix.json'));c=cm['counts'];assert len(c)==10 and all(len(row)==10 and sum(row)==100 for row in c);assert sum(map(sum,c))==1000;acc=sum(c[i][i] for i in range(10))/1000;assert near(acc,r[key]) and near(acc,cm['checkpoint_validation_accuracy'])
   assert path.replace('metrics.json',f'{typ}_model.pt') in names
 for seed in [42,43,44]:assert len({r['initial_weights_sha256'] for r in runs if r['training_seed']==seed})==1
 assert len({r['initial_weights_sha256'] for r in runs})==3
 scores=list(csv.DictReader(io.StringIO(z.read('scores.csv').decode())));assert len(scores)==12
 summary=js('summary.json');assert summary['protocol_sha256']==ph and len(summary['conditions'])==4
 for n in [0,100,250,500]:
  selected=[r for r in runs if r['synthetic_training_images']==n];cond=next(c for c in summary['conditions'] if c['synthetic_images']==n)
  for typ,key in [('final','final_epoch_validation_accuracy'),('best','best_validation_accuracy')]:
   values=[r[key]*100 for r in selected];diffs=[]
   for r in selected:
    baseline=next(b for b in runs if b['training_seed']==r['training_seed'] and b['synthetic_training_images']==0);diff=(r[key]-baseline[key])*100;diffs.append(diff)
    row=next(s for s in scores if int(s['training_seed'])==r['training_seed'] and int(s['synthetic_images'])==n);assert near(float(row[f'{typ}_validation_accuracy_percent']),r[key]*100);assert near(float(row[f'{typ}_difference_percentage_points']),diff)
   for field,vs in [(f'{typ}_validation_accuracy_percent',values),(f'{typ}_difference_percentage_points',diffs)]:
    assert near(cond[field]['mean'],statistics.mean(vs)) and near(cond[field]['sample_sd'],statistics.stdev(vs))
  print('SYNTHETIC',n,'FINAL',cond['final_validation_accuracy_percent'],'PAIRED',cond['final_difference_percentage_points'])
 print('VERIFIED 12 runs, 180 epoch records, 24 checkpoints/confusion matrices, hashes, paired initializations and independently recomputed aggregates.')
