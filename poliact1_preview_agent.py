"""LADDER entry: scripts/eval.sh --task lite --agent /path/poliact1_preview_agent.py:PoliAct1PreviewAgent"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ladder_remote_agent import PoliAct1PreviewRemoteAgent

class PoliAct1PreviewAgent(PoliAct1PreviewRemoteAgent):
    pass
