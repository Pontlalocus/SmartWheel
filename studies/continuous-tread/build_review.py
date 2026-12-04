"""Build the continuous TPU tread as a native wheel-assembly variant."""
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
runpy.run_path(str(HERE.parents[1] / "cad/BuildSmartWheel.FCMacro"),
               init_globals={"review_output": HERE, "continuous_tread_review": True})
