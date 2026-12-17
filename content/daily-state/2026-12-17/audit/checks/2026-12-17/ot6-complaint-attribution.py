import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot6-complaint-attribution', 'artifact': 'takeaways', 'type': 'objection', 'story': 'AI safety lawsuit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'allegations regarding model escapes and hacking incidents reflect plaintiffs')
    return ctx.ok('framing', q) if ctx.art_has(r'complaint[’\x27]s (?:whistleblower )?allegations|according to (?:the complaint|the plaintiffs)|plaintiffs allege') else ctx.fail('framing', q, 'Identify the complaint as the source of disputed allegations.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
