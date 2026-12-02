import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-all-splits-beat-baseline', 'artifact': 'episode', 'type': 'comparison', 'story': 'CellGemma', 'quote': 'beat the baseline average across all thirty-two benchmark splits on ten datasets'}


def check(ctx):
    q = ctx.find('deepmind', r'validated across 10 perturbation benchmarks spanning 32 held-out generalization splits')
    table = ctx.find('deepmind', r'(?s)Dataset\s+Split\s+CellGemma\s+Mean Shift Baseline\s+Tahoe.*?Cross-Study\s+0\.28\s*±\s*0\.09\s+0\.05\s*±\s*0\.05')
    if table:
        rows = re.findall(r'(\d+\.\d+)\s*±\s*\d+\.\d+\s+(\d+\.\d+)\s*±\s*\d+\.\d+', table)
        if len(rows) == 32:
            if any(float(model) <= float(base) for model, base in rows):
                return ctx.fail('deepmind', table, 'At least one CellGemma point estimate does not exceed its mean-shift baseline.')
            if q:
                return ctx.ok('deepmind', table, 'All 32 paired point estimates exceed the mean-shift baseline; this is not a significance test.')
    return ctx.need('deepmind', q, 'The count sentence alone does not prove a win on every split; verify the full table if it is not available as a single match.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
