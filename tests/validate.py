from pathlib import Path
import yaml
root=Path(__file__).resolve().parents[1]
files=list(root.glob('playbooks/**/*.yml'))
for p in files:
    plays=yaml.safe_load(p.read_text())
    assert isinstance(plays,list) and plays
    for play in plays:
        assert 'hosts' in play and play.get('tasks')
        if 'change' in p.stem:
            assert 'assert' in next(k for k in play['tasks'][0] if k!='name')
print(f'Validated structure of {len(files)} playbooks')
