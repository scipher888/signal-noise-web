import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-voyager-benchmarks', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'OpenAI Voyager', 'quote': 'reporting 5x average reference throughput on passing RISC-V core designs and a 37.1 chip-design GDPx score'}


def check(ctx):
    q = ctx.find('openai', r'passing designs achieved an average estimated throughput of 5\.0× that of the reference core')
    if q and ctx.find('openai', r'GPT-Ada scores 37\.1 in persistent mode') and ctx.find('openai', r'chip design portion of GDPx'):
        return ctx.fail('openai', q, 'The figures match, but throughput is estimated from simulation and estimated clock speed, not measured in hardware.')
    return ctx.need('openai', q, 'Verify both benchmark figures and the measurement qualifiers.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
