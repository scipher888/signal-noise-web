import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-kaplan-response', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic disclosures', 'quote': "Responding to OpenAI Chief Scientist Jakub Pachocki, who shared OpenAI's loss curve last month and proposed safety limits tied to loss, Anthropic Chief Science Officer Jared Kaplan released Anthropic's own curves and internal capability index"}


def check(ctx):
    return ctx.require('anthropic', r'By Jared Kaplan, Co-founder and Chief Science Officer, Anthropic', r'Last month Jakub Pachocki, OpenAI[’\x27]s Chief Scientist, published OpenAI[’\x27]s pretraining loss trend', r'adopt “common limits” based on loss and other measurements', r'responding in kind by sharing Anthropic[’\x27]s pretraining loss curve', r'Anthropic ECI \(Anthropic[’\x27]s internal version of the Epoch Capabilities Index\) values over time')


if __name__ == '__main__':
    run_cli(CLAIM, check)
